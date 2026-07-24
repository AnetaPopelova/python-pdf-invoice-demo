# Mini OCR — studijní materiál: vytváření a extrakce dat z PDF faktur

> ⚠️ **Toto je studijní/výukový repozitář** určený studentům se základy
> Pythonu. Slouží čistě jako demonstrační příklad principů práce s PDF
> soubory — není to produkční nástroj pro reálné zpracování faktur.

Cílem repozitáře je na jednoduchém příkladu (fiktivní faktury) ukázat
dvě navazující dovednosti práce s PDF v Pythonu:

1. **Vytváření PDF dokumentů** — jak Python soubor PDF vůbec vygeneruje.
2. **Extrakci dat z PDF dokumentů** — jak z PDF (typicky faktury)
   automaticky vytáhnout strukturovaná data bez ručního přepisování.

## Co se v projektu naučíte

1. **Vytvářet PDF soubory** pomocí knihovny `reportlab` (vykreslování
   textu na stránku).
2. **Číst text z PDF souboru** pomocí knihovny `pdfplumber`.
3. **Vyhledávat konkrétní údaje v textu** pomocí regulárních výrazů
   (modul `re`) — např. číslo faktury, datum, celkovou částku.
4. **Ukládat extrahovaná data** do přehledné datové struktury (slovník, seznam).
5. **Hromadně zpracovat více souborů** najednou (smyčka přes soubory ve složce).
6. **Exportovat výsledky do CSV**, aby se s daty dalo dál pracovat (Excel, pandas...).

## Struktura projektu

```
mini-ocr/
├── README.md
├── LICENSE
├── requirements.txt
├── requirements-dev.txt          # navíc pytest + pandas (testy, solutions/)
├── .python-version
├── conftest.py                   # umožňuje testům importovat kořenové skripty
├── generate_sample_invoices.py   # STUDIJNÍ příklad VYTVÁŘENÍ PDF (vzorové faktury)
├── extract_invoice_data.py       # STUDIJNÍ příklad EXTRAKCE dat z PDF faktur
├── tests/                        # jednotkové testy (pytest) pro extrakci dat
├── solutions/                    # referenční řešení k úkolům níže
├── invoices/                     # sem se ukládají PDF faktury (vstup)
└── output/                       # sem se ukládají výsledky (faktury.csv)
```

## Instalace

Doporučujeme použít virtuální prostředí:

```bash
python -m venv venv
source venv/bin/activate      # na Windows: venv\Scripts\activate
pip install -r requirements.txt

# volitelně, pro spuštění testů a řešení úkolů (viz solutions/):
pip install -r requirements-dev.txt
```

## Spuštění

### 1. Vygenerování vzorových faktur (ukázka VYTVÁŘENÍ PDF)

Protože nechceme, aby si studenti museli shánět reálné faktury, projekt
obsahuje skript, který jich pár sám vyrobí (pomocí `reportlab`) — a zároveň
tím demonstruje, jak se v Pythonu PDF soubor vůbec vytváří:

```bash
python generate_sample_invoices.py
```

Ve složce `invoices/` vzniknou soubory `faktura_001.pdf` až `faktura_005.pdf`.

### 2. Extrakce dat z faktur (ukázka EXTRAKCE z PDF)

```bash
python extract_invoice_data.py
```

Skript projde všechny PDF ve složce `invoices/`, vytáhne z nich číslo
faktury, dodavatele, odběratele, data a celkovou částku, vypíše je do
konzole a uloží do `output/faktury.csv`.

## Jak to funguje (princip)

### Vytváření PDF

Knihovna `reportlab` funguje jako "digitální pero" — nedává textu žádný
sémantický význam (neví, co je "datum" nebo "částka"), jen ho vykresluje
na přesné souřadnice stránky pomocí `canvas.drawString(x, y, text)`.
Výsledný PDF je proto vizuálně čitelný, ale strukturovaně "hloupý" — což
je přesně důvod, proč je extrakce dat z PDF v dalším kroku netriviální.

### Extrakce dat z PDF

Extrakce dat z PDF má typicky dva kroky:

1. **PDF → text.** PDF soubor sám o sobě nemá "políčka" jako formulář —
   je to v podstatě popis toho, kam se mají vykreslit jednotlivá písmena
   na stránce. Knihovna `pdfplumber` za nás tento text poskládá zpátky
   do čitelných řádků pomocí `page.extract_text()`.

   > **Poznámka:** Pokud je faktura naskenovaná jako obrázek (např. z fotky
   > mobilem), text v ní žádná knihovna takto nenajde — bylo by potřeba
   > OCR (optické rozpoznávání znaků), např. přes `pytesseract`. To je
   > vhodné rozšíření pro pokročilejší studenty.

2. **Text → strukturovaná data.** Máme sice text, ale je to jen jeden
   dlouhý řetězec. Abychom z něj vytáhli konkrétní hodnoty (číslo
   faktury, datum, částku), použijeme **regulární výrazy**. Např.:

   ```python
   re.search(r"Datum vystaveni:\s*(\d{2}\.\d{2}\.\d{4})", text)
   ```

   hledá text `"Datum vystaveni:"` a za ním datum ve formátu `DD.MM.RRRR`.

## Testy

Ve složce `tests/` je pár jednotkových testů (pytest) na parsovací logiku
z `extract_invoice_data.py` — ukázka, jak si v Pythonu ověřit, že regulární
výrazy fungují správně:

```bash
pip install -r requirements-dev.txt
pytest
```

## Úkoly pro studenty (rozšíření)

Až základní verzi pochopíte, zkuste si sami (referenční řešení najdete
ve složce [`solutions/`](solutions/README.md) — nakoukněte tam raději
až po vlastním pokusu):

1. **Přidejte DIČ/IČO** — do generátoru faktur přidejte řádek s IČO a
   napište regulární výraz, který ho z faktury vytáhne.
2. **Ošetřete chybějící údaje** — co se stane, když faktura nemá datum
   splatnosti? Zkuste do CSV zapsat `"NEZNÁMO"` místo prázdného řetězce.
3. **Validace částky** — ověřte, že `castka_kc` jde opravdu převést na
   `float`, a pokud ne, vypište varování.
4. **Analýza dat** — pomocí knihovny `pandas` načtěte `output/faktury.csv`
   a spočítejte součet všech faktur, nebo je seřaďte podle data.
5. **Vlastní PDF faktury** — zkuste stáhnout reálnou (anonymizovanou)
   fakturu jako PDF a upravte regulární výrazy tak, aby fungovaly i na ní.
   Tím si vyzkoušíte, že reálný svět je "špinavější" než vzorová data.
6. **(Pokročilé) OCR** — zkuste fakturu vytisknout a naskenovat/vyfotit,
   uložit jako PDF/obrázek a zpracovat pomocí `pytesseract` místo
   `pdfplumber`.

## Licence

Tento studijní materiál je uvolněn pod licencí [MIT](LICENSE) — můžete
ho volně používat, upravovat i šířit dál, včetně výuky.
