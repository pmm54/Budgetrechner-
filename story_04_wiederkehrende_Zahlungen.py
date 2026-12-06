from story_01_budgetzeitraum import (monat_eingeben,betrag_eingeben,geld_formatieren)
from daten import daten_speichern





#Fragt die Angaben einer wiederkehrenden Zahlung ab. 
def wiederkehrende_zahlung_eingeben()-> dict:
    monat:str =monat_eingeben("Startmonat")
    if monat =="":
        return{}
    betrag:int=betrag_eingeben("Betrag")
    if betrag <0:
        return{}
    kategorie:str=input("Kategorie: ").strip().upper()
    if kategorie=="":
         print("Bitte eine Kategorie eingeben.")
         return{}
    return {
        "monat": monat,
        "kategorie": kategorie,
        "betrag": betrag,
        "intervall": "monatlich",
        "naechste_faelligkeit": monat,
        "aktiv": True
    }

# Erfasst eine wiederkehrende Zahlung.
def wiederkehrende_zahlung_hinzufuegen(daten: dict, art: str) -> None:
    eintrag: dict = wiederkehrende_zahlung_eingeben()

    if not eintrag:
        return
    daten[art].append(eintrag)
    daten["kategorien"].add(eintrag["kategorie"])
    daten_speichern(daten)
    print("Eintrag gespeichert.")

#Mit dieser Funktion wird der nächste Monat berechnet
def naechster_monat(monat:str)->str:
    jahr_str,monat_str = monat.split("-")

    jahr:int = int(jahr_str)
    monat_nummer:int=int(monat_str)

    monat_nummer +=1

    if monat_nummer>12:
        monat_nummer=1
        jahr+=1
    return f"{jahr:04d}-{monat_nummer:02d}"

# Führt monatlich wiederkehrende Zahlungen aus.
def wiederkehrende_zahlungen_ausfuehren(daten: dict, monat: str) -> None:
    for art in ("einnahmen", "ausgaben"):
        for eintrag in daten["wiederkehrende_" + art]:

            if eintrag["aktiv"] and eintrag["naechste_faelligkeit"] == monat:

                daten[art].append(
                    {
                        "monat": monat,
                        "betrag": eintrag["betrag"],
                        "kategorie": eintrag["kategorie"]
                    }
                )
                daten["kategorien"].add(eintrag["kategorie"])

                eintrag["naechste_faelligkeit"] = naechster_monat(
                    eintrag["naechste_faelligkeit"]
                )

    daten_speichern(daten)

#Diese Funktion wird zum deaktiveren der Weiderkehrenden Zahlungen verwendet
def wiederkehrende_zahlung_deaktivieren(daten:dict,art:str)->None:
    if not daten[art]:
        print("Keine Einträge vorhanden")
        return
    print("\nVorhandene Einträge:")
    for nummer, eintrag in enumerate(daten[art],start=1):
        print(
            f"{nummer}: "
            f"{eintrag['kategorie']} | "
            f"{geld_formatieren(eintrag['betrag'])} | "
            f"Aktiv: {eintrag['aktiv']}"
        )
    auswahl:str=input("Welche Nummer möchten Sie deaktivieren?").strip()
    if not auswahl.isdecimal() or len(auswahl)>12:
        print("ungültige Eingabe.")
        return
    index:int = int(auswahl)-1
    if index < 0 or index >= len(daten[art]):
        print("ungültige Eingabe.")
        return 
    daten[art][index]["aktiv"]= False
    daten_speichern(daten)
    print("Eintrag wurde deaktiviert.")