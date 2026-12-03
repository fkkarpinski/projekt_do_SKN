# Plan projektu i roadmapa

Cel: model powinowactwa do D₂ i 5-HT₇ z warstwą wyjaśnialności, użyty do oceny
30 nowych związków, w tym 2–3 wiodących. Kontekst biologiczny: użyteczność
w terapii PTSD.

Kroki są ułożone tak, że każdy ma **kryterium wykonania** — rzecz, którą da się
sprawdzić, zamiast "zrobione". Pytania sprawdzające na końcu każdego kroku są do
odpowiedzenia przed przejściem dalej; jeśli odpowiedź nie przychodzi, krok nie
jest skończony.

---

## Krok 0 — Decyzje i ustalenia (przed kodem)

Przeczytaj [`DECYZJE.md`](DECYZJE.md).

**D0 jest ustawione wstępnie: profil dualny** (wysokie powinowactwo do obu
receptorów), `config.RANK_CRITERION = "dual"`. To odblokowuje kryterium
rankingu, ale nie zamyka sprawy — zostają dwie rzeczy: wybór agregacji
(`min` vs `mean`, patrz D0 punkt 1) i odpowiedź, czy wysokie powinowactwo do
D₂ jest w PTSD celem, czy obciążeniem. Drugie wymaga przeglądu literatury
i może odwrócić decyzję na `selective_5ht7`.

Zostają pytania otwarte 1–5. Reszta decyzji potrzebuje liczb z Kroku 1.

**Kryterium wykonania:** w `DECYZJE.md` D0 poparte literaturą (albo świadomie
oznaczone jako roboczy wybór) i odpowiedzi na pytania otwarte.

---

## Krok 1 — Dane: pobranie i kuracja ⚠ punkt rozstrzygający

Kod: `src/data.py` (szkielet), `src/utils.py:fetch_curate()` (gotowe).

1. Potwierdź ChEMBL ID dla 5-HT₇. `config.TARGETS` ma `CHEMBL3356`
   (prawdopodobnie ludzki HTR7, UniProt P34969) — **sprawdź sam**, że to
   `single protein` / `Homo sapiens`, a nie cel złożony albo ortolog.
2. Pobierz dane dla D₂ i 5-HT₇. Zapisz **surową kopię** do `data/raw/`
   przed jakąkolwiek obróbką — ChEMBL zmienia się między wydaniami.
   Zanotuj numer wydania ChEMBL w `DZIENNIK.md`.
3. Policz zbiór overlap (związki zmierzone na obu receptorach).

**Kryterium wykonania:** w `DZIENNIK.md` wpisane: wydanie ChEMBL, liczba
rekordów i unikalnych struktur per receptor, zakres pKi, rozmiar overlapu.

**Pytania sprawdzające:**
- Ile związków ma 5-HT₇? Jeśli to mniej niż ~1 500 unikalnych struktur,
  co to zmienia w wyborze modelu (pojemność vs regularyzacja)?
- Ile ma overlap? Jeśli mniej niż 500 — czy nadal chcesz modelować ΔpKi
  bezpośrednio? (patrz D1)
- Jaki jest rozkład liczby pomiarów per związek? Związek z jednym pomiarem Ki
  i związek z dwudziestoma mają tę samą wagę w treningu. Czy to ci przeszkadza?
- `fetch_curate()` agreguje repliki medianą i **nie zapisuje ich rozrzutu**.
  Ile wynosi typowy rozrzut między replikami? To jest dolna granica błędu,
  jakiego model może osiągnąć — jeśli repliki różnią się o 0.5 jednostki pKi,
  RMSE = 0.5 to sufit, nie porażka.

---

## Krok 2 — EDA i split

Kod: `src/splits.py` (szkielet), `notebooks/01_data.ipynb`.

Standardowy zestaw: rozkłady pKi per receptor, zależność między receptorami na
zbiorze overlap, rozkład ΔpKi, liczebność scaffoldów. Dodaj panel z rozkładem
liczby pomiarów per związek.

Split scaffoldowy 70/15/15 — `utils.three_way_scaffold_split()`.

**Kryterium wykonania:** `split_report()` pokazuje n związków i n scaffoldów
per podzbiór, assert na rozłączność zbiorów scaffoldów przechodzi.

**Pytania sprawdzające:**
- Czy średnie pKi w train i test różnią się o więcej niż ~0.3 jednostki?
  Jeśli tak, R² na teście nie jest porównywalne z walidacyjnym i trzeba to
  powiedzieć wprost.
- Ile jest unikalnych scaffoldów względem liczby związków? Jeśli 200 związków
  na 15 scaffoldów, split scaffoldowy jest bardzo surowy i niskie R² nie
  znaczy, że model jest zły.
