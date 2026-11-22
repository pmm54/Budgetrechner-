"""Startpunkt der Budgetrechner-Anwendung."""

from menu import anwendung_starten


# Startet das Programm über das bestehende Menümodul.
def main() -> None:
    """Übergibt die Programmsteuerung an anwendung_starten."""
    anwendung_starten()


if __name__ == "__main__":
    main()
