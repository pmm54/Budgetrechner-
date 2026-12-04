"""Startpunkt der Budgetrechner-Anwendung."""

from menu import anwendung_starten


# Begrüsst den Benutzer beim Programmstart.
def begruessung_anzeigen() -> None:
    """
    Gibt eine Begrüssung mit einem Rahmen aus #-Zeichen aus.

    Returns:
        None: Kein Rückgabewert.
    """
    print("#" * 40)
    print("#" + "Willkommen beim Budgetrechner".center(38) + "#")
    print("#" + "Einnahmen, Ausgaben und Budget".center(38) + "#")
    print("#" * 40)


# Startet das Programm.
def main() -> None:
    """
    Zeigt die Begrüssung und startet danach das Hauptmenü.

    Drückt der Benutzer Ctrl+C, endet das Programm ohne Fehlermeldung.
    Die Daten sind dann bereits gespeichert, weil jede Änderung sofort
    gespeichert wird.

    Returns:
        None: Kein Rückgabewert.
    """
    begruessung_anzeigen()
    try:
        anwendung_starten()
    except KeyboardInterrupt:
        print("\nProgramm beendet. Alle Daten sind gespeichert.")


if __name__ == "__main__":
    main()