- Jaki jest największy scaffold? Jeśli jedna seria analogów to 30% zbioru,
  wpadnie cała do jednego podzbioru i zdominuje jego statystyki.

---

## Krok 3 — Baseline

Kod: `src/models.py:train_baselines()`.

RF / XGBoost / LightGBM / MLP z domyślnymi hiperparametrami. Plus **dwa
baseline'y kontrolne**:

- predykcja = średnia pKi treningu (R² ≈ 0 — sprawdzenie, że pipeline nie jest
  zepsuty w drugą stronę)
- **1-NN po Tanimoto**: predykcja = pKi najbliższego sąsiada fingerprintowego.
  Jeśli to bije las losowy, problem jest zdominowany przez serie analogów i
  trzeba o tym napisać, zamiast chwalić się R² = 0.6.

**Kryterium wykonania:** tabela z R²/RMSE/MAE train i val dla wszystkich
rodzin + dwa baseline'y, wpisana do `DZIENNIK.md`. Test **nietykany**.

**Pytania sprawdzające:**
- Czy R² treningowe jest bliskie 1 przy niskim walidacyjnym? To przeuczenie,
  nie sukces — i przy małym 5-HT₇ bardzo prawdopodobne.
- Czy 1-NN jest konkurencyjny? Co to mówi o tym, czego model się uczy?

---

## Krok 4 — Tuning i ewaluacja na teście

Kod: `src/models.py:tune()`, `final_test_eval()`.

Optuna. Zacznij z `n_trials=10`, żeby sprawdzić, że pipeline działa, potem
pełny przebieg. Patrz D8 (pojedynczy val vs CV scaffoldowa).

**Test otwierasz raz, na końcu.** Jeśli wynik cię nie zadowoli i wrócisz do
tuningu, test przestaje być testem i trzeba to napisać w limitacjach.

**Kryterium wykonania:** tuning pobił baseline (jeśli nie pobił — to też
wynik, zapisz go). Jedna tabela z wynikiem testowym dla wybranego modelu.

**Pytania sprawdzające:**
- O ile tuning poprawił wynik względem baseline'u? Jeśli o 0.02 R², czy warto
  było i czy ta różnica jest większa niż rozrzut między seedami?
- Czy wybrane hiperparametry mają sens chemiczny/statystyczny, czy to zbieg
  okoliczności na szumnej walidacji?

---

## Krok 5 — Domena stosowalności i niepewność ⚠ nowe, konieczne

Kod: `src/applicability.py`.

1. Tanimoto do zbioru treningowego (`tanimoto_to_training`)
2. Próg domeny wyznaczony **z własnych danych**, nie z literatury
   (`ad_threshold_from_training`)
3. Kontrola zakresu deskryptorów (`descriptor_range_check`)
4. Przedziały predykcyjne — patrz D5

Dlaczego to nie jest opcjonalne: model trenowany na ChEMBL nie ma pojęcia
„nieaktywny", bo baza zawiera prawie wyłącznie związki aktywne. Dla cząsteczki
spoza rozkładu treningowego rozdziela atrybucje między wyuczone wzorce, które
częściowo się kasują, i zwraca dużą, pewnie wyglądającą liczbę bez podstaw.
30 niezmierzonych związków to dokładnie ten przypadek.

**Kryterium wykonania:** każda predykcja wychodzi z trzema liczbami:
wartość, miara niepewności, flaga domeny.

**Pytania sprawdzające:**
- Czy twoje przedziały faktycznie mają zadeklarowane pokrycie? Sprawdź to na
  zbiorze testowym: jaki % prawdziwych wartości wpada w przedział 90%?
  Jeśli 70%, przedziały są za wąskie i nie wolno ich tak nazywać.
- Ile ze związków treningowych samo jest "poza domeną" przy twoim progu?
  Jeśli 30%, próg jest za ostry.

---

## Krok 6 — Wyjaśnialność

Kod: `src/explain.py`.

1. TreeSHAP (pamiętaj o `utils.patch_xgb()`) i/lub GradientSHAP
2. `expand_shap_to_fp()` — porównywalność między modelami
3. **Kontrola zgodności** dwóch metod (`consistency_check`) — zrób ją ZANIM
   zaczniesz interpretować fragmenty. Tania, ratuje przed opowiadaniem o
   artefakcie metody
4. **Kontrola stabilności** między 5 seedami (`stability_check`) — jeśli
   Kendall τ jest niskie, mapa fragmentów jednego związku jest w dużej części
   szumem
5. Mapy fragmentów (`draw_fragment_grid` — gotowe) i opcjonalnie atrybucja
   na atomach (`atom_attribution` — do zrobienia, uwaga na nieaddytywność)

**Kryterium wykonania:** zgodność między metodami (Spearman) i stabilność
między seedami (Kendall τ) policzone i zapisane, zanim pojawi się pierwsza
interpretacja chemiczna.

