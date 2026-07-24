"""
extract_invoice_data.py
========================

STUDIJNÍ MATERIÁL – ukázka EXTRAKCE dat z PDF souborů v Pythonu.

Tento skript je součástí výukového repozitáře, jehož cílem je studentům
se základy Pythonu ukázat na jednoduchém příkladu (fiktivní faktury) dvě
základní dovednosti práce s PDF:

    1) VYTVÁŘENÍ PDF dokumentů (soubor generate_sample_invoices.py)
    2) EXTRAKCI dat z PDF dokumentů (tento soubor)

Principy, které si tady ukážeme:

1. Otevření PDF a získání "surového" textu (knihovna pdfplumber).
2. Vyhledání konkrétních údajů v textu pomocí regulárních výrazů (modul re).
3. Uložení nalezených údajů do přehledné datové struktury (slovník).
4. Zpracování více souborů hromadně (smyčka přes celou složku).
5. Export výsledků do CSV, aby se s daty dalo dál pracovat (Excel, pandas...).

Spuštění:
    python extract_invoice_data.py

Vstup:
    Všechny PDF soubory ve složce invoices/
    (pokud tam žádné nejsou, spusťte nejdřív generate_sample_invoices.py)

Výstup:
    output/faktury.csv - tabulka se všemi extrahovanými údaji
"""

import csv
import os
import re

import pdfplumber

INVOICES_DIR = "invoices"
OUTPUT_DIR = "output"
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "faktury.csv")


def extrahuj_text_z_pdf(cesta_k_souboru: str) -> str:
    """
    Otevře PDF soubor a vrátí veškerý text, který se z něj podaří přečíst.

    U PDF se skenovanými (obrázkovými) fakturami by tímto krokem
    nezískáme žádný text - pak by bylo potřeba použít OCR (např. knihovnu
    pytesseract). Naše vzorové faktury ale obsahují "opravdový" text,
    takže si vystačíme s pdfplumber.
    """
    cely_text = ""
    with pdfplumber.open(cesta_k_souboru) as pdf:
        for stranka in pdf.pages:
            text_stranky = stranka.extract_text()
            if text_stranky:
                cely_text += text_stranky + "\n"
    return cely_text


def najdi_hodnotu(vzor: str, text: str) -> str:
    """
    Pomocná funkce: v textu najde první výskyt regulárního výrazu 'vzor'
    a vrátí obsah první skupiny v závorkách ( ).

    Pokud nic nenajde, vrátí prázdný řetězec - to se studentům hodí
    vidět jako ukázka, jak se dá "bezpečně" ošetřit chybějící údaj.
    """
    vysledek = re.search(vzor, text)
    if vysledek:
        return vysledek.group(1).strip()
    return ""


def zpracuj_fakturu(text: str, nazev_souboru: str) -> dict:
    """
    Z textu jedné faktury vytáhne konkrétní údaje pomocí regulárních
    výrazů a vrátí je jako slovník (jeden "řádek" budoucí tabulky).
    """

    # re.escape ani nepotřebujeme, jen hledáme text za dvojtečkou do konce řádku
    cislo_faktury = najdi_hodnotu(r"FAKTURA c\.:\s*(\S+)", text)
    dodavatel = najdi_hodnotu(r"Dodavatel:\s*(.+)", text)
    odberatel = najdi_hodnotu(r"Odberatel:\s*(.+)", text)
    datum_vystaveni = najdi_hodnotu(r"Datum vystaveni:\s*(\d{2}\.\d{2}\.\d{4})", text)
    datum_splatnosti = najdi_hodnotu(r"Datum splatnosti:\s*(\d{2}\.\d{2}\.\d{4})", text)

    # Částka může obsahovat desetinnou tečku/čárku a text "Kc" za sebou
    castka = najdi_hodnotu(r"Celkem k uhrade:\s*([\d\s.,]+)\s*Kc", text)
    # Odstraníme mezery, aby šla částka převést na číslo (float)
    castka_cislo = castka.replace(" ", "").replace(",", ".")

    return {
        "soubor": nazev_souboru,
        "cislo_faktury": cislo_faktury,
        "dodavatel": dodavatel,
        "odberatel": odberatel,
        "datum_vystaveni": datum_vystaveni,
        "datum_splatnosti": datum_splatnosti,
        "castka_kc": castka_cislo,
    }


def zpracuj_vsechny_faktury(slozka: str) -> list[dict]:
    """Projde všechny .pdf soubory ve složce a vrátí seznam extrahovaných dat."""
    vysledky = []

    if not os.path.isdir(slozka):
        print(f"Složka '{slozka}' neexistuje. Nejdřív spusťte generate_sample_invoices.py")
        return vysledky

    for nazev_souboru in sorted(os.listdir(slozka)):
        if not nazev_souboru.lower().endswith(".pdf"):
            continue

        cesta = os.path.join(slozka, nazev_souboru)
        print(f"Zpracovávám: {cesta}")

        text = extrahuj_text_z_pdf(cesta)
        data_faktury = zpracuj_fakturu(text, nazev_souboru)
        vysledky.append(data_faktury)

    return vysledky


def uloz_do_csv(data: list[dict], cesta: str) -> None:
    """Uloží seznam slovníků do CSV souboru, aby se dal otevřít v Excelu."""
    if not data:
        print("Žádná data k uložení.")
        return

    os.makedirs(os.path.dirname(cesta), exist_ok=True)

    hlavicky = list(data[0].keys())
    with open(cesta, mode="w", newline="", encoding="utf-8-sig") as soubor:
        writer = csv.DictWriter(soubor, fieldnames=hlavicky, delimiter=";")
        writer.writeheader()
        writer.writerows(data)

    print(f"\nVýsledky uloženy do: {cesta}")


def main() -> None:
    data_z_faktur = zpracuj_vsechny_faktury(INVOICES_DIR)

    print("\n--- Extrahovaná data ---")
    for radek in data_z_faktur:
        print(radek)

    uloz_do_csv(data_z_faktur, OUTPUT_CSV)


if __name__ == "__main__":
    main()
