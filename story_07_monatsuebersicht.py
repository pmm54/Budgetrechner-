"""Story 7: Monatsübersicht der Ausgaben anzeigen."""

from story_01_budgetzeitraum import geld_formatieren


# Wählt die Ausgaben eines Monats aus.
def monatsausgaben_filtern(ausgaben: list[dict], monat: str) -> list[dict]:
    """
    Sammelt alle Ausgaben des gewählten Monats in einer neuen Liste.

    Args:
        ausgaben (list[dict]): Ausgaben mit Monat, Kategorie und Betrag.
        monat (str): Monat im Format JJJJ-MM.

    Returns:
        list[dict]: Ausgaben dieses Monats oder eine leere Liste.
    """
    ergebnis: list[dict] = []
    for ausgabe in ausgaben:
        if ausgabe["monat"] == monat:
            ergebnis.append(ausgabe)
    return ergebnis


# Summiert die Ausgaben pro Kategorie.
def summen_pro_kategorie_berechnen(ausgaben: list[dict]) -> dict[str, int]:
    """
    Addiert die Beträge aller Ausgaben je Kategorie.

    Args:
        ausgaben (list[dict]): Ausgaben mit Kategorie und Betrag in Rappen.

    Returns:
        dict[str, int]: Kategorie als Schlüssel, Summe in Rappen als Wert.
    """
    summen: dict[str, int] = {}
    for ausgabe in ausgaben:
        kategorie: str = ausgabe["kategorie"]
        summen[kategorie] = summen.get(kategorie, 0) + ausgabe["betrag"]
    return summen


# Zeigt Gesamtsumme und Summen pro Kategorie an.
def ausgaben_anzeigen(ausgaben: list[dict]) -> None:
    """
    Zeigt die Gesamtausgaben und die Summe jeder Kategorie an.

    Ohne Ausgaben wird ein Gesamtbetrag von CHF 0.00 angezeigt.

    Args:
        ausgaben (list[dict]): Ausgaben mit Kategorie und Betrag in Rappen.

    Returns:
        None: Kein Rückgabewert.
    """
    summen: dict[str, int] = summen_pro_kategorie_berechnen(ausgaben)
    gesamt: int = sum(summen.values())

    print(f"Gesamtausgaben: {geld_formatieren(gesamt)}")
    for kategorie, summe in summen.items():
        print(f"  {kategorie}: {geld_formatieren(summe)}")


# Zeigt die Monatsübersicht für einen Monat an.
def monatsuebersicht_anzeigen(daten: dict, monat: str) -> None:
    """
    Filtert die Ausgaben des Monats und zeigt die Übersicht an.

    Args:
        daten (dict): Gemeinsame Programmdaten.
        monat (str): Monat im Format JJJJ-MM.

    Returns:
        None: Kein Rückgabewert.
    """
    print(f"\nMonatsübersicht {monat}")
    ausgaben: list[dict] = monatsausgaben_filtern(daten["ausgaben"], monat)
    if not ausgaben:
        print("Für diesen Monat sind keine Ausgaben erfasst.")
    ausgaben_anzeigen(ausgaben)
