"""
applicability.py — domena stosowalności i niepewność predykcji.

NOWY MODUŁ. W poprzednim projekcie go nie było i to był jego największy problem
praktyczny: na kontrolach nieaktywnych (kofeina, atropina, nalokson) model
przypisywał atrybucje tak duże jak dla prawdziwie selektywnych leków, bo ChEMBL
zawiera prawie wyłącznie związki aktywne i model nigdy nie widział
"nieaktywności". Przy ocenie 30 nowych związków to przestaje być ciekawostką w
limitacjach — bez tego modułu ranking 30 związków nie ma interpretacji.

Zasada: każda predykcja wychodzi z tego projektu z trzema liczbami, nie jedną.
    pKi_pred   |   przedział / miara niepewności   |   flaga domeny
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import config


def tanimoto_to_training(query_fps: np.ndarray,
                         train_fps: np.ndarray,
                         k: int = config.AD_K_NEIGHBOURS) -> pd.DataFrame:
    """Podobieństwo Tanimoto każdego związku zapytania do zbioru treningowego.

    Returns
    -------
    DataFrame: max_tanimoto, mean_top_k_tanimoto, nearest_train_index.

    Notes
    -----
    Najprostsza i najtrudniejsza do podważenia miara domeny. Policz ją najpierw.

    TODO: implementacja. Dla wydajności użyj
          rdkit.DataStructs.BulkTanimotoSimilarity na obiektach ExplicitBitVect,
          nie pętli po numpy.
    """
    raise NotImplementedError


def ad_threshold_from_training(train_fps: np.ndarray,
                               percentile: float = 5.0) -> float:
    """Wyznacz próg domeny z samych danych treningowych, nie z literatury.

    Notes
    -----
    Sposób uczciwszy niż wpisanie 0.4 z palca: policz rozkład podobieństwa
    każdego związku treningowego do jego najbliższego sąsiada (leave-one-out).
    Próg to np. 5. percentyl tego rozkładu — czyli "tak nietypowy, jak 5%
    najbardziej odosobnionych związków, na których model i tak się uczył".

    Zapisz wyznaczoną wartość w docs/DZIENNIK.md i porównaj z
    config.AD_TANIMOTO_THRESHOLD. Jeżeli się bardzo różnią, próg z configu
    był zły i trzeba go zmienić, a nie obronić.

    TODO: implementacja.
    """
    raise NotImplementedError


def descriptor_range_check(query_df: pd.DataFrame,
                           train_df: pd.DataFrame) -> pd.DataFrame:
    """Czy deskryptory fizykochemiczne mieszczą się w zakresie treningu?

    Notes
    -----
    Druga, niezależna od fingerprintów miara. Związek może mieć wysokie
    Tanimoto i jednocześnie MW albo logP poza zakresem treningowym.
    Raportuj per-deskryptor, które są poza [min, max] (albo poza 1-99 percentyl)
    zbioru treningowego.

    TODO: implementacja na 9 deskryptorach z utils.get_physchem.
    """
    raise NotImplementedError


def prediction_interval(model, X_calib, y_calib, X_query, alpha: float = 0.1):
    """Przedział predykcyjny o pokryciu (1 - alpha).

    Notes
    -----
    TODO [DECYZJA D5]: wybierz jedno podejście i uzasadnij:

      (a) Split conformal prediction — osobny zbiór kalibracyjny, przedział
          z kwantyla reszt absolutnych. Gwarancja pokrycia bez założeń o
          rozkładzie. Koszt: oddajesz kawałek danych na kalibrację.
          Biblioteki: mapie, crepes.
      (b) Rozrzut predykcji drzew w lasie losowym (std po estymatorach).
          Darmowe, ale to NIE jest skalibrowany przedział — to miara
          niezgody modelu i tak trzeba to nazwać.
      (c) Ensemble o różnych seedach, SD predykcji. Jak (b), droższe.

    Dla pracy, która ma wskazać 2-3 związki wiodące, (a) jest najmocniejsze:
    pozwala napisać "pKi = 8.1 [6.9, 9.3] przy 90% pokryciu" zamiast
    "pKi = 8.1". Przy małym zbiorze 5-HT7 oddanie ~100 związków na kalibrację
    może jednak boleć — policz, ile ich zostaje, zanim wybierzesz.

    TODO: implementacja wybranego wariantu.
    """
    raise NotImplementedError


def applicability_report(query_df: pd.DataFrame,
                         train_df: pd.DataFrame,
                         predictions: np.ndarray,
                         intervals=None) -> pd.DataFrame:
    """Jedna tabela: predykcja + niepewność + flagi domeny, dla 30 związków.

    Returns
    -------
    DataFrame, kolumny (propozycja):
        compound_id, smiles, pKi_D2_pred, pKi_5HT7_pred,
        pKi_*_lower, pKi_*_upper,
        max_tanimoto_train, in_domain (bool),
        descriptors_out_of_range (lista nazw), scaffold_in_train (bool),
        confidence ('wysoka' / 'średnia' / 'niska'), note

    Notes
    -----
    To jest tabela, którą pokażesz na prezentacji. Związek z wysoką predykcją
    i flagą "poza domeną" nie jest kandydatem — jest ostrzeżeniem.
    Nie sortuj tej tabeli samą predykcją.

    TODO [DECYZJA D10]: jak definiujesz 'confidence'? Jawna reguła na
                        progach (Tanimoto, szerokość przedziału, zakres
                        deskryptorów) jest do obrony; "ocena ekspercka" nie.

    TODO: implementacja + zapis do reports/.
    """
    raise NotImplementedError