**Pytania sprawdzające:**
- Czy fragmenty z najwyższą atrybucją są chemicznie sensowne? Czy
  rozpoznajesz wśród nich znane elementy farmakoforu aminergicznego
  (zasadowa amina, pierścień aromatyczny w określonej odległości)?
- Jeśli nie rozpoznajesz — czy model znalazł coś nowego, czy znalazł artefakt
  zbioru danych (np. bit obecny tylko w jednej serii analogów)? Jak to
  rozróżnisz? Policz, w ilu różnych scaffoldach występuje dany bit.
- Czy wysoka atrybucja oznacza wysoką pewność? **Nie.** Zawsze pokazuj mapę
  fragmentów razem z flagą domeny z Kroku 5.

---

## Krok 7 — 30 nowych związków

Kod: `src/screen.py`. Kolejność nie jest dowolna.

1. Wczytanie i walidacja (`load_new_compounds`) — parsowalność SMILES,
   duplikaty po kanonikalizacji, unikalne id, 2–3 oznaczone jako wiodące
2. **Kontrola wycieku** (`data.leakage_check`) — czy któryś związek jest już
   w ChEMBL z pomiarem Ki. Jeśli jest, predykcja na nim nie jest predykcją
3. Cechy **tym samym** pipeline'em (zapisany selector i scaler z treningu)
4. Predykcja na oba receptory
5. Domena i niepewność (Krok 5)
6. Ranking według kryterium z D0/D1
7. Tabela wyników dla wszystkich 30, nie tylko wiodących

**Kryterium wykonania:** tabela 30 wierszy z predykcją, niepewnością i flagami
domeny obok siebie. Tabela wycieku zaraportowana nawet jeśli pusta.

**Pytania sprawdzające:**
- Ile z 30 związków wypada poza domenę stosowalności? Jeśli większość, model
  nie jest narzędziem do oceny tego zestawu i to jest uczciwy wniosek.
- Czy 2–3 wiodące wypadają wysoko? Jeśli tak — czy dlatego, że są podobne do
  czegoś w treningu, czy dlatego, że model widzi w nich coś specyficznego?
  Sprawdź max Tanimoto każdego z nich.
- Czy ranking jest wrażliwy na wybór modelu? Przepuść zestaw przez RF i przez
  MLP. Jeśli kolejność pierwszej piątki się zmienia, ranking jest szumny i
  trzeba podać go jako grupy, nie jako kolejność.

---

## Krok 8 — Analiza 2–3 związków wiodących

Kod: `src/explain.py:explain_compound()`.

Dla każdego: predykcja z przedziałem, ocena domeny, top-k fragmentów z SHAP,
obrazek cząsteczki z zaznaczonymi fragmentami, najbliższe analogi ze zbioru
treningowego z ich zmierzonymi pKi.

Ten ostatni element jest ważny: pokazanie
"model przewiduje pKi 8.3, a najbliższy analog treningowy (Tanimoto 0.61) ma
zmierzone 8.1" jest mocniejszym argumentem niż sama predykcja.

**Kryterium wykonania:** jedna strona na związek, z predykcją, niepewnością,
domeną, fragmentami i analogami.

---

## Krok 9 — Raport

Co musi się znaleźć, żeby praca była do obrony:

- metodyka: receptory, wydanie ChEMBL, kuracja, reprezentacja, split, modele
- **wszystkie decyzje z `DECYZJE.md` z uzasadnieniami**
- wyniki: baseline, tuning, test; z 1-NN jako punktem odniesienia
- kontrole: zgodność metod wyjaśniania, stabilność między seedami, pokrycie
  przedziałów
- tabela 30 związków
- analiza wiodących
- **limitacje**, co najmniej: (a) Ki to powinowactwo, nie funkcja — model nie
  rozróżnia agonisty od antagonisty, (b) ChEMBL nie zawiera nieaktywnych, więc
  model nie reprezentuje nieaktywności, (c) rozmiar zbioru 5-HT₇, (d) brak
  walidacji eksperymentalnej dla 30 związków, (e) rozrzut replik jako dolna
  granica możliwego błędu

---

## Czego nie robić (chyba że zostanie czas)

- analizy par molekularnych (MMP) — przy zbiorach ChEMBL to dziesiątki tysięcy
  par i osobny projekt
- benchmarku odzyskiwania farmakoforów dla 5-HT₇ (dni pracy literaturowej, D9)
- GNN jako trzeciej rodziny modeli
- porównywania wszystkich trzech sposobów modelowania pary receptorów
  (wprost na ΔpKi / dwa niezależne modele / multi-task) — to osobne pytanie
  metodologiczne, a nie droga do oceny 30 związków
