# Dziennik laboratoryjny

Liczby, wyniki i decyzje z datami. Zapisuj tu **zanim** przejdziesz do
kolejnego kroku — po dwóch tygodniach nie będziesz pamiętać, ile dokładnie
było rekordów Ki dla 5-HT7, a to liczba, o którą zapytają na prezentacji.

Format wpisu: data, co zrobione, **liczby**, wniosek.

---

## Szablon — Krok 1 (dane)

**Data:**
**Wydanie ChEMBL:**  (sprawdź: https://www.ebi.ac.uk/chembl/ — stopka strony)
**ID celów użyte:** D2 = CHEMBL217, 5-HT7 = ______ (potwierdzone? tak/nie)
**Filtr oznaczeń:** 

| | D2 | 5-HT7 |
|---|---|---|
| rekordów surowych | | |
| unikalnych struktur po kuracji | | |
| zakres pChEMBL (min–max) | | |
| mediana pChEMBL | | |
| mediana liczby pomiarów per związek | | |

**Zbiór overlap (oba receptory):** ______ związków
**Rozrzut między replikami (typowy, w jednostkach pKi):** ______
**Wniosek / konsekwencje dla D1:**

---

## Wpisy

<!-- dopisuj poniżej, najnowsze na górze -->

### 2026-12-03 — D0 ustawione wstępnie
- **D0 = profil dualny** (wysokie powinowactwo do D2 i 5-HT7).
  `config.RANK_CRITERION = "dual"`, `config.DUAL_AGGREGATION = "min"`.
- Wybór roboczy, bez poparcia w literaturze. Do domknięcia: (1) agregacja
  dwóch pKi w jedną liczbę rankingu, (2) czy wysokie powinowactwo do D2 jest
  w PTSD celem, czy obciążeniem — jeśli obciążeniem, decyzja zmienia się na
  `selective_5ht7`.
- `CLAUDE.md` wyjęty z repo (zostaje lokalnie, w `.gitignore`).

### RRRR-MM-DD — Inicjalizacja repo
- Struktura repo przygotowana, `src/utils.py` przeniesiony 1:1 z
  ivnbl/QSAR_interpretability (commit 6fd2cf9).
- Ocena przenośności starego kodu: `docs/OCENA_STAREGO_REPO.md`.
- Decyzje metodologiczne do podjęcia: `docs/DECYZJE.md` (D0 najpierw).
- Nic jeszcze nie policzone.
