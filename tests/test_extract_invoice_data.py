"""
test_extract_invoice_data.py
=============================

STUDIJNÍ MATERIÁL – ukázka, jak se v Pythonu píší jednotkové testy
(knihovna pytest). Testujeme čistě logiku parsování textu (regulární
výrazy) - bez nutnosti pracovat se skutečnými PDF soubory.

Spuštění (z kořene repozitáře):
    pytest
"""

from extract_invoice_data import najdi_hodnotu, zpracuj_fakturu

UKAZKOVY_TEXT = """
FAKTURA c.: 2026-001
Dodavatel: ACME s.r.o.
Odberatel: Jan Novak
Datum vystaveni: 15.05.2026
Datum splatnosti: 29.05.2026
Celkem k uhrade: 12345.00 Kc
"""


def test_najdi_hodnotu_najde_existujici_udaj():
    assert najdi_hodnotu(r"Dodavatel:\s*(.+)", UKAZKOVY_TEXT) == "ACME s.r.o."


def test_najdi_hodnotu_vrati_prazdny_retezec_kdyz_nic_nenajde():
    assert najdi_hodnotu(r"Neexistujici udaj:\s*(.+)", UKAZKOVY_TEXT) == ""


def test_zpracuj_fakturu_vytahne_vsechny_udaje():
    data = zpracuj_fakturu(UKAZKOVY_TEXT, "faktura_001.pdf")

    assert data["cislo_faktury"] == "2026-001"
    assert data["dodavatel"] == "ACME s.r.o."
    assert data["odberatel"] == "Jan Novak"
    assert data["datum_vystaveni"] == "15.05.2026"
    assert data["datum_splatnosti"] == "29.05.2026"
    assert data["castka_kc"] == "12345.00"


def test_zpracuj_fakturu_chybejici_udaj_je_prazdny_retezec():
    text_bez_splatnosti = UKAZKOVY_TEXT.replace("Datum splatnosti: 29.05.2026\n", "")
    data = zpracuj_fakturu(text_bez_splatnosti, "faktura_bez_splatnosti.pdf")

    assert data["datum_splatnosti"] == ""
