from story_01_budgetzeitraum import (
    monat_eingeben,
    monatsnummer_berechnen,
)

#Mit dieser Funktion kann man nach Kategorien filtern
def nach_kategorien_filtern(transaktionen:list[dict],kategorie:str)->list[dict]:
    ergebnis = []
    for eintrag in transaktionen:
        if eintrag["kategorie"] == kategorie:
            ergebnis.append(eintrag)
    return ergebnis

#Mit dieser Funktion kann man nach Zeitraum filtern
def nach_zeitraum_filtern(transaktionen:list[dict],startmonat:str,endmonat:str)-> list[dict]:
    ergebnis=[]
    start_nummer:int =monatsnummer_berechnen(startmonat)
    end_nummer:int = monatsnummer_berechnen(endmonat)
    for eintrag in transaktionen:
        aktuelle_nummer:int=(monatsnummer_berechnen(eintrag["monat"]))
        if(start_nummer<=aktuelle_nummer<=end_nummer):
            ergebnis.append(eintrag)
    return ergebnis

#Mit dieser Funktion kann man mit einem Suchbegriff filtern
def suchen(transaktionen:list[dict],suchbegriff:str)->list[dict]:
    ergebnis = []
    suchbegriff = suchbegriff.lower()
    for eintrag in transaktionen:
        if suchbegriff in eintrag ["kategorie"].lower():
            ergebnis.append(eintrag)
    return ergebnis

#Mit dieser Funktion werden die treffer angezeigt
def transaktionen_anzeigen(transaktionen:list[dict])-> None:
    if not transaktionen:
        print("Keine Treffer gefunden.")
        return
    for eintrag in transaktionen:
        print(
            f"{eintrag['monat']} | "
            f"{eintrag['kategorie']} | "
            f"{eintrag['betrag']}"   
        )

#Diese Funktion dient zur Hauptauswahl
def suchen_und_filtern(daten:dict)->None:
    alle_transaktionen = (daten["einnahmen"]+daten["ausgaben"])
    while True:
        print("\n1 Nach Kategorie filtern")
        print("2 Nach Zeitraum filtern")
        print("3 Suchbegriff")
        print("0 Zurück")

        auswahl:str=input("Auswahl:").strip()
        if auswahl == "1":
            kategorie = input("Kategorie:").strip()
            treffer = nach_kategorien_filtern(alle_transaktionen,kategorie)
            transaktionen_anzeigen(treffer)
        elif auswahl =="2":
            startmonat = monat_eingeben("Startmonat:")
            endmonat= monat_eingeben("Endmonat:")
            treffer= nach_zeitraum_filtern(alle_transaktionen,startmonat,endmonat)
            transaktionen_anzeigen(treffer)
        elif auswahl =="3":
            suchbegriff=input("Suchbegriff:").strip()
            treffer = suchen(alle_transaktionen,suchbegriff)
            transaktionen_anzeigen(treffer)
        elif auswahl =="0":
            return
        else:
            print("Bitte 0 bis 3 wählen:")