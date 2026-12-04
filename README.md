# Budgetrechner

## Kurzbeschreibung

Der Budgetrechner ist eine lokale Kommandozeilenanwendung zur Planung eines Budgetzeitraums und zur Verwaltung monatlicher Einnahmen und Ausgaben. Er zeigt Ausgaben nach Kategorien, berechnet das verfügbare Monatsbudget und bewahrt vergangene Monatsstände in einem Archiv auf.

Das Projekt entsteht als Gruppenarbeit im Modul **Grundlagen Programmieren** im **BSc Wirtschaftsinformatik an der FHNW**. Die Umsetzung verwendet Python und eine einfache TXT-Datei zur Speicherung.

**Projektstand:** Die Storys 1, 3, 5, 6, 7 und 9 sind umgesetzt. Die Storys 2 und 4 sind teilweise umgesetzt. Für Story 8 besteht im Menü ein Platzhalter. Die Einschränkungen sind am Ende dieser README beschrieben.

## Analyse

### Problemstellung

Ohne eine gemeinsame Übersicht müssen Einnahmen, Ausgaben und verfügbare Beträge separat zusammengestellt werden. Dadurch ist schwerer erkennbar, wie viel in einem Monat ausgegeben wurde, welche Kategorien den Betrag ausmachen und ob die Ausgaben die Einnahmen übersteigen. Frühere Monatsstände sollen auch nach dem Beenden des Programms verfügbar bleiben.

### Szenario

Ein Benutzer legt einen Startmonat, die Anzahl Monate und einen Gesamtbudgetbetrag fest. Anschliessend erfasst er Einnahmen und Ausgaben mit Buchungsmonat, Kategorie und Betrag. Er kann vorhandene Buchungen bearbeiten oder löschen, die Ausgaben eines Monats ansehen und die Differenz zwischen Einnahmen und Ausgaben berechnen lassen. Ein vergangener Monat mit Budget und Ausgaben kann archiviert und später wieder geöffnet werden.

### Benutzerrollen

Es gibt eine fachliche Rolle: den **Benutzer**, der seine lokalen Budgetdaten verwaltet. Es bestehen keine getrennten Benutzerkonten, Anmeldungen oder Berechtigungsstufen.

## Hauptfunktionen

- Budgetzeitraum mit Startmonat, positiver Anzahl Monate und Gesamtbetrag festlegen und anzeigen.
- Kategorien hinzufügen, anzeigen und nach Bestätigung löschen.
- Einmalige Einnahmen und Ausgaben mit Monat, Kategorie und Betrag erfassen, bearbeiten und löschen.
- Monatliche Regeln für wiederkehrende Einnahmen und Ausgaben hinterlegen.
- Verfügbares Monatsbudget aus den tatsächlich erfassten Einnahmen und Ausgaben berechnen.
- Bei höheren Ausgaben eine Warnung mit dem Fehlbetrag anzeigen.
- Monatsausgaben insgesamt und pro Kategorie anzeigen; ohne Buchungen beträgt die Summe CHF 0.00.
- Vergangene Monatsbudgets und zugehörige Ausgaben archivieren und wieder aufrufen.
- Budget, Buchungen, Zahlungsregeln und Archiv in einer TXT-Datei speichern und laden.

## User Stories

Die Nummern entsprechen dem gemeinsamen User-Story-Dokument und sind nicht mit den Menünummern gleichzusetzen.

