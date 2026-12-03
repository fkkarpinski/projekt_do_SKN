# data/external — 30 nowych związków

Wypełnij `nowe_zwiazki_TEMPLATE.csv` i zapisz jako `nowe_zwiazki.csv`
(szablon zostaje w repo, plik z danymi też możesz commitować — to 30 wierszy,
a bez niego projekt nie jest odtwarzalny).

## Kolumny

| Kolumna | Obowiązkowa | Opis |
|---|---|---|
| `compound_id` | tak | unikalny identyfikator, np. `CMP-001` |
| `name` | nie | nazwa zwyczajowa, jeśli jest |
| `smiles` | tak | SMILES; musi się parsować w RDKit |
| `is_lead` | tak | `TRUE` dla 2–3 związków wiodących, inaczej `FALSE` |
| `source` | tak | skąd związek pochodzi: synteza własna / baza wirtualna / literatura (z cytowaniem) / generatywny |
| `notes` | nie | cokolwiek istotnego |
| `exp_Ki_D2_nM` | nie | zmierzone Ki, jeśli istnieje — nawet dla jednego związku jest to jedyna szansa na walidację prospektywną |
| `exp_Ki_5HT7_nM` | nie | jak wyżej |

## Walidacja, którą zrobi `src/screen.py:load_new_compounds()`

- każdy SMILES parsuje się w RDKit
- brak duplikatów po kanonikalizacji (dwa zapisy tej samej cząsteczki w
  zestawie 30 to błąd, nie dwa związki)
- `compound_id` unikalny
- dokładnie 2–3 wiersze z `is_lead == TRUE`

Kolumna `source` nie jest ozdobą: determinuje, czy kontrola wycieku
(`src/data.py:leakage_check()`) ma szansę cokolwiek znaleźć i jak szeroko
trzeba sprawdzać domenę stosowalności.
