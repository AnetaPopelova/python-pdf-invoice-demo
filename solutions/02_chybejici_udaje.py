"""
Řešení úkolu 2: Ošetření chybějících údajů

Postup: v extract_invoice_data.py přidejte funkci najdi_hodnotu()
volitelný parametr vychozi_hodnota, který se použije místo prázdného
řetězce, když regulární výraz nic nenajde.
"""

import re


def najdi_hodnotu(vzor: str, text: str, vychozi_hodnota: str = "NEZNÁMO") -> str:
    vysledek = re.search(vzor, text)
    if vysledek:
        return vysledek.group(1).strip()
    return vychozi_hodnota


if __name__ == "__main__":
    text_bez_splatnosti = """
    FAKTURA c.: 2026-002
    Datum vystaveni: 01.07.2026
    """

    datum_splatnosti = najdi_hodnotu(
        r"Datum splatnosti:\s*(\d{2}\.\d{2}\.\d{4})", text_bez_splatnosti
    )
    print(f"Datum splatnosti: {datum_splatnosti}")  # -> NEZNÁMO
