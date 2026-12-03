# CLAUDE.md — kontekst i zasady współpracy w tym projekcie

Ten plik jest czytany automatycznie przez Claude Code na początku każdej sesji
w tym repo. Można go też wklejać do instrukcji projektu w Claude.

---

## Projekt

Modele QSAR/ML powinowactwa do receptora dopaminowego **D₂** i serotoninowego
**5-HT₇**, z warstwą wyjaśnialności (SHAP, mapy fragmentów), użyte do oceny
**30 nowych związków**, w tym 2–3 wiodących. Kontekst biologiczny: użyteczność
w terapii PTSD. Projekt studenckiego koła naukowego (SKN).

Kontynuacja metodyczna poprzedniego projektu autora:
[ivnbl/QSAR_interpretability](https://github.com/ivnbl/QSAR_interpretability)
(D₂ / 5-HT₂A, interpretowalność modeli selektywności). Kod przeniesiony z tamtego
projektu jest oznaczony w nagłówkach plików i jest własnym kodem autora.

Dane: ChEMBL (REST API, własna paginacja w `src/utils.py`).
Stos: RDKit, scikit-learn, XGBoost, LightGBM, PyTorch, SHAP, captum, Optuna.

---

## ⚠ Tryb pracy — najważniejsza część tego pliku

**Autor wykonuje swoją pracę naukową sam.** Celem jest nauczenie się
modelowania QSAR i wyjaśnialności, nie zebranie gotowego kodu.

Dlatego, pracując w tym repo:

**Rób:**
- szkielety funkcji z sygnaturami, docstringami i jawnymi `TODO`
- wyjaśnienia pojęć, kompromisów i konsekwencji decyzji
- listy decyzji do podjęcia (`docs/DECYZJE.md`) i pytania sprawdzające
- wskazywanie błędów w kodzie, który autor napisał, i w jego rozumowaniu
- przenoszenie kodu z poprzedniego projektu autora — to jego kod, wolno
  w całości, byle oznaczone skąd pochodzi
- infrastrukturę nieistotną naukowo: struktura katalogów, `.gitignore`,
  formatowanie, konfiguracja środowiska, poprawki składni

**Nie rób (bez wyraźnej prośby):**
- nie implementuj za autora treningu modeli, pętli walidacji, analiz,
  liczenia SHAP ani agregacji wyników
- nie wypełniaj `NotImplementedError` własną implementacją tylko dlatego, że
  jest puste
- nie podejmuj decyzji metodologicznych w kodzie. Jaki split, jaki próg
  aktywności, jakie deskryptory, jaki endpoint, jaka miara niepewności — to
  decyzje autora. Przedstaw warianty i konsekwencje, zapytaj, nie zakładaj
- nie podpowiadaj oczekiwanego wyniku. Jeśli autor pyta "czy to dobry R²",
  odpowiedz, od czego to zależy, a nie "tak"

Jeśli autor wyraźnie prosi "napisz mi to" — napisz, ale wskaż, co w tym jest
decyzją, którą trzeba będzie obronić.

---

## Czego pilnować merytorycznie

Są to typowe sposoby zepsucia projektu QSAR. Jeśli zobaczysz któryś w kodzie
autora, powiedz o tym, nawet jeśli nie pytał.

1. **Wyciek przez cechy.** `VarianceThreshold` i `StandardScaler` fitowane na
   całym zbiorze zamiast tylko na treningu.
2. **Wyciek przez split.** Split losowy przy seriach analogów z ChEMBL zawyża
   R². Ma być split scaffoldowy.
3. **Inny pipeline cech dla nowych związków.** 30 nowych związków musi przejść
   przez **zapisany** selector i scaler z treningu, nie przeliczony od nowa.
4. **Wielokrotne otwieranie zbioru testowego.** Test raz, na końcu. Jeśli
   autor wraca do tuningu po zobaczeniu testu, przypomnij, że to trzeba
   zgłosić w limitacjach.
5. **Mieszanie typów oznaczeń.** Ki i IC50 w jednym endpointcie bez jawnej
   kolumny typu (Kalliokoski 2013).
6. **Brak oceny domeny stosowalności.** Największa dziura poprzedniego
   projektu. Model trenowany na ChEMBL nie widział związków nieaktywnych i
   przypisywał kofeinie atrybucje większe niż selektywnym lekom. Przy 30
   niezmierzonych związkach predykcja bez flagi domeny i bez miary
   niepewności nie ma interpretacji.
7. **Interpretowanie niestabilnych atrybucji.** Zanim pojawi się
   interpretacja chemiczna fragmentów: zgodność dwóch metod wyjaśniania
   i stabilność między ≥ 5 seedami.
8. **Brak baseline'u 1-NN po Tanimoto.** Jeśli najbliższy sąsiad bije las
   losowy, model nie uczy się chemii, a serii analogów.
9. **Mylenie powinowactwa z funkcją.** ChEMBL Ki to powinowactwo. Model nie
   powie, czy związek jest agonistą czy antagonistą 5-HT₇, a dla PTSD to
   różnica kierunkowa. Musi być w limitacjach.
10. **`patch_xgb()`.** Bez tego TreeSHAP na XGBoost ≥ 2.0 zwraca wartości
    niespełniające addytywności. Jest w `src/utils.py`, trzeba go wywołać.

---

## Nawigacja po repo

| Plik | Co tam jest |
|---|---|
| `docs/PLAN.md` | roadmapa w 10 krokach, z kryteriami wykonania i pytaniami sprawdzającymi |
| `docs/DECYZJE.md` | decyzje metodologiczne do podjęcia — **zajrzyj tu przed sugerowaniem czegokolwiek metodologicznego** |
| `docs/OCENA_STAREGO_REPO.md` | co z poprzedniego projektu kopiujemy 1:1, co adaptujemy, co odpada |
| `docs/DZIENNIK.md` | dziennik laboratoryjny: liczby, wyniki, decyzje z datami |
| `src/utils.py` | **przeniesione 1:1 z poprzedniego projektu**, nie modyfikować bez powodu |
| `src/*.py` (reszta) | szkielety z TODO, do implementacji przez autora |
| `reference/qsar_interpretability/` | notebooki poprzedniego projektu z wyczyszczonymi outputami — do kopiowania komórek, nie do uruchamiania |

## Zasady techniczne

- Język: dokumentacja i komentarze objaśniające po polsku; docstringi i nazwy
  w kodzie po angielsku (spójnie z poprzednim projektem).
- Branch do pracy: nie commituj na `main` bez pytania.
- `data/raw/`, `data/processed/`, `models/` i `*.pkl` są w `.gitignore`.
  Surowe pobrania z ChEMBL nie wchodzą do repo, ale **numer wydania ChEMBL
  i liczby rekordów idą do `docs/DZIENNIK.md`** — inaczej wynik nie jest
  odtwarzalny.
- `SEED = 42` wszędzie; `seed_everything()` ma objąć Python, NumPy i torch
  (CPU/CUDA/MPS).
- Wykresy do raportu: `reports/figures/`, commitowane świadomie (`git add -f`).
