"""Story 9: Vergangene Monate archivieren und wieder anzeigen."""

from datetime import date

from daten import daten_speichern
from story_01_budgetzeitraum import (
    bestaetigung_abfragen,
    geld_formatieren,
    monat_eingeben,
    monatsnummer_berechnen,
)
from story_07_monatsuebersicht import ausgaben_anzeigen, monatsausgaben_filtern


# Prüft, ob ein Monat schon vorbei ist.
def ist_vergangener_monat(monat: str) -> bool:
    """
    Prüft, ob der Monat vor dem aktuellen Monat liegt.

    Args:
        monat (str): Monat im Format JJJJ-MM.

    Returns:
        bool: True, wenn der Monat vorbei ist.
    """
    aktueller_monat: str = date.today().strftime("%Y-%m")
    return monatsnummer_berechnen(monat) < monatsnummer_berechnen(aktueller_monat)


# Berechnet das Budget eines einzelnen Monats.
def monatsbudget_berechnen(budget: dict, monat: str) -> int:
    """
    Teilt das Gesamtbudget gleichmässig auf die Monate auf.

    Übrige Rappen erhalten die ersten Monate, damit die Summe stimmt.
    Beispiel: CHF 100.00 auf 3 Monate ergibt 33.34, 33.33 und 33.33.

    Args:
        budget (dict): Budget mit Start, Dauer und Betrag in Rappen.
        monat (str): Monat im Format JJJJ-MM.

    Returns:
        int: Monatsbudget in Rappen oder -1, wenn der Monat ausserhalb liegt.
    """
    abstand: int = monatsnummer_berechnen(monat) - monatsnummer_berechnen(budget["start"])
    if abstand < 0 or abstand >= budget["dauer"]:
        return -1

    monatsbudget: int = budget["betrag"] // budget["dauer"]
    rest: int = budget["betrag"] % budget["dauer"]
    if abstand < rest:
        monatsbudget = monatsbudget + 1
    return monatsbudget


# Speichert einen vergangenen Monat im Archiv.
def monat_archivieren(daten: dict, monat: str) -> None:
    """
    Speichert Monatsbudget und eine Kopie der Ausgaben im Archiv.

    Vorher werden Budget und Ausgaben angezeigt und der Benutzer muss
    bestätigen, weil ein archivierter Monat nicht mehr geändert werden kann.

    Args:
        daten (dict): Gemeinsame Programmdaten.
        monat (str): Monat im Format JJJJ-MM.

    Returns:
        None: Kein Rückgabewert.
    """
    if not ist_vergangener_monat(monat):
        print("Nur vergangene Monate können archiviert werden.")
        return
    if monat in daten["archiv"]:
        print("Dieser Monat ist bereits archiviert.")
        return
    if not daten["budget"]:
        print("Erfasse zuerst einen Budgetzeitraum.")
        return

    monatsbudget: int = monatsbudget_berechnen(daten["budget"], monat)
    if monatsbudget < 0:
        print("Dieser Monat liegt nicht im Budgetzeitraum.")
        return

    ausgaben: list[dict] = monatsausgaben_filtern(daten["ausgaben"], monat)
    if not ausgaben:
        print("Für diesen Monat sind keine Ausgaben vorhanden.")
        return

    print(f"\nDas wird für {monat} archiviert:")
    print(f"Monatsbudget: {geld_formatieren(monatsbudget)}")
    ausgaben_anzeigen(ausgaben)
    if not bestaetigung_abfragen("Archivieren? Das kann nicht rückgängig gemacht werden."):
        print("Nicht archiviert.")
        return

    # Kopien speichern, damit spätere Änderungen das Archiv nicht verändern.
    kopien: list[dict] = []
    for ausgabe in ausgaben:
        kopien.append(ausgabe.copy())

    daten["archiv"][monat] = {"budget": monatsbudget, "ausgaben": kopien}
    daten_speichern(daten)
    print(f"{monat} wurde archiviert.")


# Erklärt das Archivieren und fragt den Monat ab.
def archivieren_starten(daten: dict) -> None:
    """
    Erklärt, was Archivieren bewirkt, und archiviert den gewählten Monat.

    Args:
        daten (dict): Gemeinsame Programmdaten.

    Returns:
        None: Kein Rückgabewert.
    """
    print("\n--- Monat archivieren ---")
    print("Speichert Monatsbudget und Ausgaben eines Monats dauerhaft im Archiv.")
    print("Möglich für vergangene Monate im Budgetzeitraum, die Ausgaben haben.")
    monat: str = monat_eingeben("Welcher Monat soll archiviert werden?")
    if monat != "":
        monat_archivieren(daten, monat)


# Zeigt einen archivierten Monat an.
def archiv_anzeigen(archiv: dict) -> None:
    """
    Listet die archivierten Monate auf und zeigt den gewählten Monat an.

    Args:
        archiv (dict): Archivierte Monate mit Budget und Ausgaben.

    Returns:
        None: Kein Rückgabewert.
    """
    if not archiv:
        print("Es sind noch keine Monate archiviert.")
        return

    print("Archivierte Monate:")
    for archivierter_monat in archiv:
        print(f"  {archivierter_monat}")

    # So lange fragen, bis ein archivierter Monat oder Enter kommt.
    while True:
        monat: str = monat_eingeben("Welchen Monat aus der Liste anzeigen?")
        if monat == "":
            return
        if monat in archiv:
            break
        print(f"„{monat}“ ist nicht im Archiv. Bitte einen Monat aus der Liste wählen.")

    archiveintrag: dict = archiv[monat]
    print(f"\nArchiv {monat}")
    print(f"Monatsbudget: {geld_formatieren(archiveintrag['budget'])}")
    ausgaben_anzeigen(archiveintrag["ausgaben"])
