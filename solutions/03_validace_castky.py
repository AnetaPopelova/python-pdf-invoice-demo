"""
Řešení úkolu 3: Validace částky

Než extrahovanou částku uložíme do CSV, ověříme, že jde skutečně
převést na float - a pokud ne, vypíšeme varování místo tichého selhání.
"""


def validuj_castku(castka_text: str) -> float | None:
    try:
        return float(castka_text.replace(" ", "").replace(",", "."))
    except ValueError:
        print(f"VAROVÁNÍ: částku '{castka_text}' se nepodařilo převést na číslo")
        return None


if __name__ == "__main__":
    print(validuj_castku("59569.00"))  # 59569.0
    print(validuj_castku("1 234,50"))  # 1234.5
    print(validuj_castku("neplatna hodnota"))  # None + varování
