# reference/ — materiały z poprzedniego projektu

Zawartość `qsar_interpretability/` pochodzi z
[ivnbl/QSAR_interpretability](https://github.com/ivnbl/QSAR_interpretability),
branch `main`, commit `6fd2cf9`. To **własny kod autora** z poprzedniego
projektu (D2 / 5-HT2A), przeniesiony tu świadomie.

| Plik | Co to |
|---|---|
| `01_data.ipynb` … `04_benchmark.ipynb` | notebooki poprzedniego projektu, **outputy wyczyszczone** |
| `benchmark_dataset_f.ipynb` | jednorazowy skrypt budujący tamten zbiór benchmarkowy |
| `explanation_benchmark_dataset_D2_5HT2A.csv` | 18 związków referencyjnych dla D2/5-HT2A; tutaj wzór formatu, nie dane do użycia |
| `README_old_project.md` | README poprzedniego projektu, z wynikami i wnioskami |

## Jak tego używać

**Do kopiowania komórek, nie do uruchamiania.** Notebooki odwołują się do
`utils.py` w katalogu obok siebie i do plików `data.pkl` / `models.pkl`,
których tu nie ma. Nie próbuj ich odpalać — otwórz, znajdź komórkę, przenieś
do odpowiedniego miejsca w `src/` lub `notebooks/`.

Mapa "co gdzie leży" jest w [`../docs/OCENA_STAREGO_REPO.md`](../docs/OCENA_STAREGO_REPO.md).

`utils.py` z tamtego repo jest już przeniesiony do `src/utils.py` bez zmian
w kodzie, więc nie ma go tutaj ponownie.
