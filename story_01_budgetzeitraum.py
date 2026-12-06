"""Story 1: Budgetzeitraum festlegen und anzeigen.

Enthält ausserdem die Eingabe- und Formatierungshilfen, die auch die
anderen Storys verwenden (Monat, Betrag, Geldanzeige).
"""

from datetime import datetime

from daten import daten_speichern

MAXIMALE_DAUER: int = 120  # Höchstens 10 Jahre
ERSTES_JAHR: int = 2000
LETZTES_JAHR: int = 2100
ABBRUCH_HINWEIS: str = "Enter ohne Eingabe = Abbrechen"


# Meldet, dass eine Eingabe abgebrochen wurde.
def abbruch_melden() -> None:
    """
    Zeigt an, dass abgebrochen wurde und nichts verändert ist.

    Returns:
        None: Kein Rückgabewert.
    """
    print("Abgebrochen. Es wurde nichts verändert.")


# Bereitet Geldbeträge für die Anzeige auf.
def geld_formatieren(rappen: int) -> str:
    """
    Wandelt einen Betrag in Rappen in den Text "CHF Franken.Rappen" um.

    Args:
        rappen (int): Geldbetrag in Rappen, darf negativ sein.

    Returns:
        str: Zum Beispiel "CHF 12.50" oder "CHF -3.05".
    """
    vorzeichen: str = ""
    if rappen < 0:
        vorzeichen = "-"
    franken: int = abs(rappen) // 100
    rest: int = abs(rappen) % 100
    return f"CHF {vorzeichen}{franken}.{rest:02d}"


# Prüft, ob ein Text nur aus Ziffern besteht.
def ist_nichtnegative_ganzzahl(text: str) -> bool:
    """
    Prüft, ob der Text eine ganze Zahl ab 0 ist, z. B. "0", "12" oder "007".

    Args:
        text (str): Zu prüfender Text.

    Returns:
        bool: True, wenn der Text nur aus den Ziffern 0 bis 9 besteht.
    """
    return text.isascii() and text.isdigit()


# Prüft, ob ein Text ein gültiger Monat im Format JJJJ-MM ist.
def ist_gueltiger_monat(text: str) -> bool:
    """
    Prüft einen Monat streng im Format JJJJ-MM.

    Gültig ist nur genau dieses Format mit vier Ziffern für das Jahr,
    einem Bindestrich und zwei Ziffern für den Monat, z. B. "2026-09".
    "2026-9", "26-09" oder "2026/09" sind ungültig.

    Args:
        text (str): Zu prüfender Text.

    Returns:
        bool: True, wenn der Text ein gültiger Monat im erlaubten Bereich ist.
    """
    try:
        datum: datetime = datetime.strptime(text, "%Y-%m")
    except ValueError:
        return False
    else:
        # Zurückformatieren muss genau die Eingabe ergeben, sonst war das
        # Format nicht exakt JJJJ-MM (z. B. "2026-9" ergäbe "2026-09").
        return datum.strftime("%Y-%m") == text and ERSTES_JAHR <= datum.year <= LETZTES_JAHR


# Fragt einen Monat ab, bis er gültig ist.
def monat_eingeben(aufforderung: str) -> str:
    """
    Fragt so lange nach einem Monat im Format JJJJ-MM, bis er gültig ist.

    Args:
        aufforderung (str): Text vor der Eingabe, z. B. "Startmonat".

    Returns:
        str: Monat im Format JJJJ-MM oder "" bei leerer Eingabe (Abbruch).
    """
    while True:
        eingabe: str = input(
            f"{aufforderung} (JJJJ-MM, z. B. 2026-09 | {ABBRUCH_HINWEIS}): "
        ).strip()
        if eingabe == "":
            abbruch_melden()
            return ""
        if ist_gueltiger_monat(eingabe):
            return eingabe
        print(
            f"„{eingabe}“ ist kein gültiger Monat. Bitte JJJJ-MM zwischen "
            f"{ERSTES_JAHR} und {LETZTES_JAHR} eingeben, zum Beispiel 2026-09."
        )


