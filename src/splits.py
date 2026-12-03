"""
splits.py — podział danych.

Funkcje three_way_scaffold_split(), scaffold_split() i scaffold_kfold()
są już w utils.py (przeniesione 1:1). Ten plik dodaje tylko to, czego poprzedni
projekt nie potrzebował, a ten potrzebuje.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import config
from .utils import scaffold_kfold, three_way_scaffold_split


def make_splits(df: pd.DataFrame, seed: int = config.SEED):
    """Split 70/15/15 po scaffoldach Murcko.

    TODO: opakowanie na three_way_scaffold_split z utils.py. Zwróć też raport:
          liczba scaffoldów w każdym podzbiorze i sprawdzenie, że zbiory
          scaffoldów są rozłączne (assert, nie print).
    """
    raise NotImplementedError


def split_report(df: pd.DataFrame, tr, va, te) -> pd.DataFrame:
    """Tabela: n związków, n scaffoldów, średnia i SD endpointu per podzbiór.

    Notes
    -----
    Split scaffoldowy potrafi wylosować podzbiór o przesuniętym rozkładzie
    endpointu. Jeśli średnie pKi w train i test różnią się o więcej niż ~0.3
    jednostki, R² na teście nie jest porównywalne z R² na walidacji i trzeba
    to w raporcie powiedzieć wprost (albo przelosować z innym seedem i to
    zgłosić — ale wtedy raportuj oba).

    TODO: implementacja.
    """
    raise NotImplementedError


def check_new_compounds_vs_train(new_smiles: list[str],
                                 train_df: pd.DataFrame) -> pd.DataFrame:
    """Czy 30 nowych związków dzieli scaffoldy ze zbiorem treningowym?

    Returns
    -------
    DataFrame: compound_id, scaffold, n_train_compounds_same_scaffold,
               max_tanimoto_to_train.

    Notes
    -----
    Nowe w tym projekcie. Jeśli związek wiodący ma scaffold obficie
    reprezentowany w treningu, predykcja na nim jest w zasadzie interpolacją
    i można jej ufać bardziej. Jeśli scaffold jest nowy — model ekstrapoluje
    i to musi być widoczne w tabeli wyników obok predykcji, nie w przypisie.

    TODO: implementacja (utils.get_scaffold + Tanimoto).
    """
    raise NotImplementedError
