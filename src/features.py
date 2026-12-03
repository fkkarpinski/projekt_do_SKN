"""
features.py — macierz cech.

Warstwa cienka: fit_feature_pipeline() i build_feature_matrix() z utils.py robią
już VarianceThreshold + StandardScaler na ECFP4 + 9 deskryptorach. Tu tylko
spinamy to z configiem i pilnujemy, żeby selektor i skaler były fitowane
WYŁĄCZNIE na zbiorze treningowym.
"""

from __future__ import annotations

import numpy as np

from . import config
from .utils import build_feature_matrix, fit_feature_pipeline


def make_features(fps_train, smiles_train, fps_other=None, smiles_other=None):
    """Fituj pipeline cech na treningu, przetransformuj pozostałe zbiory.

    Returns
    -------
    (X_train, selector, scaler, [X_other...])

    Notes
    -----
    Najłatwiejszy sposób zepsucia tego projektu to fitowanie VarianceThreshold
    na całym zbiorze. Variance liczona na train+val+test przecieka informację
    o tym, które bity są obecne w teście. W poprzednim projekcie selektory były
    trzymane w słowniku per-zbiór (klucze 'overlap', 'D2', '5HT2A') —
    sprawdź w reference/qsar_interpretability/02_models.ipynb, jak to było
    zrobione, i powtórz ten układ dla D2 / 5-HT7.

    TODO: implementacja + assert, że selector widział tylko indeksy treningowe.
    """
    raise NotImplementedError


def describe_feature_space(selector, scaler) -> dict:
    """Ile bitów przeszło filtr wariancji, ile deskryptorów, jaki wymiar wejścia.

    TODO: zwróć dict i wypisz — ta liczba trafia do metodyki w raporcie.
    """
    raise NotImplementedError
