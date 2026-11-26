from story_01_budgetzeitraum import (monat_eingeben,betrag_eingeben,)
from daten import daten_speichern





#Diese Funktion dient dazu weiderkehrende Einnahmen einzugeben
def wiederkehrende_einnahme_eingeben() -> dict:
    monat:str = monat_eingeben("Starmonat")
    if monat == "":
        return {}
    betrag: int = betrag_eingeben ("Betrag")
    if betrag < 0:
        return {}
    kategorie: str = input("Kategorie:").strip()
    if kategorie == "":
        print("Bitte eine Kategorie eingeben")
        return {}
    intervall:str = input("Intervall (monatlich):").strip().lower()
    if intervall != "monatlich":
        print("Derzeit wird nur monatlich unterstützt.")
        return{}
    naechste_faelligkeit: str = monat_eingeben("Nächster fääliger Monat")
    if naechste_faelligkeit == "":
        return {}    
    aktiv:bool = True
    return {"monat": monat, "kategorie": kategorie, "betrag": betrag, "intervall":intervall,"naechste_faelligkeit": naechste_faelligkeit,"aktiv":aktiv}

#Diese Funktion dient dazu weiderkehrende Ausgaben einzugeben
def wiederkehrende_ausgaben_eingeben() -> dict:
    monat:str = monat_eingeben("Starmonat")
    if monat == "":
        return {}
    betrag: int = betrag_eingeben ("Betrag")
    if betrag < 0:
        return {}
    kategorie: str = input("Kategorie:").strip()
    if kategorie == "":
        print("Bitte eine Kategorie eingeben")
        return {}
    intervall:str = input("Intervall (monatlich):").strip().lower()
    if intervall != "monatlich":
        print("Derzeit wird nur monatlich unterstützt.")
        return{}
    naechste_faelligkeit: str = monat_eingeben("Nächster fääliger Monat")
    if naechste_faelligkeit == "":
        return {}    
    aktiv:bool = True
    return {"monat": monat, "kategorie": kategorie, "betrag": betrag, "intervall":intervall,"naechste_faelligkeit": naechste_faelligkeit,"aktiv":aktiv}

#Erfasst wiederkehrende Einnahmen
def wiederkehrende_einnahme_hinzufuegen(daten:dict, art:str)->None:
    eintrag: dict = wiederkehrende_einnahme_eingeben()
    if not eintrag:
        return
    daten[art].append(eintrag)
    daten_speichern(daten)
    print("Eintrag gespeichert")

#Erfasst wiederkehrende Einnahmen
def wiederkehrende_ausgabe_hinzufügen(daten:dict,art:str)->None:
    eintrag:dict = wiederkehrende_ausgaben_eingeben()
    if not eintrag: 
        return
    daten[art].append(eintrag)
    daten_speichern(daten)
    print("Eintrag gespeichert")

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

def wiederkehrende_zahlungen_ausfuehren(daten:dict,monat:str)->None:
    for eintrag in daten["wiederkehrende_einnahmen"]:
        if eintrag["aktiv"] and eintrag["naechste_faelligkeit"]== monat:
            daten["einnahmen"].append(
                {
                    "monat":monat,
                    "betrag":eintrag["betrag"],
                    "kategorie":eintrag["kategorie"]
                }
            )
            eintrag["naechste_faelligkeit"]= naechster_monat(eintrag["naechste_faelligkeit"])
    for eintrag in daten["wiederkehrende_ausgaben"]:
        if eintrag["aktiv"] and eintrag ["naechste_faelligkeit"] == monat:
            daten["ausgaben"].append(
                {
                    "monat":monat,
                    "betrag":eintrag["betrag"],
                    "kategorie":eintrag["kategorie"]
                }
            )
            eintrag["naechste_faelligkeit"] = naechster_monat(eintrag["naechste_faelligkeit"])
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
            f"{eintrag['betrag']} | "
            f"Aktiv: {eintrag['aktiv']}"
        )
    auswahl:str=input("Welche Nummer möchten Sie deaktivieren?").strip()
    if not auswahl.isdigit():
        print("ungültige Eingabe.")
        return
    index:int = int(auswahl)-1
    if index < 0 or index >= len(daten[art]):
        print("ungültige Eingabe.")
        return 
    daten[art][index]["aktiv"]= False
    daten_speichern(daten)
    print("Eintrag wurde deaktiviert.")