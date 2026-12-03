# D2 / 5-HT7 — modele QSAR i wyjaśnialność w kontekście PTSD

Projekt SKN. Budujemy modele powinowactwa do receptora dopaminowego **D₂** i
serotoninowego **5-HT₇**, dodajemy warstwę wyjaśnialności (XAI) i używamy ich do
oceny **30 nowych związków**, w tym 2–3 związków wiodących.

Projekt jest kontynuacją metodyczną [ivnbl/QSAR_interpretability](https://github.com/ivnbl/QSAR_interpretability)
(D₂ / 5-HT₂A). Kod przeniesiony z tamtego projektu jest oznaczony w nagłówkach
plików — to kod autora, nie generowany tutaj od nowa.

> **Jak pracujemy w tym repo.** Szkielety, interfejsy i TODO są przygotowane;
> implementacja modeli i analiz jest po stronie autora. Decyzje metodologiczne są
> spisane w [`docs/DECYZJE.md`](docs/DECYZJE.md) i mają zostać podjęte świadomie,
> a nie odziedziczone po poprzednim projekcie.

---

## 1. Co jest inne niż w poprzednim projekcie

Poprzedni projekt był **badaniem metodologicznym**: pytanie brzmiało "czy sposób
postawienia zadania predykcyjnego zmienia jakość wyjaśnień?", a dane służyły do
testowania hipotez EH1–EH4.

Ten projekt jest **prospektywny**: model ma wydać ocenę 30 konkretnych,
niezmierzonych związków. To przesuwa środek ciężkości:

| | Poprzedni projekt | Ten projekt |
|---|---|---|
| Cel | porównanie 3 podejść (A/B/C) do modelowania selektywności | ocena i priorytetyzacja 30 nowych związków |
| Walidacja | R² na splicie scaffoldowym + benchmark farmakoforowy | to samo **plus domena stosowalności i niepewność predykcji** |
| Wyjaśnialność | miary globalne (stabilność, entropia) | mapy fragmentów per-związek dla 2–3 wiodących |
| Krytyczne ryzyko | niedoszacowana moc testu (n = 7) | ekstrapolacja poza domenę i wyciek danych z ChEMBL |

Z poprzedniego projektu płynie jeden wniosek, który trzeba tu obsłużyć wprost:
**model trenowany na ChEMBL nie ma pojęcia "nieaktywny"** — kofeinie i naloksonowi
przypisywał atrybucje większe niż prawdziwie selektywnym lekom. Dla 30 nowych
związków ocena domeny stosowalności nie jest dodatkiem, jest warunkiem, żeby
wynik cokolwiek znaczył.

## 2. Struktura repo

```
.
├── README.md
├── requirements.txt
├── CLAUDE.md                     kontekst projektu dla sesji z Claude
├── src/
│   ├── utils.py                  ← PRZENIESIONE 1:1 z poprzedniego projektu
│   ├── config.py                 cele ChEMBL, progi, stałe        [TODO]
│   ├── data.py                   pobranie + kuracja + zbiór overlap [TODO]
│   ├── features.py               deskryptory / fingerprinty        [TODO]
│   ├── splits.py                 splity (opakowanie na utils)      [TODO]
│   ├── models.py                 definicje i trening modeli        [TODO]
│   ├── explain.py                SHAP + mapowanie bit → fragment   [TODO]
│   ├── applicability.py          domena stosowalności, niepewność  [TODO, nowe]
│   └── screen.py                 ocena 30 nowych związków          [TODO, nowe]
├── notebooks/
│   ├── 01_data.ipynb
│   ├── 02_models.ipynb
│   ├── 03_explanations.ipynb
│   └── 04_screening.ipynb
├── data/
│   ├── raw/                      surowe pobrania z ChEMBL (gitignore)
│   ├── processed/                dane po kuracji (gitignore)
│   └── external/
│       └── nowe_zwiazki_TEMPLATE.csv   szablon na 30 związków
├── models/                       zapisane modele (gitignore)
├── reports/figures/              wykresy do prezentacji
├── docs/
│   ├── PLAN.md                   plan i roadmapa w krokach
│   ├── DECYZJE.md                decyzje metodologiczne do podjęcia
│   ├── OCENA_STAREGO_REPO.md     co kopiujemy / adaptujemy / odpada
│   └── DZIENNIK.md               dziennik laboratoryjny
└── reference/qsar_interpretability/
    notebooki i dane poprzedniego projektu (outputy wyczyszczone),
    do kopiowania komórek — nie do uruchamiania w tym repo
```

## 3. Receptory i dane

| Cel | ChEMBL ID | Uwaga |
|---|---|---|
| Dopamina D₂ | `CHEMBL217` | sprawdzone w poprzednim projekcie, ~9 800 rekordów Ki |
| Serotonina 5-HT₇ | `CHEMBL3356` | **do weryfikacji** — potwierdź ID i liczbę rekordów Ki w pierwszym kroku |

5-HT₇ ma w ChEMBL istotnie mniej danych niż 5-HT₂A. To nie jest szczegół
techniczny: jeżeli zbiór **overlap** (związki zmierzone na obu receptorach) będzie
mały (< ~500), bezpośrednie modelowanie ΔpKi przestaje być sensowne i zostają dwa
niezależne modele jednoreceptorowe. Pierwszy krok projektu to policzenie tego,
zanim cokolwiek innego.

## 4. Środowisko

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name d2-5ht7
```

Jeżeli `pip install rdkit` nie zadziała: `conda install -c conda-forge rdkit`.

## 5. Roadmapa

Szczegóły, kryteria wykonania i pytania sprawdzające: [`docs/PLAN.md`](docs/PLAN.md).

| Krok | Co | Status |
|---|---|---|
| 0 | Decyzje metodologiczne (`docs/DECYZJE.md`) | ☐ |
| 1 | Dane: pobranie D₂ i 5-HT₇ z ChEMBL, kuracja, rozmiar overlapu | ☐ |
| 2 | EDA + split scaffoldowy | ☐ |
| 3 | Baseline modele (RF / XGB / LGBM / MLP) | ☐ |
| 4 | Tuning + ewaluacja na teście | ☐ |
| 5 | Domena stosowalności i niepewność predykcji | ☐ |
| 6 | Wyjaśnialność: SHAP + mapy fragmentów | ☐ |
| 7 | 30 nowych związków: kontrola wycieku, predykcja, ranking | ☐ |
| 8 | Pogłębiona analiza 2–3 związków wiodących | ☐ |
| 9 | Raport / prezentacja | ☐ |

## 6. Licencja i pochodzenie kodu

Kod w `src/utils.py` i w `reference/qsar_interpretability/` pochodzi z
poprzedniego projektu autora (MIT) i jest przeniesiony świadomie. Każdy taki plik
ma to zapisane w nagłówku.
