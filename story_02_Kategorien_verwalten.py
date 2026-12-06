from daten import daten_speichern

# Lässt den Benutzer eine Kategorie auswählen.
def kategorie_auswaehlen(daten: dict) -> str:

    if not daten["kategorien"]:
        print("\nKeine Kategorien vorhanden.")
        return ""

    kategorien_liste: list[str] = sorted(daten["kategorien"])

    print("\nKategorien:")

    for nummer, kategorie in enumerate(kategorien_liste, start=1):
        print(f"{nummer}: {kategorie}")

    while True:
        eingabe: str = input(
            "Nummer der Kategorie (Enter = Abbrechen): "
        ).strip()

        if eingabe == "":
            return ""

        if not eingabe.isdecimal() or len(eingabe) > 12:
            print("Bitte eine gültige Zahl eingeben.")
            continue

        nummer: int = int(eingabe)

        if nummer < 1 or nummer > len(kategorien_liste):
            print("Ungültige Nummer.")
            continue

        return kategorien_liste[nummer - 1]

# Hauptmenü der Kategorieverwaltung.
def Hauptauswahl(daten: dict) -> None:

    while True:
        print("\n1 Kategorie hinzufügen")
        print("2 Kategorie löschen")
        print("3 Kategorien anzeigen")
        print("4 Kategorie umbenennen")
        print("5 Zurück zum Hauptmenü")

        auswahl: str = input("Auswahl: ").strip()

        if auswahl == "1":
            name: str = input("Name der Kategorie: ")
            kategorie_hinzufügen(name, daten)

        elif auswahl == "2":
            name = kategorie_auswaehlen(daten)

            if name != "":
                kategorien_löschen(name, daten)

        elif auswahl == "3":
            if not daten["kategorien"]:
                print("Keine Kategorien vorhanden.")
            else:
                print("\nKategorien:")

                for kategorie in sorted(daten["kategorien"]):
                    print(kategorie)

        elif auswahl == "4":
            alter_name: str = kategorie_auswaehlen(daten)

            if alter_name != "":
                neuer_name: str = input("Neuer Name: ")
                kategorie_umbenennen(alter_name, neuer_name, daten)

        elif auswahl == "5":
            return

        else:
            print("Bitte eine Zahl von 1 bis 5 wählen.")




# Fügt eine neue Kategorie hinzu.
def kategorie_hinzufügen(name_kategorie: str, daten: dict) -> None:

    name_kategorie = name_kategorie.strip().upper()

    if name_kategorie == "":
        print("Der Kategoriename darf nicht leer sein.")
        return

    if name_kategorie in daten["kategorien"]:
        print("Kategorie besteht bereits.")
        return

    daten["kategorien"].add(name_kategorie)
    daten_speichern(daten)

    print("Kategorie wurde hinzugefügt.")

# Löscht eine Kategorie, sofern sie nicht verwendet wird.
def kategorien_löschen(name_kategorie_löschen: str, daten: dict) -> None:

    for art in (
        "einnahmen",
        "ausgaben",
        "wiederkehrende_einnahmen",
        "wiederkehrende_ausgaben"
    ):
        for eintrag in daten[art]:
            if eintrag["kategorie"] == name_kategorie_löschen:
                print("Kategorie wird verwendet und kann nicht gelöscht werden.")
                return

    for archiveintrag in daten["archiv"].values():
        for eintrag in archiveintrag["ausgaben"]:
            if eintrag["kategorie"] == name_kategorie_löschen:
                print("Kategorie wird im Archiv verwendet.")
                return

    if name_kategorie_löschen not in daten["kategorien"]:
        print("Kategorie wurde nicht gefunden.")
        return

    while True:
        bestätigung = input(
            "Definitiv löschen? (j/n): "
        ).strip().lower()

        if bestätigung == "j":
            daten["kategorien"].remove(name_kategorie_löschen)
            daten_speichern(daten)
            print("Kategorie wurde gelöscht.")
            return

        elif bestätigung == "n":
            print("Kategorie wurde nicht gelöscht.")
            return

        else:
            print("Bitte j oder n eingeben.")

# Benennt eine Kategorie und ihre zugehörigen Buchungen um.
def kategorie_umbenennen(
    alter_name: str,
    neuer_name: str,
    daten: dict
) -> None:

    neuer_name = neuer_name.strip().upper()

    if neuer_name == "":
        print("Der Kategoriename darf nicht leer sein.")
        return

    if alter_name not in daten["kategorien"]:
        print("Kategorie wurde nicht gefunden.")
        return

    if neuer_name in daten["kategorien"]:
        print("Kategorie existiert bereits.")
        return
    daten["kategorien"].remove(alter_name)
    daten["kategorien"].add(neuer_name)

    for art in (
        "einnahmen",
        "ausgaben",
        "wiederkehrende_einnahmen",
        "wiederkehrende_ausgaben"
    ):
        for eintrag in daten[art]:
            if eintrag["kategorie"] == alter_name:
                eintrag["kategorie"] = neuer_name

    # Historische Kategorien im Archiv bleiben erhalten.
    for archiveintrag in daten["archiv"].values():
        for eintrag in archiveintrag["ausgaben"]:
            daten["kategorien"].add(eintrag["kategorie"])

    daten_speichern(daten)

    print("Kategorie wurde umbenannt.")


