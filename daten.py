"""Lesen und Schreiben der Programmdaten in der Datei budgetdaten.txt.

Jede Zeile ist ein Datensatz. Die Felder sind mit | getrennt, zum Beispiel:
    AUSGABE|2026-11|4550|Lebensmittel
"""

import shutil
from datetime import datetime
from pathlib import Path
from typing import TextIO

DATENDATEI: Path = Path(__file__).with_name("budgetdaten.txt")
BACKUPDATEI: Path = Path(__file__).with_name("budgetdaten_backup.txt")
DEMODATEI: Path = Path(__file__).with_name("testdaten") / "demo_budgetdaten.txt"


# Erstellt die leere Grundstruktur der Programmdaten.
def leere_daten_erstellen() -> dict:
    """
    Erstellt das Dictionary, in dem alle Programmdaten liegen.

    Returns:
        dict: Leeres Budget, leere Listen und leeres Archiv.
    """
    return {
        "budget": {},
        "einnahmen": [],
        "ausgaben": [],
        "wiederkehrende_einnahmen": [],
        "wiederkehrende_ausgaben": [],
        "archiv": {},
        "kategorien":set(),
    }

def gespeicherten_monat_pruefen(monat:str)-> None:
    datum =datetime.strptime(monat,"%Y-%m")
    if datum.strftime("%Y-%m") !=monat:
        raise ValueError ("Ungültiger Monat")




# Liest eine einzelne Zeile der Datei ein.
def zeile_einlesen(daten: dict, zeile: str) -> None:
    """
    Wandelt eine Zeile der Datei um und legt sie in den Programmdaten ab.

    Args:
        daten (dict): Gemeinsame Programmdaten.
        zeile (str): Eine Zeile ohne Zeilenumbruch.

    Returns:
        None: Kein Rückgabewert.

    Raises:
        ValueError, IndexError, KeyError: Wenn die Zeile ungültig ist.
    """
    teile: list[str] = zeile.split("|")
    art: str = teile[0]
    if art == "KATEGORIE":
        kategorie:str = "|".join(teile[1:]).strip().upper()
        if kategorie == "":
            raise ValueError("Leere Kategorie")
        daten["kategorien"].add(kategorie)
        return
    monat: str = teile[1]
    gespeicherten_monat_pruefen(monat)

    if art == "BUDGET":
        daten["budget"] = {
            "start": monat,
            "dauer": int(teile[2]),
            "betrag": int(teile[3]),
        }
    elif art == "ARCHIV":
        daten["archiv"][monat] = {"budget": int(teile[2]), "ausgaben": []}
    elif art in ("WIEDERKEHRENDE_EINNAHMEN", "WIEDERKEHRENDE_AUSGABEN"):
        gespeicherten_monat_pruefen(teile[-2])
        # Die letzten drei Felder sind fix. Alles dazwischen ist die
        # Kategorie, damit sie selbst auch ein | enthalten darf.
        regel: dict = {
            "monat": monat,
            "betrag": int(teile[2]),
            "kategorie": "|".join(teile[3:-3]).strip().upper(),
            "intervall": teile[-3],
            "naechste_faelligkeit": teile[-2],
            "aktiv": teile[-1] == "True",
        }
        daten[art.lower()].append(regel)
        daten["kategorien"].add(regel["kategorie"])
    elif art in ("EINNAHME", "AUSGABE", "ARCHIVAUSGABE"):
        # Die Kategorie steht am Ende und darf selbst ein | enthalten.
        eintrag: dict = {
            "monat": monat,
            "betrag": int(teile[2]),
            "kategorie": "|".join(teile[3:]).strip().upper(),
        }
        if art == "EINNAHME":
            daten["einnahmen"].append(eintrag)
        elif art == "AUSGABE":
            daten["ausgaben"].append(eintrag)
        else:
            daten["archiv"][monat]["ausgaben"].append(eintrag)
        daten["kategorien"].add(eintrag["kategorie"])
    else:
        raise ValueError(f"Unbekannter Datensatztyp: {art}")


