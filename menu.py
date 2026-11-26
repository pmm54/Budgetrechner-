"""Verbindet das Hauptmenü mit den vorhandenen Story-Funktionen."""

from daten import daten_laden
from story_01_budgetzeitraum import (
    budget_anzeigen,
    budget_erfassen,
    monat_eingeben,
)
from story_02_Kategorien_verwalten import Hauptauswahl
from story_03_transaktionen import transaktionen_verwalten
from story_05_06_budgetberechnung import verfuegbares_budget_anzeigen
from story_07_monatsuebersicht import ausgaben_anzeigen, monatsausgaben_filtern
from story_09_archiv import archiv_anzeigen, monat_archivieren
from story_04_wiederkehrende_Zahlungen import wiederkehrende_zahlungen_ausfuehren
from story_08_suchen_und_filtern import suchen_und_filtern

# Startet die Bedienung der Anwendung.
def anwendung_starten() -> None:
    """
    Lädt einmal die Daten und verarbeitet Menüeingaben bis zur Auswahl 0.

    Returns:
        None: Kein Rückgabewert.
    """
    daten: dict = daten_laden()
    while True:
        print("\n1 Budgetzeitraum festlegen")
        print("2 Budgetzeitraum anzeigen")
        print("3 Kategorien verwalten")
        print("4 Buchungen verwalten (einmalig und wiederkehrend)")
        print("5 Verfügbares Monatsbudget berechnen")
        print("6 Monatsübersicht anzeigen")
        print("7 Vergangenen Monat archivieren")
        print("8 Archiv anzeigen")
        print("9 Suchen und Filtern")
        print("0 Beenden")
        auswahl: str = input("Auswahl: ").strip()

        if auswahl == "0":
            return
        elif auswahl == "1":
            budget_erfassen(daten)
        elif auswahl == "2":
            budget_anzeigen(daten["budget"])
        elif auswahl == "3":
            Hauptauswahl(daten)
        elif auswahl == "4":
            transaktionen_verwalten(daten)
        elif auswahl == "5":
            monat: str = monat_eingeben("Budgetberechnung")
            if monat != "":
                wiederkehrende_zahlungen_ausfuehren(daten,monat)
                verfuegbares_budget_anzeigen(daten, monat)
        elif auswahl == "6":
            monat = monat_eingeben("Monatsübersicht")
            if monat != "":
                wiederkehrende_zahlungen_ausfuehren(daten,monat)
                ausgaben: list[dict] = monatsausgaben_filtern(daten["ausgaben"], monat)
                ausgaben_anzeigen(ausgaben)
        elif auswahl == "7":
            monat = monat_eingeben("Zu archivieren")
            if monat != "":
                monat_archivieren(daten, monat)
        elif auswahl == "8":
            archiv_anzeigen(daten["archiv"])
        elif auswahl == "9":
            suchen_und_filtern(daten)
        else:
            print("Bitte eine Zahl von 0 bis 9 wählen.")