| Nr. | User Story | Tatsächlicher Funktionsumfang | Stand |
|---|---|---|---|
| 1 | Budgetzeitraum festlegen | Startmonat, positive Dauer und Gesamtbetrag prüfen und speichern; Start, Ende und Betrag anzeigen. | Umgesetzt |
| 2 | Kategorien erstellen und verwalten | Kategorien hinzufügen, auflisten und mit Bestätigung löschen. Umbenennen und Schutz verwendeter Kategorien fehlen. | Teilweise umgesetzt |
| 3 | Einnahmen und Ausgaben erfassen und verwalten | Einmalige Buchungen mit Monat, Kategorie und Betrag speichern, bearbeiten und löschen. Berechnungen verwenden die aktuellen Einträge. | Umgesetzt |
| 4 | Wiederkehrende Zahlungen erfassen | Monatliche Einnahmen- und Ausgabenregeln mit Startmonat, Betrag, Kategorie, nächster Fälligkeit und Aktivstatus speichern. Automatische Buchungen und Deaktivierung fehlen. | Teilweise umgesetzt |
| 5 | Verfügbares Budget berechnen | Monatliche Einnahmen und Ausgaben summieren und deren Differenz anzeigen. | Umgesetzt |
| 6 | Warnung bei Budgetüberschreitung | Bei negativem Restbudget warnen und den Fehlbetrag anzeigen; sonst keine Warnung ausgeben. | Umgesetzt |
| 7 | Monatsübersicht anzeigen | Ausgaben des ausgewählten Monats insgesamt und nach Kategorie zusammenfassen. | Umgesetzt |
| 8 | Suchen und Filtern | Menüpunkt 9 zeigt lediglich eine Meldung zur noch nicht verfügbaren Suche. | Platzhalter |
| 9 | Vergangene Monate archivieren | Monatsbudget und Ausgaben als festen Stand speichern und nach einem Neustart wieder anzeigen. | Umgesetzt |

## Projektstruktur

Die Python-Dateien liegen gemeinsam im Projektordner:

```text
Budgetrechner-/
├── main.py
├── menu.py
├── daten.py
├── story_01_budgetzeitraum.py
├── story_02_Kategorien_verwalten.py
├── story_03_transaktionen.py
├── story_04_wiederkehrende_Zahlungen.py
├── story_05_06_budgetberechnung.py
├── story_07_monatsuebersicht.py
├── story_09_archiv.py
├── testdaten/
│   ├── demo_budgetdaten.txt
│   └── fehlerhafte_budgetdaten.txt
├── README.md
├── LICENSE
└── .gitignore
```

