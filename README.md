# D2 / 5-HT7 — modele QSAR i wyjaśnialność w kontekście PTSD

Projekt SKN. Budujemy modele powinowactwa do receptora dopaminowego **D₂** i
serotoninowego **5-HT₇**, dodajemy warstwę wyjaśnialności (XAI) i używamy ich do
oceny **30 nowych związków**, w tym 2–3 związków wiodących.

> **Jak pracujemy w tym repo.** Szkielety, interfejsy i TODO są przygotowane;
> implementacja modeli i analiz jest po stronie autora. Decyzje metodologiczne są
> spisane w `docs/DECYZJE.md` i mają zostać podjęte świadomie.
>
> Katalog `docs/` (plan, decyzje, dziennik laboratoryjny) jest celowo poza
> repozytorium — notatki robocze zostają lokalnie. Kod odwołuje się do tych
> plików w komentarzach; szukaj ich w swoim katalogu roboczym, nie na GitHubie.

---

## 1. Charakter projektu

Projekt jest **prospektywny**: model ma wydać ocenę 30 konkretnych,
niezmierzonych związków, a nie tylko osiągnąć dobre R² na zbiorze testowym.
To przesuwa środek ciężkości względem typowego ćwiczenia QSAR:

- walidacja musi obejmować **domenę stosowalności i niepewność predykcji**,
  bo ranking cząsteczek bez tych dwóch rzeczy nie ma interpretacji
- wyjaśnialność potrzebna jest **per związek** (mapy fragmentów dla 2–3
  wiodących), nie tylko jako globalna ważność cech
- główne ryzyka to ekstrapolacja poza domenę i wyciek danych z ChEMBL

Jedna rzecz, o której trzeba pamiętać od początku: **model trenowany na ChEMBL
nie ma pojęcia „nieaktywny"**. Baza zawiera prawie wyłącznie związki aktywne,
więc model nigdy nie widzi nieaktywności i nie umie jej reprezentować. Dla
cząsteczki spoza rozkładu treningowego rozdziela atrybucje między wyuczone
wzorce i potrafi zwrócić dużą, pewnie wyglądającą liczbę bez podstaw. Dla 30
nowych związków ocena domeny stosowalności nie jest dodatkiem, jest warunkiem,
żeby wynik cokolwiek znaczył.

## 2. Struktura repo

```
.
├── README.md
├── requirements.txt
├── src/
│   ├── utils.py                  funkcje pomocnicze (gotowe)
│   ├── config.py                 cele ChEMBL, progi, stałe        [TODO]
│   ├── data.py                   pobranie + kuracja + zbiór overlap [TODO]
│   ├── features.py               deskryptory / fingerprinty        [TODO]
│   ├── splits.py                 splity (opakowanie na utils)      [TODO]
│   ├── models.py                 definicje i trening modeli        [TODO]
│   ├── explain.py                SHAP + mapowanie bit → fragment   [TODO]
│   ├── applicability.py          domena stosowalności, niepewność  [TODO]
│   └── screen.py                 ocena 30 nowych związków          [TODO]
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
└── docs/                         notatki robocze, tylko lokalnie (gitignore)
    ├── PLAN.md                   plan i roadmapa w krokach
    ├── DECYZJE.md                decyzje metodologiczne do podjęcia
    └── DZIENNIK.md               dziennik laboratoryjny
```

## 3. Receptory i dane

| Cel | ChEMBL ID | Uwaga |
|---|---|---|
| Dopamina D₂ | `CHEMBL217` | ~9 800 rekordów Ki |
| Serotonina 5-HT₇ | `CHEMBL3356` | **do weryfikacji** — potwierdź ID i liczbę rekordów Ki w pierwszym kroku |

5-HT₇ ma w ChEMBL istotnie mniej danych niż receptory lepiej obsadzone.
To nie jest szczegół techniczny: jeżeli zbiór **overlap** (związki zmierzone na
obu receptorach) będzie mały (< ~500), bezpośrednie modelowanie ΔpKi przestaje
być sensowne i zostają dwa niezależne modele jednoreceptorowe. Pierwszy krok
projektu to policzenie tego, zanim cokolwiek innego.

## 4. Środowisko

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name d2-5ht7
```

Jeżeli `pip install rdkit` nie zadziała: `conda install -c conda-forge rdkit`.

## 5. Roadmapa

Szczegóły, kryteria wykonania i pytania sprawdzające: `docs/PLAN.md` (lokalnie).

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

## 6. Licencja

MIT, patrz [`LICENSE`](LICENSE).
