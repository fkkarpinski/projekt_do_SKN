"""
data.py — pobranie i kuracja danych D2 / 5-HT7.

Cała ciężka robota (REST z paginacją, retry, konwersja do pChEMBL, usuwanie soli,
kanonikalizacja, agregacja replik medianą) jest już zrobiona w src/utils.py
przeniesionym z poprzedniego projektu. Ten plik to warstwa na to: składa zbiory
per-receptor, buduje zbiór overlap i zapisuje wynik.

Do zaimplementowania przez autora. Każda funkcja ma kontrakt w docstringu.
"""

from __future__ import annotations

import pandas as pd

from . import config
from .utils import fetch_curate, get_fp, get_scaffold


def fetch_all(targets: dict | None = None,
              assay_types: list | None = None) -> dict[str, pd.DataFrame]:
    """Pobierz i wykuruj dane dla każdego celu.

    Parameters
    ----------
    targets : dict
        {nazwa: chembl_id}. Domyślnie config.TARGETS.
    assay_types : list
        Typy oznaczeń. Domyślnie config.ASSAY_FILTER.

    Returns
    -------
    dict[str, DataFrame]
        Dla każdej nazwy ramka z kolumnami:
        curated_smiles, pChEMBL, molecule_chembl_id, receptor.

    Notes
    -----
    To jest w praktyce pętla po fetch_curate() z utils.py. Zapisz surowy wynik
    do config.DATA_RAW, zanim cokolwiek z nim zrobisz — ChEMBL się zmienia
    między wydaniami i bez surowej kopii wynik przestaje być odtwarzalny.

    TODO:
      1. pętla po targets, wołanie fetch_curate(name, cid, assay_types)
      2. zapis surowych ramek do config.DATA_RAW / f"{name}_raw.parquet"
      3. wypisz dla każdego celu: liczbę rekordów, liczbę unikalnych struktur,
         zakres pChEMBL  -> przepisz to do docs/DZIENNIK.md
    """
    raise NotImplementedError


def add_representations(df: pd.DataFrame) -> pd.DataFrame:
    """Dodaj kolumny 'fp' (ECFP4) i 'scaffold' (Murcko), usuń wiersze bez fp.

    TODO: to dosłownie komórka 5 z reference/qsar_interpretability/01_data.ipynb.
          Możesz ją przenieść 1:1 — to twój kod.
    """
    raise NotImplementedError


def build_overlap(dfs: dict[str, pd.DataFrame],
                  receptor_a: str = "5HT7",
                  receptor_b: str = "D2") -> pd.DataFrame:
    """Zbuduj zbiór związków zmierzonych na OBU receptorach.

    Returns
    -------
    DataFrame z kolumnami pChEMBL_<a>, pChEMBL_<b>, delta = a − b,
    plus curated_smiles, fp, scaffold.

    Notes
    -----
    KRYTYCZNY MOMENT PROJEKTU. Wypisz len(overlap) i porównaj z
    config.MIN_OVERLAP_FOR_DELTA. W poprzednim projekcie (D2/5-HT2A) overlap
    miał ~2 700 związków. 5-HT7 jest słabiej obsadzony w ChEMBL, więc overlap
    może być rzędu setek. Jeżeli wyjdzie mało:
      - ENDPOINT "delta" przestaje mieć sens (za mało danych na bezpośrednie
        modelowanie różnicy),
      - zostają dwa niezależne modele pKi i ewentualne odejmowanie predykcji
        post-hoc, ze świadomością, że szum się sumuje (poprzedni projekt:
        podejście post-hoc miało najniższą stabilność wyjaśnień, τ = 0.62).

    Nie podejmuj tej decyzji w kodzie. Policz i wpisz liczbę do
    docs/DECYZJE.md (D1), potem wybierz.

    TODO:
      1. merge po 'curated_smiles'
      2. delta = pChEMBL_<a> − pChEMBL_<b>
      3. przelicz fp/scaffold dla zbioru overlap
      4. raport: n, rozkład delta, % związków z delta > 0
    """
    raise NotImplementedError


def save_processed(dfs: dict[str, pd.DataFrame],
                   overlap: pd.DataFrame,
                   splits: dict) -> None:
    """Zapisz wszystko, co potrzebne do kolejnych kroków.

    Poprzedni projekt używał jednego data.pkl z pickle. Działa, ale pickle nie
    jest przenośny między wersjami pandas/numpy.

    TODO [DECYZJA D7]: zostajemy przy pickle (prostsze, zgodne ze starym kodem)
                       czy parquet + osobny JSON na indeksy splitów (trwalsze)?
    """
    raise NotImplementedError


def leakage_check(new_compounds: pd.DataFrame,
                  training_smiles: set[str]) -> pd.DataFrame:
    """Sprawdź, czy któryś z 30 nowych związków jest już w danych treningowych.

    Parameters
    ----------
    new_compounds : DataFrame
        Musi mieć kolumnę 'curated_smiles' (po przejściu przez _curate_smiles,
        inaczej porównanie stringów nic nie znaczy).
    training_smiles : set[str]
        Kanoniczne SMILES ze zbioru treningowego.

    Returns
    -------
    DataFrame z kolumnami: compound_id, in_training (bool),
    exact_match_chembl_id, nearest_train_tanimoto, shares_scaffold_with_train.

    Notes
    -----
    Nowe względem poprzedniego projektu i obowiązkowe. Jeżeli związek "nowy"
    siedzi już w ChEMBL z pomiarem Ki, to predykcja na nim nie jest predykcją.
    Trzy poziomy do sprawdzenia, w tej kolejności:
      1. identyczne kanoniczne SMILES
      2. identyczny scaffold Murcko (to nie wyciek, ale podnosi optymizm oceny)
      3. maksymalne Tanimoto do zbioru treningowego

    Wynik wchodzi do raportu jako tabela, nawet jeśli nic nie znaleziono —
    negatywna kontrola też jest wynikiem.

    TODO: zaimplementuj; użyj utils.get_fp i DataStructs.BulkTanimotoSimilarity.
    """
    raise NotImplementedError
