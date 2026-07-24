"""
generate_sample_invoices.py
============================

STUDIJNÍ MATERIÁL – ukázka VYTVÁŘENÍ PDF souborů v Pythonu.

Tento skript je součástí výukového repozitáře, jehož cílem je studentům
se základy Pythonu ukázat na jednoduchém příkladu (fiktivní faktury) dvě
základní dovednosti práce s PDF:

    1) VYTVÁŘENÍ PDF dokumentů (tento soubor, knihovna reportlab)
    2) EXTRAKCI dat z PDF dokumentů (soubor extract_invoice_data.py)

V reálném životě byste PDF faktury dostali od dodavatelů, ze skeneru
nebo z e-mailu - tady si je pro účely výuky vygenerujeme sami, abychom
měli na čem si extrakci v druhém kroku vyzkoušet.

Spuštění:
    python generate_sample_invoices.py

Výstup:
    Ve složce invoices/ vznikne 5 souborů faktura_001.pdf ... faktura_005.pdf
"""

import os
import random
from datetime import date, timedelta

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# Složka, kam budeme faktury ukládat
OUTPUT_DIR = "invoices"

# Pár fiktivních firem a produktů, ze kterých budeme náhodně skládat faktury
DODAVATELE = ["ACME s.r.o.", "Vzorová Firma a.s.", "Python Trading s.r.o."]
ODBERATELE = ["Jan Novák", "Eva Svobodová", "Petr Dvořák", "Lucie Malá"]
POLOZKY = [
    ("Notebook Dell Latitude", 24990.00),
    ("Monitor 27\" 4K", 8990.00),
    ("Bezdrátová myš", 599.00),
    ("Klávesnice mechanická", 1490.00),
    ("USB-C dokovací stanice", 2290.00),
    ("Webkamera Full HD", 899.00),
]


def vygeneruj_fakturu(cislo_faktury: str, cesta: str) -> None:
    """
    Ukázka principu VYTVÁŘENÍ PDF: pomocí reportlab.pdfgen.canvas
    vykreslíme text na jednotlivé souřadnice stránky (drawString) a
    výsledek uložíme jako PDF soubor.
    """

    dodavatel = random.choice(DODAVATELE)
    odberatel = random.choice(ODBERATELE)
    datum_vystaveni = date.today() - timedelta(days=random.randint(1, 60))
    datum_splatnosti = datum_vystaveni + timedelta(days=14)

    # Náhodně vybereme 2-4 položky na faktuře
    vybrane_polozky = random.sample(POLOZKY, k=random.randint(2, 4))
    celkova_castka = 0.0

    c = canvas.Canvas(cesta, pagesize=A4)
    sirka, vyska = A4

    # --- Hlavička faktury ---
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * 10, vyska - 60, f"FAKTURA c.: {cislo_faktury}")

    c.setFont("Helvetica", 11)
    c.drawString(20, vyska - 90, f"Dodavatel: {dodavatel}")
    c.drawString(20, vyska - 108, f"Odberatel: {odberatel}")
    c.drawString(20, vyska - 126, f"Datum vystaveni: {datum_vystaveni.strftime('%d.%m.%Y')}")
    c.drawString(20, vyska - 144, f"Datum splatnosti: {datum_splatnosti.strftime('%d.%m.%Y')}")

    # --- Tabulka položek ---
    y = vyska - 180
    c.setFont("Helvetica-Bold", 10)
    c.drawString(20, y, "Polozka")
    c.drawString(300, y, "Mnozstvi")
    c.drawString(380, y, "Cena/ks")
    c.drawString(470, y, "Celkem")

    c.setFont("Helvetica", 10)
    y -= 20
    for nazev, cena_ks in vybrane_polozky:
        mnozstvi = random.randint(1, 3)
        cena_celkem = mnozstvi * cena_ks
        celkova_castka += cena_celkem

        c.drawString(20, y, nazev)
        c.drawString(300, y, str(mnozstvi))
        c.drawString(380, y, f"{cena_ks:.2f} Kc")
        c.drawString(470, y, f"{cena_celkem:.2f} Kc")
        y -= 18

    # --- Součet ---
    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(350, y, f"Celkem k uhrade: {celkova_castka:.2f} Kc")

    c.showPage()
    c.save()


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    pocet_faktur = 5
    for i in range(1, pocet_faktur + 1):
        cislo_faktury = f"2026-{i:03d}"
        nazev_souboru = f"faktura_{i:03d}.pdf"
        cesta = os.path.join(OUTPUT_DIR, nazev_souboru)
        vygeneruj_fakturu(cislo_faktury, cesta)
        print(f"Vytvořena faktura: {cesta}")

    print(f"\nHotovo! Vygenerováno {pocet_faktur} vzorových faktur do složky '{OUTPUT_DIR}/'.")


if __name__ == "__main__":
    main()
