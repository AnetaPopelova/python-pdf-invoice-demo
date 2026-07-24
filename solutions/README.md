# Řešení k úkolům pro studenty

Tato složka obsahuje ukázková řešení k úkolům z hlavního
[README.md](../README.md#úkoly-pro-studenty-rozšíření). Slouží jako
kontrola/inspirace — doporučujeme se o řešení pokusit nejdřív sami,
než se sem podíváte.

| Úkol | Soubor | Poznámka |
|---|---|---|
| 1. Přidejte DIČ/IČO | `01_ico_dic.py` | Regulární výraz pro IČO + kam ho zapojit v hlavních skriptech |
| 2. Ošetřete chybějící údaje | `02_chybejici_udaje.py` | Výchozí hodnota `"NEZNÁMO"` místo prázdného řetězce |
| 3. Validace částky | `03_validace_castky.py` | Bezpečný převod textu na `float` |
| 4. Analýza dat (pandas) | `04_analyza_pandas.py` | Součet a řazení faktur podle data vystavení |
| 5. Vlastní PDF faktury | — | Otevřený úkol — řešení závisí na konkrétní faktuře, kterou si zvolíte |
| 6. OCR | — | Otevřený úkol — inspirujte se dokumentací knihovny `pytesseract` |

## Spuštění

Z kořene repozitáře, s nainstalovanými `requirements-dev.txt`:

```bash
pip install -r requirements-dev.txt

python solutions/01_ico_dic.py
python solutions/02_chybejici_udaje.py
python solutions/03_validace_castky.py
python solutions/04_analyza_pandas.py   # vyžaduje předchozí spuštění hlavních skriptů
```
