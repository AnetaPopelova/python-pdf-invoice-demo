"""
Řešení úkolu 1: Přidání IČO na fakturu

Postup:
  1) V generate_sample_invoices.py přidejte za řádek s odběratelem:
         c.drawString(20, vyska - 162, f"ICO: {ico}")
     (a vygenerujte náhodné osmimístné IČO, např. random.randint(10000000, 99999999))

  2) V extract_invoice_data.py přidejte do zpracuj_fakturu() nový řádek:
         ico = najdi_hodnotu(r"ICO:\\s*(\\d+)", text)
     a přidejte "ico": ico do vraceného slovníku.

Tento soubor ukazuje jen samotnou logiku regulárního výrazu na
ukázkovém textu, aby šla snadno ověřit bez nutnosti generovat PDF.
"""

import re

UKAZKOVY_TEXT = """
FAKTURA c.: 2026-001
Dodavatel: ACME s.r.o.
ICO: 12345678
Odberatel: Jan Novak
"""


def najdi_ico(text: str) -> str:
    vysledek = re.search(r"ICO:\s*(\d+)", text)
    return vysledek.group(1) if vysledek else ""


if __name__ == "__main__":
    print(f"Nalezené IČO: {najdi_ico(UKAZKOVY_TEXT)}")
