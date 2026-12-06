from story_01_budgetzeitraum import (
    monat_eingeben,
    monatsnummer_berechnen,geld_formatieren
)
from story_02_Kategorien_verwalten import kategorie_auswaehlen


# Filtert Transaktionen nach Kategorien.
def nach_kategorien_filtern(transaktionen: list[dict], kategorie: str) -> list[dict]:
    ergebnis: list[dict] = []

    for eintrag in transaktionen:
        if eintrag["kategorie"].lower() == kategorie.lower():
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

# Filtert Transaktionen nach einem Suchbegriff.
def nach_suchbegriff_filtern(
    transaktionen: list[dict],
    suchbegriff: str
) -> list[dict]:

    ergebnis: list[dict] = []
    suchbegriff = suchbegriff.lower()

    for eintrag in transaktionen:
        if (
            suchbegriff in eintrag["kategorie"].lower()
            or suchbegriff in eintrag["monat"]
            or suchbegriff in geld_formatieren(eintrag["betrag"]).lower()
        ):
            ergebnis.append(eintrag)

    return ergebnis


# Zeigt die gefundenen Transaktionen an.
def transaktionen_anzeigen(transaktionen: list[dict]) -> None:

    if not transaktionen:
        print("Keine Treffer gefunden.")
        return

    for eintrag in transaktionen:

        zusatz: str = ""

        if "intervall" in eintrag:
            if eintrag["aktiv"]:
                zusatz = " | Wiederkehrend (aktiv)"
            else:
                zusatz = " | Wiederkehrend (inaktiv)"

        print(
            f"{eintrag['monat']} | "
            f"{eintrag['kategorie']} | "
            f"{geld_formatieren(eintrag['betrag'])}"
            f"{zusatz}"
        )

#Diese Funktion dient zur Hauptauswahl
def suchen_und_filtern(daten:dict)->None:
    alle_transaktionen = (daten["einnahmen"]+daten["ausgaben"]+ daten["wiederkehrende_einnahmen"]+ daten["wiederkehrende_ausgaben"])
    while True:
        print("\n1 Nach Kategorie filtern")
        print("2 Nach Zeitraum filtern")
        print("3 Mit Suchbegriff suchen")
        print("0 Zurück")

        auswahl:str=input("Auswahl:").strip()
        if auswahl == "1":
            kategorie: str = kategorie_auswaehlen(daten)

            if kategorie == "":
                continue

            treffer = nach_kategorien_filtern(alle_transaktionen, kategorie)

            transaktionen_anzeigen(treffer)
        
        elif auswahl == "2":
            startmonat: str = monat_eingeben("Startmonat")
            if startmonat == "":
                continue

            endmonat: str = monat_eingeben("Endmonat")
            if endmonat == "":
                continue

            if startmonat > endmonat:
                print("Der Startmonat darf nicht nach dem Endmonat liegen.")
                continue

            treffer = nach_zeitraum_filtern(alle_transaktionen, startmonat, endmonat)

            transaktionen_anzeigen(treffer)
        elif auswahl == "3":
            suchbegriff: str = input("Suchbegriff: ").strip()

            if suchbegriff == "":
                print("Bitte einen Suchbegriff eingeben.")
                continue

            treffer = nach_suchbegriff_filtern(alle_transaktionen, suchbegriff)

            transaktionen_anzeigen(treffer)
        elif auswahl =="0":
            return
        else:
            print("Bitte 0 bis 3 wählen:")