# Macht Monate vergleichbar, auch über den Jahreswechsel.
def monatsnummer_berechnen(monat: str) -> int:
    """
    Rechnet einen Monat in eine fortlaufende Nummer um.

    Dadurch folgt auf Dezember 2026 direkt Januar 2027 (Nummer + 1).

    Args:
        monat (str): Monat im Format JJJJ-MM.

    Returns:
        int: Jahr mal 12 plus Monat minus 1.
    """
    datum: datetime = datetime.strptime(monat, "%Y-%m")
    return datum.year * 12 + datum.month - 1


# Macht aus einer Monatsnummer wieder einen Monat.
def monat_aus_monatsnummer(nummer: int) -> str:
    """
    Rechnet eine fortlaufende Monatsnummer zurück in einen Monat.

    Args:
        nummer (int): Fortlaufende Monatsnummer.

    Returns:
        str: Monat im Format JJJJ-MM.
    """
    jahr: int = nummer // 12
    monat_im_jahr: int = nummer % 12 + 1
    return f"{jahr:04d}-{monat_im_jahr:02d}"


# Wandelt einen CHF-Text in Rappen um.
def text_in_rappen_umwandeln(text: str) -> int:
    """
    Wandelt einen Betrag wie "12", "12.5" oder "12,50" in Rappen um.

    Es wird ganzzahlig gerechnet, damit keine Rundungsfehler entstehen.

    Args:
        text (str): Eingegebener Betrag in CHF.

    Returns:
        int: Betrag in Rappen oder -1, wenn der Text ungültig ist.
    """
    teile: list[str] = text.replace(",", ".").split(".")
    franken: str = teile[0]
    if len(teile) > 2 or not ist_nichtnegative_ganzzahl(franken):
        return -1
    if len(franken) > 12:
        return -1

    rappen: str = "00"
    if len(teile) == 2:
        rappen = teile[1]
        if not ist_nichtnegative_ganzzahl(rappen) or len(rappen) > 2:
            return -1
        rappen = rappen.ljust(2, "0")  # "5" wird zu "50"

    return int(franken) * 100 + int(rappen)


# Fragt einen Geldbetrag ab, bis er gültig ist.
def betrag_eingeben(aufforderung: str) -> int:
    """
    Fragt so lange nach einem Betrag in CHF, bis er gültig ist.

    Args:
        aufforderung (str): Text vor der Eingabe, z. B. "Gesamtbudget".

    Returns:
        int: Betrag in Rappen oder -1 bei leerer Eingabe (Abbruch).
    """
    while True:
        eingabe: str = input(
            f"{aufforderung} in CHF (z. B. 45.50 | {ABBRUCH_HINWEIS}): "
        ).strip()
        if eingabe == "":
            abbruch_melden()
            return -1
        betrag: int = text_in_rappen_umwandeln(eingabe)
        if betrag >= 0:
            return betrag
        print(
            f"„{eingabe}“ ist kein gültiger Betrag. Bitte eine Zahl mit "
            "höchstens zwei Nachkommastellen eingeben, zum Beispiel 2400.00."
        )


# Fragt die Anzahl Monate ab, bis sie gültig ist.
def dauer_eingeben() -> int:
    """
    Fragt so lange nach der Anzahl Monate, bis eine Zahl von 1 bis 120 kommt.

    Returns:
        int: Anzahl Monate oder 0 bei leerer Eingabe (Abbruch).
    """
    while True:
        eingabe: str = input(
            f"Wie viele Monate soll das Budget dauern? "
            f"(1 bis {MAXIMALE_DAUER} | {ABBRUCH_HINWEIS}): "
        ).strip()
        if eingabe == "":
            abbruch_melden()
            return 0
        if (
            ist_nichtnegative_ganzzahl(eingabe)
            and len(eingabe) <= 12
            and 1 <= int(eingabe) <= MAXIMALE_DAUER
        ):
            return int(eingabe)
        print(
            f"„{eingabe}“ ist keine gültige Anzahl. "
            f"Bitte eine ganze Zahl von 1 bis {MAXIMALE_DAUER} eingeben."
        )


