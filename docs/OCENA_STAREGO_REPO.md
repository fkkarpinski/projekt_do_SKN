# Ocena poprzedniego repo: co przenosimy, co adaptujemy, co odpada

Źródło: [ivnbl/QSAR_interpretability](https://github.com/ivnbl/QSAR_interpretability),
branch `main`, commit `6fd2cf9` ("final state"). Przeczytane w całości:
`utils.py` (440 linii), `README.md`, `requirements.txt`, cztery notebooki
(01_data, 02_models, 03_explanations, 04_benchmark) plus `benchmark_dataset_f.ipynb`.

Kopia notebooków z wyczyszczonymi outputami leży w
`reference/qsar_interpretability/` — do kopiowania komórek, nie do uruchamiania.

---

## Krótka wersja

Poprzedni projekt jest w dobrym stanie i **warstwa danych oraz cech przenosi się
w całości**. Receptory są tam parametrem, nie założeniem. To, co odpada, to nie
kod, a pytanie badawcze: tam celem było porównanie trzech sposobów modelowania
selektywności i testowanie hipotez EH1–EH4 o jakości wyjaśnień; tutaj celem jest
ocena 30 konkretnych związków. Cała maszyneria do testowania hipotez staje się
w najlepszym razie kontrolą jakości.

Brakujący element, którego w poprzednim repo nie było wcale: **domena
stosowalności i niepewność predykcji**. Tam był to wniosek w limitacjach
(model nie rozpoznaje nieaktywności), tutaj jest to warunek sensowności wyniku.

---

## A. Kopiujemy 1:1 — to twój kod, nie ma po co go pisać od nowa

| Co | Gdzie było | Gdzie jest teraz | Dlaczego bez zmian |
|---|---|---|---|
| `fetch_curate()` | `utils.py:27` | `src/utils.py` | `chembl_id` to argument; D2/5-HT7 wchodzi bez modyfikacji |
| `_fetch_chembl_activities()` | `utils.py:68` | `src/utils.py` | własna paginacja REST (limit=1000) z retry i backoffem; obejście tego, że `chembl_webresource_client` sypie się na długich pobraniach. Oszczędza dzień debugowania |
| `_curate_smiles()` | `utils.py:132` | `src/utils.py` | usuwanie soli + kanonikalizacja, czysto chemiczne |
| `get_fp()` / `get_scaffold()` / `get_physchem()` | `utils.py:143–180` | `src/utils.py` | ECFP4 2048b, Murcko, 9 deskryptorów |
| `fit_feature_pipeline()` / `build_feature_matrix()` | `utils.py:184–222` | `src/utils.py` | VarianceThreshold + StandardScaler, poprawnie rozdzielone na fit i transform |
| `three_way_scaffold_split()` / `scaffold_split()` / `scaffold_kfold()` | `utils.py:224–273, 406` | `src/utils.py` | splity po scaffoldach Murcko, 70/15/15 |
| `patch_xgb()` | `utils.py:274` | `src/utils.py` | obejście formatu `base_score` w XGBoost ≥ 2.0, bez którego TreeSHAP zwraca śmieci. Niszowe i trudne do odtworzenia |
| `expand_shap_to_fp()` | `utils.py:301` | `src/utils.py` | powrót z przestrzeni po filtrze wariancji do pełnych 2048 bitów — warunek porównywalności atrybucji między modelami |
| `cv_r2()` | `utils.py:317` | `src/utils.py` | CV na foldach scaffoldowych |
| `get_bit_fragment_img()` / `draw_fragment_grid()` | `utils.py:333–403` | `src/utils.py` | bit Morgana → obrazek fragmentu; to będzie główna grafika prezentacji |
| `seed_everything()` | `02_models.ipynb` cela 2 | → `src/models.py` (TODO: przenieś) | Python/NumPy/torch/CUDA/MPS + determinizm cuDNN |
| `eval_model()` | `02_models.ipynb` cela 6 | → `src/models.py` (TODO) | fit + metryki na train/val, test nietykany |
| Wykresy diagnostyczne, krzywe uczenia | `02_models.ipynb` cele 8, 12 | → notebooki (TODO) | gotowe, tylko podmień etykiety |
| `PyramidMLP`, `TwoHeadMLP`, `FlexMLP` | `03_explanations.ipynb` cela 4 | → `src/models.py` (TODO) | architektury przenośne; `TwoHeadMLP` tylko jeśli wybierzesz multi-task |
| Rusztowanie TreeSHAP + GradientSHAP | `03_explanations.ipynb` cele 7–8 | → `src/explain.py` (TODO) | łącznie z tym, które tło (background) i jakie `check_additivity` |
| `requirements.txt` | — | `requirements.txt` | przeniesiony, dodane pozycje pod conformal prediction |
| Schemat CSV benchmarku | `explanation_benchmark_dataset.csv` | `reference/.../..._D2_5HT2A.csv` | 27 kolumn; świetny wzór na plik z 30 nowymi związkami, bo ma rozdzielone Ki surowe, pKi, liczbę pomiarów, cenzurowanie i notatkę |

Ogółem: **`src/utils.py` wszedł bez jednej zmiany w kodzie** (dodany tylko
nagłówek o pochodzeniu). Z notebooków do przeniesienia jest po ok. 5–8 komórek
z 01 i 02 oraz definicje klas z 03.

## B. Adaptujemy — ten sam szkielet, inna treść

| Co | Co trzeba zmienić | Skala pracy |
|---|---|---|
| `TARGETS` (`01_data.ipynb` cela 3) | `5HT2A: CHEMBL224` → `5HT7: CHEMBL3356` **po weryfikacji ID** | minuty, ale weryfikacja jest obowiązkowa |
| Logika zbioru overlap | ta sama, ale wynik może być o rząd mniejszy. D2/5-HT2A dało ~2 700 związków; 5-HT7 jest w ChEMBL słabiej obsadzony. Przy overlapie rzędu setek bezpośrednie modelowanie ΔpKi przestaje się trzymać | policzenie: godzina; konsekwencje: decyzja D1 |
| Filtr oznaczeń (Ki only) | uzasadnienie (Kalliokoski 2013) dotyczy odejmowania dwóch pKi. Jeśli porzucisz modelowanie ΔpKi na rzecz dwóch osobnych regresji, argument słabnie i dopuszczenie IC50 dla 5-HT7 staje się rozważalne — ale wtedy z jawną kolumną typu oznaczenia | decyzja D2 |
| Wykresy EDA (`01` cela 7) | podmiana etykiet 5HT2A → 5HT7, plus nowy panel: rozkład liczby pomiarów per związek (przy małym zbiorze to istotne) | godziny |
| Siatka hiperparametrów / Optuna | zakresy były dobierane pod ~2 700 związków. Przy mniejszym zbiorze trzeba węższych modeli i mocniejszej regularyzacji, a tuning na pojedynczym zbiorze walidacyjnym zacznie się przeuczać na walidacji → raczej CV scaffoldowa | decyzja D8 |
| `PHARMA_SMARTS` (`04_benchmark.ipynb` cela 26) | SMARTS opisują farmakofory D2 i 5-HT2A (benzizoksazol, chinazolinodion, benzamid itd.). Dla 5-HT7 trzeba je zdefiniować od zera z literatury | realna praca literaturowa, dni |
| Zbiór benchmarkowy (18 związków, 4 grupy) | ten sam schemat, inne związki. Dla 5-HT7 referencyjni liganci to inna lista (np. SB-269970 jako selektywny antagonista, LP-44, lurazydon / amisulpryd jako kontrola D2) — **do ustalenia przez ciebie z literatury, nie do przyjęcia z tej listy na słowo** | dni |
| Format zapisu (`data.pkl`, `models.pkl`) | pickle działał, ale nie jest przenośny między wersjami bibliotek | decyzja D7, godziny |

## C. Odpada — albo wraca w innej roli

| Co | Dlaczego |
|---|---|
| Pytanie badawcze A vs B vs C | tam porównanie trzech sposobów modelowania selektywności BYŁO celem. Tutaj celem jest ocena 30 związków. Trzymanie trzech podejść potraja pracę bez zysku dla zadania |
| Hipotezy EH1–EH4 i cała ich maszyneria (`03_explanations.ipynb` cele 14–19) | były wynikiem poprzedniego projektu. **Ale:** test stabilności między seedami (EH1) warto zachować jako kontrolę jakości — jeśli atrybucje nie są stabilne, mapa fragmentów związku wiodącego jest w dużej mierze szumem. Przeniesione do `src/explain.py:stability_check()` właśnie w tej roli |
| Analiza MMP (`05_mmp.ipynb`) | nie było jej w repo (README ją wymienia, pliku nie ma). 168 tys. par to osobny projekt. Pomiń, chyba że zostanie czas |
| Prezentacja i przegląd literatury (`presentation/`, `docs/*.pdf`) | też nie ma ich w repo. Dotyczą D2/5-HT2A, więc i tak do napisania od nowa |
| `benchmark_dataset_f.ipynb` | jednorazowy skrypt do zbudowania tamtego benchmarku; wzór procedury jest użyteczny, sam plik nie |
| Porównanie czterech metod wyjaśniania (GradientSHAP / IG / DeepLIFT / TreeSHAP) | tam potrzebne jako warunek wstępny hipotez. Tutaj wystarczy jedna kontrola zgodności dwóch metod, żeby wiedzieć, że nie interpretujesz artefaktu metody — nie cały przegląd |
| `.DS_Store`, `__pycache__/` | zaśmiecenie, nie przeniesione |

## D. Czego nie było i trzeba zbudować

| Co | Dlaczego to jest konieczne tutaj, a nie było tam |
|---|---|
| **Domena stosowalności** (`src/applicability.py`) | poprzedni projekt sam to odkrył: na kontrolach nieaktywnych (kofeina, atropina, nalokson) model dawał atrybucje tak duże jak dla selektywnych leków, bo ChEMBL zawiera prawie wyłącznie związki aktywne. Nalokson miał 13 bitów powyżej progu 0.1 ΔpKi; największa atrybucja w całym benchmarku należała do kofeiny (0.51). Tam to był akapit w limitacjach. Tutaj twoje 30 związków to dokładnie ten przypadek: niezmierzone cząsteczki, część prawdopodobnie poza domeną. Bez tego modułu ranking nie ma interpretacji |
| **Niepewność predykcji** (conformal prediction albo rozrzut ensemble) | tam liczyło się R² na całym zbiorze testowym. Tutaj potrzebna jest niepewność **per związek**, bo wskazujesz 2–3 cząsteczki, nie średnią |
| **Kontrola wycieku dla nowych związków** (`src/data.py:leakage_check()`) | tam nie było zbioru prospektywnego. Tutaj trzeba sprawdzić, czy któryś z 30 związków nie siedzi już w ChEMBL z pomiarem Ki — jeśli siedzi, predykcja na nim nie jest predykcją |
| **Baseline 1-NN po Tanimoto** | sprawdzenie, czy model robi coś więcej niż szukanie najbliższego analogu. Przy zbiorach ChEMBL zdominowanych przez serie analogów to bardzo możliwe, a bez tej kontroli R² = 0.6 wygląda lepiej niż jest |
| **Atrybucja na poziomie atomów** (`src/explain.py:atom_attribution()`) | tam zostawano na poziomie bitów i siatek fragmentów. Dla 2–3 związków wiodących czytelniejsza jest jedna cząsteczka z pokolorowanymi atomami. Uwaga: bity Morgana się nakładają, więc rzutowanie bit→atom nie jest addytywne i schemat podziału wkładu trzeba opisać |
| **Dziennik decyzji** (`docs/DECYZJE.md`, `docs/DZIENNIK.md`) | w poprzednim repo uzasadnienia były rozsypane po komentarzach w notebookach. Przy obronie na SKN łatwiej mieć je w jednym miejscu |

## E. Dwa wnioski z poprzedniego projektu, które warto tu wykorzystać

Nie jako kod, ale jako wiedzę, która oszczędza pracę:

1. **Multi-task nie rozplata receptorów, miesza je.** Oczekiwanie było takie, że
   wspólny enkoder rozdzieli sygnał D2 i 5-HT2A. Wyszło odwrotnie: atrybucje
   per-receptor były bardziej podobne pod multi-task (cosinus 0.51) niż przy
   niezależnych modelach (0.29; Mann-Whitney p < 0.001). Jeśli chcesz
   wyjaśnień osobno dla D2 i osobno dla 5-HT7, to jest argument za dwoma
   niezależnymi modelami — i jednocześnie powód, żeby nie budować tu
   `TwoHeadMLP`.

2. **Odejmowanie dwóch predykcji wzmacnia szum.** Podejście post-hoc miało
   najniższą stabilność wyjaśnień między seedami (Kendall τ = 0.62 vs 0.80 dla
   modelu trenowanego bezpośrednio na ΔpKi). Jeżeli overlap D2/5-HT7 wyjdzie
   za mały na model bezpośredni i zostaniesz z odejmowaniem, trzeba to zgłosić
   jako znane ograniczenie, a nie odkrywać ponownie.
