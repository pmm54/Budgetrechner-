"""Hauptmenü: verbindet die Menüauswahl mit den Funktionen der Storys."""

from datetime import date

from daten import DATENDATEI, daten_laden, demodaten_kopieren
from story_01_budgetzeitraum import (
    bestaetigung_abfragen,
    budget_anzeigen,
    budget_erfassen,
    monat_eingeben,
)
from story_02_Kategorien_verwalten import Hauptauswahl
from story_03_transaktionen import transaktionen_verwalten
from story_04_wiederkehrende_Zahlungen import wiederkehrende_zahlungen_ausfuehren
from story_05_06_budgetberechnung import verfuegbares_budget_anzeigen
from story_07_monatsuebersicht import monatsuebersicht_anzeigen
from story_08_suchen_und_filtern import suchen_und_filtern
from story_09_archiv import archiv_anzeigen, archivieren_starten


# Bucht alle fälligen wiederkehrenden Zahlungen bis zu einem Monat.
def zahlungen_nachbuchen(daten: dict, bis_monat: str) -> None:
    """
    Bucht fällige wiederkehrende Zahlungen Monat für Monat nach.

    So fehlen keine Buchungen, auch wenn ein Monat übersprungen wurde.

    Args:
        daten (dict): Gemeinsame Programmdaten.
        bis_monat (str): Letzter zu buchender Monat im Format JJJJ-MM.

    Returns:
        None: Kein Rückgabewert.
    """
    while True:
        faellige_monate: list[str] = []
        for art in ("wiederkehrende_einnahmen", "wiederkehrende_ausgaben"):
            for regel in daten[art]:
                if regel["aktiv"] and regel["naechste_faelligkeit"] <= bis_monat:
                    faellige_monate.append(regel["naechste_faelligkeit"])
        if not faellige_monate:
            return
        # Den frühesten Monat zuerst buchen, damit die Reihenfolge stimmt.
        wiederkehrende_zahlungen_ausfuehren(daten, min(faellige_monate))


# Zeigt die Auswahlmöglichkeiten des Hauptmenüs.
def hauptmenue_anzeigen(budget: dict) -> None:
    """
    Gibt alle Menüpunkte des Hauptmenüs aus.

    Ist noch kein Budget erfasst, erscheint ein Tipp für den Einstieg.

    Args:
        budget (dict): Aktuelles Budget, leer wenn noch keines erfasst ist.

    Returns:
        None: Kein Rückgabewert.
    """
    print("\n========== Hauptmenü ==========")
    if not budget:
        print("Tipp: Lege zuerst mit 1 einen Budgetzeitraum fest.")
    print("1 Budgetzeitraum festlegen")
    print("2 Budgetzeitraum anzeigen")
    print("3 Kategorien verwalten")
    print("4 Buchungen verwalten (einmalig und wiederkehrend)")
    print("5 Verfügbares Budget eines Monats (Einnahmen minus Ausgaben)")
    print("6 Monatsübersicht (Ausgaben pro Kategorie)")
    print("7 Vergangenen Monat archivieren")
    print("8 Archiv anzeigen")
    print("9 Suchen und Filtern")
    print("0 Beenden")


# Startet die Bedienung der Anwendung.
def anwendung_starten() -> None:
    """
    Lädt die Daten und führt die gewählten Menüpunkte aus, bis 0 kommt.

    Gibt es noch keine Datendatei, werden zuerst Demo-Daten angeboten.

    Returns:
        None: Kein Rückgabewert.
    """
    # Beim ersten Start (noch keine Datei) Demo-Daten anbieten.
    if not DATENDATEI.exists():
        print("Noch keine gespeicherten Daten gefunden.")
        if bestaetigung_abfragen("Demo-Daten mit Beispielbudget laden?"):
            demodaten_kopieren()

    daten: dict = daten_laden()
    heute: str = date.today().strftime("%Y-%m")

    while True:
        # Vor jeder Auswahl alle bis heute fälligen Zahlungen buchen (Story 4).
        # Zukünftige Monate werden erst gebucht, wenn sie erreicht sind.
        zahlungen_nachbuchen(daten, heute)
        hauptmenue_anzeigen(daten["budget"])
        auswahl: str = input("Auswahl (0 bis 9): ").strip()

        if auswahl == "0":
            print("Auf Wiedersehen! Alle Daten sind gespeichert.")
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
                verfuegbares_budget_anzeigen(daten, monat)
        elif auswahl == "6":
            monat = monat_eingeben("Monatsübersicht")
            if monat != "":
                monatsuebersicht_anzeigen(daten, monat)
        elif auswahl == "7":
            archivieren_starten(daten)
        elif auswahl == "8":
            archiv_anzeigen(daten["archiv"])
        elif auswahl == "9":
            suchen_und_filtern(daten)
        else:
            print(f"„{auswahl}“ ist keine gültige Auswahl. Bitte eine Zahl von 0 bis 9 wählen.")