# Fragt eine Ja/Nein-Bestätigung ab.
def bestaetigung_abfragen(frage: str) -> bool:
    """
    Fragt so lange nach j oder n, bis eine dieser Antworten kommt.

    Args:
        frage (str): Frage an den Benutzer, z. B. "Budget speichern?".

    Returns:
        bool: True bei j (ja), False bei n (nein).
    """
    while True:
        antwort: str = input(f"{frage} (j = ja / n = nein): ").strip().lower()
        if antwort == "j":
            return True
        if antwort == "n":
            return False
        print(f"„{antwort}“ ist keine gültige Antwort. Bitte j oder n eingeben.")


# Berechnet den letzten Monat des Budgetzeitraums.
def endmonat_berechnen(budget: dict) -> str:
    """
    Berechnet aus Startmonat und Dauer den letzten Monat des Zeitraums.

    Args:
        budget (dict): Budget mit "start" und "dauer".

    Returns:
        str: Endmonat im Format JJJJ-MM.
    """
    ende: int = monatsnummer_berechnen(budget["start"]) + budget["dauer"] - 1
    return monat_aus_monatsnummer(ende)


# Erfasst den Budgetzeitraum.
def budget_erfassen(daten: dict) -> None:
    """
    Fragt Startmonat, Dauer und Gesamtbudget ab und speichert das Budget.

    Ein bestehendes Budget wird zuerst angezeigt. Vor dem Speichern sieht
    der Benutzer alle Eingaben und muss bestätigen. Bei leerer Eingabe wird
    abgebrochen und nichts gespeichert.

    Args:
        daten (dict): Gemeinsame Programmdaten.

    Returns:
        None: Kein Rückgabewert.
    """
    print("\n--- Budgetzeitraum festlegen ---")
    if daten["budget"]:
        print("Aktuelles Budget (wird beim Speichern ersetzt):")
        budget_anzeigen(daten["budget"])
        print()
    print("Das Gesamtbudget gilt für den ganzen Zeitraum und wird")
    print("gleichmässig auf die Monate verteilt.")
    print(f"Hinweis: {ABBRUCH_HINWEIS}. Dann wird nichts verändert.")

    start: str = monat_eingeben("Startmonat")
    if start == "":
        return
    dauer: int = dauer_eingeben()
    if dauer == 0:
        return
    betrag: int = betrag_eingeben(f"Gesamtbudget für alle {dauer} Monate")
    if betrag < 0:
        return

    neues_budget: dict = {"start": start, "dauer": dauer, "betrag": betrag}
    print("\nIhre Eingaben:")
    budget_anzeigen(neues_budget)
    if not bestaetigung_abfragen("Budget speichern?"):
        print("Nicht gespeichert. Das bisherige Budget bleibt unverändert.")
        return

    daten["budget"] = neues_budget
    daten_speichern(daten)
    print("Budgetzeitraum gespeichert.")


# Zeigt das erfasste Budget an.
def budget_anzeigen(budget: dict) -> None:
    """
    Zeigt Startmonat, Endmonat, Dauer, Gesamtbudget und Budget pro Monat an.

    Geht das Budget nicht genau auf, erhalten die ersten Monate je einen
    Rappen mehr. Darum steht dann "ca." vor dem Monatsbetrag.

    Args:
        budget (dict): Budget mit Startmonat, Dauer und Betrag in Rappen.

    Returns:
        None: Kein Rückgabewert.
    """
    if not budget:
        print("Es wurde noch kein Budget erfasst.")
        return
    print(f"  Startmonat:    {budget['start']}")
    print(f"  Endmonat:      {endmonat_berechnen(budget)}")
    print(f"  Anzahl Monate: {budget['dauer']}")
    print(f"  Gesamtbudget:  {geld_formatieren(budget['betrag'])}")
    pro_monat: int = budget["betrag"] // budget["dauer"]
    ungefaehr: str = ""
    if budget["betrag"] % budget["dauer"] != 0:
        ungefaehr = "ca. "
    print(f"  Pro Monat:     {ungefaehr}{geld_formatieren(pro_monat)}")
