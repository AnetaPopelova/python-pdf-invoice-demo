"""
Řešení úkolu 4: Analýza dat pomocí pandas

Předpokládá, že už jste spustili (viz README):
    python generate_sample_invoices.py
    python extract_invoice_data.py
a existuje tedy soubor output/faktury.csv.

Vyžaduje pandas - nainstalujte pomocí:
    pip install -r requirements-dev.txt
"""

from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "output" / "faktury.csv"


def main() -> None:
    if not CSV_PATH.exists():
        raise SystemExit(
            f"Soubor {CSV_PATH} neexistuje. Nejdřív spusťte "
            "generate_sample_invoices.py a extract_invoice_data.py."
        )

    df = pd.read_csv(CSV_PATH, sep=";")

    print("Celková fakturovaná částka:", df["castka_kc"].sum(), "Kč")

    # Datum je v CSV jako text ve formátu DD.MM.RRRR - řadit podle něj přímo
    # jako podle řetězce by dávalo špatné pořadí (např. "08.07" < "10.06"
    # lexikograficky, i když chronologicky je červen dřív). Proto si uděláme
    # pomocný sloupec se skutečným datem.
    df["datum_vystaveni_dt"] = pd.to_datetime(df["datum_vystaveni"], format="%d.%m.%Y")

    print("\nFaktury seřazené podle data vystavení:")
    serazene = df.sort_values("datum_vystaveni_dt")
    print(serazene[["cislo_faktury", "datum_vystaveni", "castka_kc"]])


if __name__ == "__main__":
    main()
