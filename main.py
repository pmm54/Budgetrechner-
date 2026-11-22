import story_02_Kategorien_verwalten

while True:
    print ("1:Ausgaben Erfassen", "2:Einnahmen erfassen","3:Budgetzeitraum festelgen","4:Suchen","5:Kategorien Verwalten",sep="\n")

    Menu_Choice = (input("Choose your next Step:"))

    if Menu_Choice == "1":
        print("Ausgaben erfassen")
    elif Menu_Choice == "2":
        print ("Einnahmen erfassen")
    elif Menu_Choice == "3":
        print ("Budgetzeitraum festlegen")
    elif Menu_Choice == "4":
        print ("Suchen")
    elif Menu_Choice == "5":
        story_02_Kategorien_verwalten.Hauptauswahl()
    else:
        print("\nUngültige Eingabe, bitte geben Sie eine Zahl zwischen 1-5 ein,\n")