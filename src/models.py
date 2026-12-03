"""
models.py — definicje i trening modeli.

Architektury MLP (PyramidMLP, TwoHeadMLP, FlexMLP) i funkcje pomocnicze
(seed_everything, eval_model) są gotowe w poprzednim projekcie, w
reference/qsar_interpretability/02_models.ipynb i 03_explanations.ipynb.
To twój kod — przenieś go tutaj w całości, nie przepisuj od zera.

Co trzeba przemyśleć na nowo, a nie tylko przekleić:
  - Poprzedni projekt porównywał trzy podejścia (A: bezpośrednio ΔpKi,
    B: dwa niezależne modele, C: multi-task ze wspólnym enkoderem), bo to
    było PYTANIEM BADAWCZYM. Tu pytaniem jest ocena 30 związków. Trzymanie
    wszystkich trzech podejść potroi pracę. Patrz docs/DECYZJE.md (D1).
  - Wniosek EH2 z poprzedniego projektu: wspólny enkoder (C) daje atrybucje
    BARDZIEJ pomieszane między receptorami (cosinus 0.51 vs 0.29), nie mniej.
    Jeśli chcesz wyjaśnień specyficznych dla D2 i dla 5-HT7 osobno, to jest
    argument ZA dwoma niezależnymi modelami, nie za multi-task.
"""

from __future__ import annotations

import numpy as np

from . import config

# ── Reprodukowalność ──────────────────────────────────────────────────────────
def seed_everything(seed: int = config.SEED) -> None:
    """Zasiej Python / NumPy / torch (CPU, CUDA, MPS) + determinizm cuDNN.

    TODO: przenieś 1:1 z reference/qsar_interpretability/02_models.ipynb, cela 2.
    """
    raise NotImplementedError


# ── Architektury ──────────────────────────────────────────────────────────────
# TODO: przenieś PyramidMLP / TwoHeadMLP / FlexMLP z
#       reference/qsar_interpretability/03_explanations.ipynb, cela 4.
#       Uwaga: klasy muszą być zaimportowalne PRZED pickle.load(), inaczej
#       odczyt zapisanych modeli się wywali.


# ── Trening i ewaluacja ───────────────────────────────────────────────────────
def eval_model(model, X_tr, y_tr, X_va, y_va, name: str = "") -> dict:
    """Fit na treningu, metryki na train i val. Test nietykany.

    Returns
    -------
    dict: {'train': {...}, 'val': {...}} z r2, rmse, mae, pred, true.

    TODO: 1:1 z 02_models.ipynb, cela 6.
    """
    raise NotImplementedError


def train_baselines(X_tr, y_tr, X_va, y_va) -> dict:
    """RF / XGBoost / LightGBM / MLP z domyślnymi hiperparametrami.

    Notes
    -----
    Baseline nie jest formalnością. To liczba, którą tuning musi pobić, żeby
    tuning miał sens. Zapisz ją w docs/DZIENNIK.md przed tuningiem.

    Dodaj też baseline trywialny: predykcja = średnia pKi treningu (R² = 0 na
    treningu). I baseline "najbliższy sąsiad Tanimoto" — jeśli 1-NN po
    fingerprintach bije las losowy, to znaczy, że problem jest zdominowany
    przez serie analogów i trzeba o tym powiedzieć w raporcie.

    TODO: implementacja.
    """
    raise NotImplementedError


def tune(model_family: str, X_tr, y_tr, X_va, y_va,
         n_trials: int = 50, seed: int = config.SEED):
    """Optuna search dla jednej rodziny modeli.

    Notes
    -----
    Poprzedni projekt: pełny przebieg Optuny to robota na noc. Trzymaj
    n_trials jako parametr i uruchamiaj najpierw z n_trials=10, żeby
    sprawdzić, że pipeline działa.

    TODO [DECYZJA D8]: na czym wybierasz hiperparametry — na pojedynczym
                       zbiorze walidacyjnym (jak poprzednio) czy na CV
                       scaffoldowej (utils.scaffold_kfold)? Przy mniejszym
                       zbiorze 5-HT7 pojedynczy val będzie szumny, a wtedy
                       tuning nauczy się walidacji. CV jest droższa i
                       prawdopodobnie tu konieczna.

    TODO: implementacja.
    """
    raise NotImplementedError


def final_test_eval(models: dict, X_te, y_te) -> "pd.DataFrame":
    """Jedna ewaluacja na teście, na końcu, dla wybranych modeli.

    Notes
    -----
    Test otwierasz RAZ. Jeśli wynik cię nie zadowoli i wrócisz do tuningu,
    test przestaje być testem — i wtedy trzeba to napisać w limitacjach.

    TODO: implementacja + zapis tabeli do reports/.
    """
    raise NotImplementedError