Die lokale Datei `budgetdaten.txt` liegt nach dem Speichern neben `daten.py` und ist durch `.gitignore` ausgeschlossen. Die mit den Projektdateien bereitgestellte `budgetdaten_test.json` enthält frühere Testdaten; die aktuelle Anwendung liest und schreibt diese JSON-Datei nicht. Im Ordner `testdaten/` liegen vorbereitete Daten für Tests und die Präsentation (siehe [Demo-Daten](#demo-daten)). Eine eigene Story-8-Datei ist derzeit nicht vorhanden.

## Architektur

Die Anwendung besteht aus Funktionen in einzelnen Modulen. `main.py` dient als Einstiegspunkt und zeigt die Begrüssung an. Die Menüsteuerung in `menu.py` lädt die Daten einmal und übergibt dieselbe Datenstruktur an die vorhandenen Story-Funktionen.

| Datei | Aufgabe, Verantwortung und Zusammenarbeit |
|---|---|
| `main.py` | Zeigt mit `begruessung_anzeigen()` eine Begrüssung mit `#`-Rahmen und ruft danach `anwendung_starten()` aus `menu.py` auf. Beim Import wird das Programm nicht automatisch gestartet. |
| `menu.py` | `hauptmenue_anzeigen()` gibt die Menüpunkte aus, `anwendung_starten()` verarbeitet die Auswahl und ruft die Story-Funktionen auf. `zahlungen_nachbuchen()` bucht vor jeder Auswahl alle bis heute fälligen wiederkehrenden Zahlungen, auch wenn Monate übersprungen wurden. Zukünftige Monate werden nicht im Voraus gebucht. |
| `daten.py` | Bestimmt den Pfad von `budgetdaten.txt`. `daten_laden()` öffnet die Datei mit `try`/`except`/`else`: Fehlt sie, startet das Programm mit leeren Daten; sonst liest `zeile_einlesen()` jede Zeile ein, ungültige Zeilen werden mit einer Warnung übersprungen. `daten_speichern()` erstellt zuerst alle Zeilen mit `zeilen_erstellen()` und schreibt sie erst danach in die Datei. |
| `story_01_budgetzeitraum.py` | Erfasst und zeigt Budgetzeiträume. Enthält die wiederverwendeten Hilfen zur Geldformatierung, Ganzzahlprüfung, Monatsprüfung, Monatsarithmetik und Betragseingabe. Verwendet `datetime`, `date` und die Speicherung aus `daten.py`. |
| `story_02_Kategorien_verwalten.py` | Stellt das Kategorien-Untermenü `Hauptauswahl()` bereit. Verwaltet Kategorien in einem modulweiten Set. Diese Kategorieverwaltung ist nicht an die gespeicherten Transaktionen angebunden. |
| `story_03_transaktionen.py` | Stellt das Buchungs-Untermenü sowie Eingabe, Auswahl, Hinzufügen, Bearbeiten und Löschen bereit. Nutzt Hilfen aus Story 1 und speichert über `daten.py`. Ruft zur Erfassung wiederkehrender Regeln Story 4 auf. |
| `story_04_wiederkehrende_Zahlungen.py` | Erfasst und speichert monatliche Einnahmen- und Ausgabenregeln. Verwendet Monats- und Betragseingabe aus Story 1 und wird durch die Buchungsverwaltung aufgerufen. |
| `story_05_06_budgetberechnung.py` | Summiert die tatsächlichen Buchungen eines Monats, zeigt Einnahmen minus Ausgaben und ruft bei einem negativen Ergebnis die Warnfunktion auf. Beide Storys sind in getrennten Funktionen derselben Datei umgesetzt. |
| `story_07_monatsuebersicht.py` | `monatsuebersicht_anzeigen()` filtert die Ausgaben eines Monats, `summen_pro_kategorie_berechnen()` fasst sie pro Kategorie zusammen und `ausgaben_anzeigen()` gibt Gesamt- und Kategoriesummen aus. Die Ausgabenanzeige wird auch vom Archiv verwendet. |
| `story_09_archiv.py` | `ist_vergangener_monat()` prüft mit `date`, ob ein Monat vorbei ist, `monatsbudget_berechnen()` berechnet den Budgetanteil eines Monats und `monat_archivieren()` kopiert dessen Ausgaben ins Archiv. `archiv_anzeigen()` zeigt einen archivierten Monat wieder an. Verwendet Hilfen aus Story 1, die Ausgabenfunktionen aus Story 7 und die TXT-Speicherung. |
| `README.md` | Dokumentiert Zweck, Nutzung, Struktur, Umsetzung und Einschränkungen des Projekts. |
| `LICENSE` | Enthält die MIT-Lizenz mit dem im Projekt angegebenen Copyright-Hinweis. |
| `.gitignore` | Schliesst `budgetdaten.txt`, `budgetdaten_backup.txt`, Python-Zwischendateien und `.DS_Store` aus. |

### Budgetplanung und Budgetberechnung

Der in Story 1 erfasste Gesamtbudgetbetrag dient der Zeitraumplanung und der Aufteilung für das Archiv. Story 5 berechnet hingegen ausdrücklich **Einnahmen minus Ausgaben des gewählten Monats**. Der geplante Gesamtbetrag wird dabei nicht zusätzlich zu den Einnahmen addiert.

## Technologien

| Technologie | Verwendung |
|---|---|
| Python | Konsoleneingaben, Funktionen, Entscheidungen, Schleifen und Berechnungen. |
| Python-Standardbibliothek `datetime` | Monatsvalidierung, Datumsdarstellung und Prüfung vergangener Monate. |
| Python-Standardbibliothek `pathlib` | Speicherpfad relativ zur Datei `daten.py`. |
| TXT mit UTF-8 | Lokale Datenhaltung über die eingebauten Dateioperationen. |
| Listen, Dictionaries und Sets | Buchungslisten, Budget- und Archivdaten sowie Kategorien. |
| Git und GitHub | Versionsverwaltung und Zusammenarbeit im Projektteam. |

Die Anwendung benötigt keine externen Python-Pakete.

## Datenhaltung

### Gemeinsame Programmdaten

| Schlüssel | Inhalt |
|---|---|
| `budget` | Startmonat, Dauer in Monaten und Gesamtbudgetbetrag. |
| `einnahmen` | Einmalige Einnahmen mit Monat, Kategorie und Betrag. |
| `ausgaben` | Einmalige Ausgaben mit Monat, Kategorie und Betrag. |
| `wiederkehrende_einnahmen` | Einnahmenregeln mit Intervall, nächster Fälligkeit und Aktivstatus. |
| `wiederkehrende_ausgaben` | Ausgabenregeln mit Intervall, nächster Fälligkeit und Aktivstatus. |
| `archiv` | Gespeicherte Monatsbudgets und Kopien der zugehörigen Ausgaben. |

Beträge werden als **ganze Rappen** gespeichert und verarbeitet. `10000` entspricht CHF 100.00. Monate verwenden das Format `JJJJ-MM`. Bei der Betragseingabe sind Punkt oder Komma und höchstens zwei Nachkommastellen zulässig.

### Eingabeprüfung

Monat, Anzahl Monate und Betrag werden in einer `while`-Schleife abgefragt. Bei einer ungültigen Eingabe nennt die Fehlermeldung die falsche Eingabe, und nur diese eine Frage wird wiederholt; bereits gültige Eingaben bleiben erhalten. Jede Eingabezeile zeigt den Hinweis „Enter ohne Eingabe = Abbrechen“. Eine leere Eingabe bricht ab und meldet „Abgebrochen. Es wurde nichts gespeichert.“

Beim Festlegen des Budgetzeitraums (Menü 1) wird ein bereits vorhandenes Budget zuerst angezeigt. Vor der Eingabe wird erklärt, dass das Gesamtbudget für den ganzen Zeitraum gilt und gleichmässig verteilt wird. Nach allen Eingaben folgt eine Zusammenfassung mit Start, Ende, Anzahl Monaten, Gesamtbudget und Budget pro Monat. Gespeichert wird erst nach der Bestätigung mit `j`; mit `n` bleibt das bisherige Budget unverändert.

| Eingabe | Gültig | Beispiel ungültig |
|---|---|---|
| Monat | genau `JJJJ-MM` mit Jahr 2000 bis 2100, geprüft mit `datetime.strptime` | `2026-13`, `2026-9`, `26-09`, `2026/09`, `--------`, `1999-12` |
| Anzahl Monate | ganze Zahl von 1 bis 120 | `0`, `-3`, `zwei`, `121` |
| Betrag | Zahl ab 0 mit höchstens zwei Nachkommastellen | `12.345`, `1,2,3`, `abc` |


### Speicherdatei

Das Programm schreibt die Daten in **`budgetdaten.txt`** neben `daten.py`. Jede Zeile beginnt mit einem Datensatztyp; `|` trennt die Felder:

| Datensatztyp | Gespeicherte Felder nach dem Typ |
|---|---|
| `BUDGET` | Startmonat, Dauer, Gesamtbetrag in Rappen. |
| `EINNAHME` / `AUSGABE` | Monat, Betrag in Rappen, Kategorie. |
| `WIEDERKEHRENDE_EINNAHMEN` / `WIEDERKEHRENDE_AUSGABEN` | Startmonat, Betrag, Kategorie, Intervall, nächste Fälligkeit, Aktivstatus. |
| `ARCHIV` | Archivmonat und Monatsbudget in Rappen. |
| `ARCHIVAUSGABE` | Archivmonat, Betrag in Rappen und Kategorie. |

Beim Start werden vorhandene Daten geladen. Ohne Speicherdatei fragt die Anwendung, ob die Demo-Daten geladen werden sollen; mit `n` beginnt sie mit leeren Daten. Ungültige Zeilen, zum Beispiel ein Betrag aus Buchstaben oder ein unbekannter Datensatztyp, werden mit einer Warnung übersprungen. Weil sie beim nächsten Speichern wegfallen, wird die Originaldatei dann zuerst als `budgetdaten_backup.txt` gesichert. Beim Speichern werden zuerst alle Zeilen erstellt und erst danach geschrieben; tritt vorher ein Fehler auf, bleibt die bisherige Datei unverändert. Änderungen an Budget, Buchungen, Zahlungsregeln und Archiv werden durch die jeweiligen Story-Funktionen gespeichert. Kategorien aus der separaten Kategorieverwaltung werden nicht gespeichert.

### Archivierung

Ein Monat kann archiviert werden, wenn er vergangen ist, innerhalb des Budgetzeitraums liegt, mindestens eine Ausgabe enthält und noch nicht archiviert wurde. Das Gesamtbudget wird gleichmässig in Rappen auf die Monate verteilt; verbleibende Rappen erhalten die ersten Monate des Zeitraums.

Vor dem Archivieren erklärt das Programm, was archiviert wird und welche Monate möglich sind. Danach werden Monatsbudget und Ausgaben angezeigt, und erst nach der Bestätigung mit `j` wird archiviert, weil ein Archivstand nicht mehr geändert werden kann. Beim Anzeigen des Archivs (Menü 8) wird bei einem nicht archivierten Monat erneut gefragt.

Das Archiv enthält das Monatsbudget und eine Kopie der Ausgaben. Spätere Änderungen an den laufenden Buchungen verändern diese Kopie nicht. Einnahmen und wiederkehrende Regeln werden nicht in den Monatsstand kopiert.

## Programmstart

Voraussetzung ist eine installierte Python-3-Umgebung. Die verwendeten Unterrichtsunterlagen sehen **Python 3.12 oder neuer** vor.

1. Das Terminal im Projektordner öffnen, in dem `main.py` und `menu.py` liegen.
2. Das Programm starten:

   **macOS / Linux:**

   ```bash
   python3 main.py
   ```

   **Windows mit Python-Launcher:**

   ```powershell
   py main.py
   ```

3. Die gewünschte Menünummer eingeben und mit Enter bestätigen.

### Demo-Daten

Für Tests und die Präsentation liegen im Ordner `testdaten/` vorbereitete Dateien.

**Beim ersten Start** (es gibt noch keine `budgetdaten.txt`) fragt das Programm:

```text
Noch keine gespeicherten Daten gefunden.
Demo-Daten mit Beispielbudget laden? (j = ja / n = nein):
```

Mit `j` wird `testdaten/demo_budgetdaten.txt` als `budgetdaten.txt` kopiert und alle Funktionen sind sofort vorführbar; mit `n` startet das Programm leer. Gibt es bereits eine `budgetdaten.txt`, erscheint die Frage nicht.

Eine Testdatei lässt sich auch jederzeit manuell laden, indem sie als `budgetdaten.txt` kopiert wird (eine vorhandene `budgetdaten.txt` wird dabei überschrieben):

```bash
cp testdaten/demo_budgetdaten.txt budgetdaten.txt
```

| Datei | Inhalt | Damit zeigen |
|---|---|---|
| `demo_budgetdaten.txt` | Budget ab 2026-09 über 12 Monate (CHF 24000), Lohn und Ausgaben von September bis Dezember 2026, eine aktive Miete und ein deaktiviertes Streaming-Abo als wiederkehrende Zahlungen, September bereits archiviert. | Budget anzeigen (Menü 2), Monatsübersicht 2026-11 (Menü 6), Warnung bei Überschreitung im 2026-11 (Menü 5), Archiv 2026-09 anzeigen (Menü 8), 2026-10 archivieren (Menü 7), Suche nach „Miete“ oder „abo“ (Menü 9). |
| `fehlerhafte_budgetdaten.txt` | Gültige Zeilen und vier absichtlich ungültige Zeilen. | Beim Start erscheinen Warnungen für die ungültigen Zeilen, die gültigen Daten werden trotzdem geladen. |


### Hauptmenü

| Auswahl | Aktion |
|---|---|
| 1 | Budgetzeitraum festlegen. |
| 2 | Budgetzeitraum anzeigen. |
| 3 | Kategorien verwalten. |
| 4 | Einmalige und wiederkehrende Buchungen verwalten. |
| 5 | Verfügbares Budget eines Monats (Einnahmen minus Ausgaben); eine Überschreitung wird mit angezeigt. |
| 6 | Monatsübersicht (Ausgaben pro Kategorie); ohne Ausgaben erscheint ein Hinweis und CHF 0.00. |
| 7 | Vergangenen Monat archivieren. |
| 8 | Archiv anzeigen. |
| 9 | Platzhalter für Suchen und Filtern. |
| 0 | Anwendung beenden. |

Im Buchungs-Untermenü stehen Hinzufügen, Bearbeiten und Löschen sowie `0` zur Rückkehr zur Verfügung. Danach wird die Buchungsart ausgewählt. Zum Hinterlegen einer wiederkehrenden Regel wird **Hinzufügen** und anschliessend die entsprechende wiederkehrende Buchungsart gewählt.

Das Kategorien-Untermenü verwendet **4** zur Rückkehr ins Hauptmenü. Mit **Ctrl+C** wird das Programm ohne Fehlermeldung beendet; alle Änderungen sind dann bereits gespeichert. Solange noch kein Budget erfasst ist, zeigt das Hauptmenü einen Tipp, mit Menüpunkt 1 zu beginnen.

## Teamaufteilung

Die Zuordnung entspricht dem gemeinsamen User-Story-Dokument:

| Teammitglied | Zugeordnete User Stories |
|---|---|
| Valdet Saiti | 1 Budgetzeitraum, 7 Monatsübersicht, 9 Archivierung sowie Programmstart (`main.py`), Hauptmenü (`menu.py`) und Datenspeicherung (`daten.py`). |
| Patrick Müllhaupt | 2 Kategorien, 4 Wiederkehrende Zahlungen, 8 Suchen und Filtern. |
| Urs Mettler | 3 Transaktionen, 5 Budgetberechnung, 6 Budgetwarnung. |

## Bekannte Einschränkungen

- **Suche:** Menüpunkt 9 ist ein Platzhalter. Kategorie-, Zeitraum- und Textsuche gemäss Story 8 sind nicht implementiert.
- **Kategorien:** Umbenennen und der Löschschutz für bereits verwendete Kategorien fehlen. Das Kategorie-Set wird nicht gespeichert. Buchungen verwenden frei eingegebene Kategorien und prüfen diese nicht gegen das Set.
- **Wiederkehrende Zahlungen:** Es wird nur das Intervall `monatlich` akzeptiert. Zahlungen werden erst gebucht, wenn ihr Monat erreicht ist; eine Übersicht für einen zukünftigen Monat enthält sie deshalb noch nicht.
- **Bearbeiten wiederkehrender Regeln:** Das gemeinsame Bearbeiten verwendet die Eingabe einer gewöhnlichen Buchung. Dadurch fehlen anschliessend Regelfelder wie `intervall`, und das Speichern bricht mit einem `KeyError` ab. Die gespeicherte Datei bleibt dabei unverändert, die Änderung geht aber verloren.
- **TXT-Format:** Beschädigte oder manuell ungültig bearbeitete Speicherdateien werden nicht mit einer eigenen Fehlerbehandlung abgefangen.
- **Archiv:** Archivstände lassen sich über die vorhandene Bedienung weder bearbeiten noch erneut überschreiben. Leere Monate sowie aktuelle und zukünftige Monate können nicht archiviert werden.

## Fazit

Der Budgetrechner verbindet Budgetplanung, Buchungsverwaltung, monatliche Auswertung und dauerhafte Archivierung in einer modularen Python-Konsolenanwendung. Die Umsetzung zeigt Benutzereingaben, Datenvalidierung, strukturierte Daten und TXT-Dateiverarbeitung. Kategorieverwaltung und wiederkehrende Zahlungen sind teilweise umgesetzt; die Suche ist als Platzhalter sichtbar. Diese Abgrenzung beschreibt den tatsächlichen Projektstand.
