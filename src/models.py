"""
models.py — definicje i trening modeli.

Rodziny modeli do porównania: lasy i boosting (RF, XGBoost, LightGBM) oraz
MLP. Architektury i pętlę treningową piszesz sam — szkielety poniżej ustalają
tylko interfejs.

Dwie rzeczy do przemyślenia przed kodowaniem:
  - Są trzy sposoby modelowania pary receptorów: wprost na ΔpKi, dwa
    niezależne modele jednoreceptorowe, albo jeden model multi-task ze
    wspólnym enkoderem i dwiema głowami. Nie rób wszystkich trzech — to
    potraja pracę. Wybierz jeden, patrz docs/DECYZJE.md (D1).
  - Jeśli zależy ci na wyjaśnieniach specyficznych dla D2 i dla 5-HT7
    osobno, multi-task jest kiepskim wyborem: wspólny enkoder uczy się cech
    przydatnych jednocześnie dla obu receptorów, więc atrybucje per-receptor
    wychodzą do siebie podobne. Dwa niezależne modele dają wyraźniej
    rozdzielone wyjaśnienia.
"""

from __future__ import annotations

import numpy as np

from . import config

# ── Reprodukowalność ──────────────────────────────────────────────────────────
def seed_everything(seed: int = config.SEED) -> None:
    """Zasiej Python / NumPy / torch (CPU, CUDA, MPS) + determinizm cuDNN.

    TODO: implementacja. Pamiętaj o PYTHONHASHSEED i o
          torch.backends.cudnn.deterministic — bez nich wynik nie jest
          powtarzalny między przebiegami.
    """
    raise NotImplementedError


# ── Architektury ──────────────────────────────────────────────────────────────
# TODO: definicje architektur MLP.
#       Uwaga na kolejność importów: jeśli zapisujesz modele PyTorch przez
#       pickle, klasy muszą być zaimportowalne PRZED pickle.load(), inaczej
#       odczyt się wywali.


# ── Trening i ewaluacja ───────────────────────────────────────────────────────
def eval_model(model, X_tr, y_tr, X_va, y_va, name: str = "") -> dict:
    """Fit na treningu, metryki na train i val. Test nietykany.

    Returns
    -------
    dict: {'train': {...}, 'val': {...}} z r2, rmse, mae, pred, true.

    TODO: implementacja.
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
    Pełny przebieg Optuny to łatwo robota na noc. Trzymaj n_trials jako
    parametr i uruchamiaj najpierw z n_trials=10, żeby sprawdzić, że
    pipeline działa.

    TODO [DECYZJA D8]: na czym wybierasz hiperparametry — na pojedynczym
                       zbiorze walidacyjnym czy na CV scaffoldowej
                       (utils.scaffold_kfold)? Przy mniejszym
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
