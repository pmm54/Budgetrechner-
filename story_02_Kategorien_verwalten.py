kategorien_set = set()
# Dies ist die Grundfuntkion mit der Menüauswahl

def Hauptauswahl():
    while True:
                print("\n1: Kategorie hinzufügen","2: Kategorie löschen","3: Kategorien anzeigen","4: Zurück zum Hauptmenü",sep="\n")
                menu_choice_kategorien = (input("\nWählen Sie einen der Schritte zwischen 1-3:"))
                if menu_choice_kategorien == "1":
                    kategorie_input_hinzufügen = (input("\nGeben Sie den Namen der Kategorie ein, welche Sie hinzufügen möchten:")).upper()
                    kategorie_hinzufügen(kategorie_input_hinzufügen)
                elif menu_choice_kategorien == "2":
                    kategorie_input_löschen = (input("\nGeben Sie den Namen der Kategorie ein, welche Sie löschen möchten:")).upper()
                    kategorien_löschen(kategorie_input_löschen)
                elif menu_choice_kategorien =="3":
                    if len(kategorien_set) == 0:
                        print("\nKeine Kategorien vorhaden")
                    else:
                        print("\nKategorien\n")
                        for kategorie in kategorien_set:
                            print(kategorie)
                elif menu_choice_kategorien == "4":
                    break




#Diese Definition wird verwendet um eine Kategorie hinzuzufügen

def kategorie_hinzufügen(name_kategorie):
    if name_kategorie in kategorien_set:
        print("\nKategorie " + name_kategorie + " besteht bereits")
    else:
        kategorien_set.add(name_kategorie)
        print ("\nKategorie " + name_kategorie + " wurde hinzugefügt")

#Diese Funktion wird verwedent um Kategorien zu löschen

def kategorien_löschen(name_kategorie_löschen):
    while True:
        if name_kategorie_löschen in kategorien_set:
            bestätigung_löschen = (input("Definitiv löschen? Ja oder Nein ?")).upper()
            if bestätigung_löschen == "JA":
                kategorien_set.remove(name_kategorie_löschen)
                print("\nKategorie wurde gelöscht")
                break
            elif bestätigung_löschen == "NEIN":
                print("\nKategorie wurde nicht gelöscht")
                break
            else:
                print("\nBitte antworten Sie mit Ja oder Nein\n")
                continue
        else:
            print("\nKategorie wurde nicht gefunden")
            break
                