# Lädt alle Daten aus der TXT-Datei.
def daten_laden() -> dict:
    """
    Lädt Budget, Buchungen, wiederkehrende Zahlungen und Archiv.

    Fehlt die Datei, startet das Programm mit leeren Daten.
    Ungültige Zeilen werden mit einer Warnung übersprungen.

    Returns:
        dict: Gemeinsame Programmdaten.
    """
    daten: dict = leere_daten_erstellen()
    ungueltige_zeilen: int = 0
    try:
        datei: TextIO = open(DATENDATEI, "r", encoding="utf-8")
    except FileNotFoundError:
        print("Start mit leeren Daten.")
    else:
        with datei:
            for nummer, zeile in enumerate(datei, start=1):
                zeile = zeile.rstrip("\n")
                if zeile.strip() == "":
                    continue
                try:
                    zeile_einlesen(daten, zeile)
                except (ValueError, IndexError, KeyError):
                    print(f"Warnung: Zeile {nummer} ist ungültig und wird übersprungen.")
                    ungueltige_zeilen = ungueltige_zeilen + 1

    if ungueltige_zeilen > 0:
        # Originaldatei sichern, weil ungültige Zeilen beim Speichern wegfallen.
        shutil.copy(DATENDATEI, BACKUPDATEI)
        print(f"Achtung: {ungueltige_zeilen} ungültige Zeilen fallen beim nächsten Speichern weg.")
        print(f"Die Originaldatei wurde als {BACKUPDATEI.name} gesichert.")
    return daten


# Kopiert die Demo-Daten als budgetdaten.txt.
def demodaten_kopieren() -> None:
    """
    Kopiert testdaten/demo_budgetdaten.txt als budgetdaten.txt.

    Die Demo-Datei selbst bleibt dabei unverändert.

    Returns:
        None: Kein Rückgabewert.
    """
    try:
        shutil.copy(DEMODATEI, DATENDATEI)
    except FileNotFoundError:
        print("Die Demo-Datei wurde nicht gefunden.")
    else:
        print("Demo-Daten geladen.")


# Baut den Dateiinhalt Zeile für Zeile auf.
def zeilen_erstellen(daten: dict) -> list[str]:
    """
    Wandelt die Programmdaten in die Zeilen der TXT-Datei um.

    Args:
        daten (dict): Gemeinsame Programmdaten.

    Returns:
        list[str]: Alle Zeilen inklusive Zeilenumbruch.
    """
    zeilen: list[str] = []
    for kategorie in sorted(daten["kategorien"]):
        zeilen.append(f"KATEGORIE|{kategorie}\n")

    budget: dict = daten["budget"]
    if budget:
        zeilen.append(f"BUDGET|{budget['start']}|{budget['dauer']}|{budget['betrag']}\n")

    for art, kennung in (("einnahmen", "EINNAHME"), ("ausgaben", "AUSGABE")):
        for eintrag in daten[art]:
            zeilen.append(
                f"{kennung}|{eintrag['monat']}|{eintrag['betrag']}|{eintrag['kategorie']}\n"
            )

    for art in ("wiederkehrende_einnahmen", "wiederkehrende_ausgaben"):
        for regel in daten[art]:
            zeilen.append(
                f"{art.upper()}|{regel['monat']}|{regel['betrag']}|{regel['kategorie']}"
                f"|{regel['intervall']}|{regel['naechste_faelligkeit']}|{regel['aktiv']}\n"
            )

    for monat, archiveintrag in daten["archiv"].items():
        zeilen.append(f"ARCHIV|{monat}|{archiveintrag['budget']}\n")
        for ausgabe in archiveintrag["ausgaben"]:
            zeilen.append(f"ARCHIVAUSGABE|{monat}|{ausgabe['betrag']}|{ausgabe['kategorie']}\n")

    return zeilen


# Speichert alle Daten in der TXT-Datei.
def daten_speichern(daten: dict) -> None:
    """
    Speichert alle Programmdaten in der TXT-Datei.

    Die Zeilen werden zuerst vollständig erstellt und erst danach in die
    Datei geschrieben. Tritt beim Erstellen ein Fehler auf, bleibt die
    bisherige Datei unverändert.

    Args:
        daten (dict): Gemeinsame Programmdaten.

    Returns:
        None: Kein Rückgabewert.
    """
    zeilen: list[str] = zeilen_erstellen(daten)
    try:
        with open(DATENDATEI, "w", encoding="utf-8") as datei:
            datei.writelines(zeilen)
    except OSError:
        print("Fehler: Die Daten konnten nicht gespeichert werden.")
