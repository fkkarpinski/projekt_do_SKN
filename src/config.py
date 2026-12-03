"""
config.py — jedno miejsce na stałe projektu.

Wszystko, co jest decyzją metodologiczną, siedzi tutaj, a nie rozsypane po
notebookach. Wartości oznaczone TODO są do świadomego ustawienia — uzasadnienie
wpisz w docs/DECYZJE.md, żeby dało się je potem obronić na prezentacji.
"""

from pathlib import Path

# ── Ścieżki ───────────────────────────────────────────────────────────────────
ROOT      = Path(__file__).resolve().parent.parent
DATA_RAW  = ROOT / "data" / "raw"
DATA_PROC = ROOT / "data" / "processed"
DATA_EXT  = ROOT / "data" / "external"
MODELS    = ROOT / "models"
FIGURES   = ROOT / "reports" / "figures"

# ── Cele ChEMBL ───────────────────────────────────────────────────────────────
# D2: potwierdzony w poprzednim projekcie.
# 5-HT7: CHEMBL3356 to prawdopodobnie ludzki HTR7 (UniProt P34969), ALE
#        TODO [KROK 1]: potwierdź w ChEMBL, że to single protein / Homo sapiens
#        i sprawdź, ile jest rekordów Ki. Zapisz liczbę w docs/DZIENNIK.md.
TARGETS = {
    "D2":    "CHEMBL217",
    "5HT7":  "CHEMBL3356",   # <-- DO WERYFIKACJI
}

# ── Filtr typu oznaczenia ─────────────────────────────────────────────────────
# Poprzedni projekt: Ki only, bo przy odejmowaniu dwóch pKi mieszanie formatów
# oznaczeń wprowadza systematyczne przesunięcie (Kalliokoski 2013).
# TODO [DECYZJA D2]: jeżeli 5-HT7 ma za mało Ki, rozważ dopuszczenie IC50
#                    z jawną kolumną 'assay_type' i kontrolą tego efektu.
KI_ONLY         = ["Ki"]
ALL_ASSAY_TYPES = ["Ki", "IC50"]
ASSAY_FILTER    = KI_ONLY

# ── Endpoint ──────────────────────────────────────────────────────────────────
# TODO [DECYZJA D1/D3]: co właściwie przewidujemy?
#   "pki_per_target"  — dwa osobne modele regresji pKi (D2, 5-HT7)
#   "delta"           — jeden model na ΔpKi (5HT7 − D2); wymaga dużego overlapu
#   "classification"  — aktywny/nieaktywny wg progu poniżej
ENDPOINT = "pki_per_target"

# Próg aktywności, używany tylko gdy ENDPOINT == "classification"
# lub do raportowania ("ile z 30 związków przewidziano jako aktywne").
# TODO [DECYZJA D3]: 100 nM (pKi 7.0) to konwencja, nie prawo.
ACTIVITY_THRESHOLD_PKI = 7.0          # Ki ≈ 100 nM

# Minimalny rozmiar zbioru overlap, poniżej którego ENDPOINT="delta" odpada.
MIN_OVERLAP_FOR_DELTA = 500

# ── Reprezentacja molekularna ─────────────────────────────────────────────────
# Odziedziczone z poprzedniego projektu (src/utils.py: N_FP, RADIUS, N_PHYS).
# TODO [DECYZJA D4]: czy zostajemy przy ECFP4/2048 + 9 deskryptorów, czy
#                    testujemy wariant (np. ECFP6, FCFP, counts zamiast bitów,
#                    pełny zestaw deskryptorów RDKit)? Jeśli testujemy —
#                    to jest osobny eksperyment, nie zmiana w locie.
VARIANCE_THRESHOLD = 0.01

# ── Split i reprodukowalność ──────────────────────────────────────────────────
SEED        = 42
TRAIN_FRAC  = 0.70
VAL_FRAC    = 0.15
# TODO [DECYZJA D6]: split scaffoldowy (jak poprzednio) czy scaffoldowy +
#                    sprawdzenie, czy 30 nowych związków nie dzieli scaffoldu
#                    ze zbiorem treningowym? To drugie jest ostrzejsze i
#                    bardziej uczciwe wobec zadania prospektywnego.
SPLIT_STRATEGY = "scaffold_3way"

# ── Domena stosowalności ──────────────────────────────────────────────────────
# TODO [DECYZJA D5]: próg podobieństwa, poniżej którego predykcja jest
#                    raportowana jako "poza domeną". 0.4 Tanimoto do
#                    najbliższego sąsiada treningowego to typowa wartość
#                    startowa — uzasadnij swoją na rozkładzie z własnych danych.
AD_TANIMOTO_THRESHOLD = 0.40
AD_K_NEIGHBOURS       = 5
