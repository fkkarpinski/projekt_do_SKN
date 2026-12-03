"""
data.py — pobranie i kuracja danych D2 / 5-HT7.

Cała ciężka robota (REST z paginacją, retry, konwersja do pChEMBL, usuwanie soli,
kanonikalizacja, agregacja replik medianą) jest już w src/utils.py. Ten plik to
warstwa na to: składa zbiory per-receptor, buduje zbiór overlap i zapisuje wynik.

Do zaimplementowania. Każda funkcja ma kontrakt w docstringu.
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

    TODO: get_fp() i get_scaffold() z utils.py, zastosowane kolumnowo;
          wiersze z fp = None odpadają.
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
    config.MIN_OVERLAP_FOR_DELTA. 5-HT7 jest w ChEMBL słabiej obsadzony niż
    D2, więc overlap może wyjść rzędu setek, a nie tysięcy. Jeżeli wyjdzie mało:
      - ENDPOINT "delta" przestaje mieć sens (za mało danych na bezpośrednie
        modelowanie różnicy),
      - zostają dwa niezależne modele pKi i ewentualne odejmowanie predykcji
        post-hoc. Uwaga: różnica dwóch niezależnych predykcji ma większy błąd
        niż każda z nich osobno, a atrybucje SHAP liczone z takiej różnicy są
        wyraźnie mniej stabilne niż z modelu trenowanego wprost na ΔpKi.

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

    Jeden plik .pkl jest najprostszy, ale pickle nie jest przenośny między
    wersjami pandas/numpy — po aktualizacji środowiska może przestać się
    odczytywać.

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
    Krok obowiązkowy. Jeżeli związek "nowy" siedzi już w ChEMBL z pomiarem Ki,
    to predykcja na nim nie jest predykcją.
    Trzy poziomy do sprawdzenia, w tej kolejności:
      1. identyczne kanoniczne SMILES
      2. identyczny scaffold Murcko (to nie wyciek, ale podnosi optymizm oceny)
      3. maksymalne Tanimoto do zbioru treningowego

    Wynik wchodzi do raportu jako tabela, nawet jeśli nic nie znaleziono —
    negatywna kontrola też jest wynikiem.

    TODO: zaimplementuj; użyj utils.get_fp i DataStructs.BulkTanimotoSimilarity.
    """
    raise NotImplementedError
