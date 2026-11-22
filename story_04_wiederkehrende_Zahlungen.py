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

