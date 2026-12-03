"""
explain.py — wyjaśnialność.

Z poprzedniego projektu przenosi się tu niemal cała infrastruktura:
  - TreeSHAP (interventional) dla RF/XGB/LGBM
  - GradientSHAP (captum) dla MLP
  - utils.patch_xgb()        — obejście formatu base_score w XGBoost 2.0+
  - utils.expand_shap_to_fp() — powrót z przestrzeni po VarianceThreshold
                                do pełnych 2048 bitów
  - utils.get_bit_fragment_img() / draw_fragment_grid() — bit -> obrazek fragmentu

Co NIE przenosi się wprost:
  - Miary EH1 (stabilność między seedami), EH2 (rozplecenie receptorów),
    EH4 (entropia atrybucji). To były hipotezy poprzedniego projektu.
    Tutaj mogą wrócić jako kontrola jakości, nie jako cel — patrz DECYZJE (D9).
  - Benchmark farmakoforowy. SMARTS z poprzedniego projektu opisują farmakofory
    D2 / 5-HT2A. Dla 5-HT7 trzeba je zdefiniować od zera z literatury.
    To jest realna praca literaturowa, nie zmiana stałej w kodzie.
"""

from __future__ import annotations

import numpy as np

from . import config
from .utils import (draw_fragment_grid, expand_shap_to_fp,
                    get_bit_fragment_img, patch_xgb)


def tree_shap(model, X_background, X_explain, selector=None) -> np.ndarray:
    """Interventional TreeSHAP, rozwinięty do pełnej przestrzeni N_FP bitów.

    Parameters
    ----------
    selector : fitted VarianceThreshold or None
        Jeśli podany, wynik przechodzi przez expand_shap_to_fp(), żeby
        atrybucje z różnych modeli dały się porównywać bit-w-bit.

    TODO: 1:1 z 03_explanations.ipynb, cela 7. Pamiętaj o patch_xgb() przed
          wywołaniem shap.TreeExplainer na modelu XGBoost.
    """
    raise NotImplementedError


def gradient_shap(model, X_background, X_explain, device=None) -> np.ndarray:
    """GradientSHAP (captum) dla modeli MLP.

    TODO: 1:1 z 03_explanations.ipynb, cela 8.
    """
    raise NotImplementedError


def consistency_check(attr_dict: dict[str, np.ndarray]) -> "pd.DataFrame":
    """Zgodność rankingów bitów między metodami wyjaśniania (Spearman / Kendall).

    Notes
    -----
    W poprzednim projekcie GradientSHAP, Integrated Gradients, DeepLIFT i
    TreeSHAP zgadzały się przy rho >= 0.95. To była kontrola wstępna: jeśli
    dwie metody dają inny ranking, to nie wiadomo, którą interpretować.
    Zrób tę kontrolę ZANIM zaczniesz opowiadać o fragmentach — jest tania i
    ratuje przed interpretowaniem artefaktu metody.

    TODO: implementacja (scipy.stats.spearmanr / kendalltau).
    """
    raise NotImplementedError


def stability_check(train_fn, X, y, seeds=(0, 1, 2, 3, 4)) -> "pd.DataFrame":
    """Zgodność rankingów atrybucji między przebiegami o różnych seedach.

    Notes
    -----
    EH1 z poprzedniego projektu, tutaj w roli kontroli jakości. Jeśli Kendall
    tau między seedami jest niski (poprzednio: 0.62 dla podejścia post-hoc),
    to pojedyncza mapa fragmentów dla związku wiodącego jest w dużej mierze
    szumem i nie wolno jej przedstawiać jako wniosku.

    Minimum: 5 seedów. Raportuj średnią i SD tau.

    TODO: implementacja.
    """
    raise NotImplementedError


def explain_compound(smiles: str, model, selector, scaler,
                     background_smiles: list[str], top_k: int = 10):
    """Pełne wyjaśnienie jednego związku — do analizy 2-3 wiodących.

    Returns
    -------
    dict z: predykcją, listą top-k bitów z wartościami SHAP, obrazkami
    fragmentów dla tych bitów, i (opcjonalnie) kolorowaniem atomów.

    Notes
    -----
    To jest produkt końcowy projektu dla związków wiodących. Uwaga na pułapkę
    z poprzedniego projektu: duże atrybucje NIE oznaczają, że model jest pewny.
    Dla kofeiny (związek spoza domeny) największa pojedyncza atrybucja w całym
    benchmarku wynosiła 0.51. Zawsze pokazuj mapę fragmentów RAZEM z oceną
    domeny stosowalności z applicability.py.

    TODO: implementacja.
    """
    raise NotImplementedError


def atom_attribution(smiles: str, shap_vec: np.ndarray) -> dict[int, float]:
    """Zsumuj wkłady bitów Morgana na poszczególne atomy.

    Notes
    -----    
    Nowe względem poprzedniego projektu, które zostawało na poziomie bitów i
    obrazków fragmentów. Dla prezentacji czytelniejsza jest jedna cząsteczka z
    pokolorowanymi atomami niż siatka 12 fragmentów.

    Ostrzeżenie metodologiczne: bity Morgana nakładają się na siebie (ten sam
    atom należy do wielu środowisk o różnym promieniu), więc rzutowanie
    bit -> atom NIE jest addytywne i suma po atomach nie równa się sumie po
    bitach. Jeśli to zrobisz, musisz w raporcie napisać, jak dzielisz wkład
    bitu między atomy jego środowiska (równo? po 1/n? tylko atom centralny?).

    TODO: wybierz schemat i zaimplementuj; użyj bitInfo z
          rdMolDescriptors.GetMorganFingerprintAsBitVect.
    """
    raise NotImplementedError
