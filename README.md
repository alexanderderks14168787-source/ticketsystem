# Mini-Ticketsystem

Projektarbeit Python «Mein erstes interaktives Programm»

| | |
|---|---|
| Namen | Alexander Derks, Andrin Ziegler |
| Klasse | 5IP26b, Modul 319 |
| Gewählte Komplexitätsstufe | **6** |

Ein kleines Ticketsystem für die Konsole, wie ein IT-Support es braucht: Tickets erfassen,
Status und Priorität ändern, filtern und eine Statistik anzeigen. Die Tickets werden lokal
in einer JSON-Datei gespeichert. Es braucht nur Python, keine Zusatzpakete.

## Voraussetzungen

- Python 3.8 oder neuer (`python --version`)
- Sonst nichts: nur Standardbibliothek, kein `pip install`, kein Internet

## Starten

Im Projektordner (dort, wo dieses README liegt):

```powershell
python src/main.py
```

Unter Windows geht auch ein Doppelklick auf `start.bat`.
Beim ersten Start sind 3 Beispiel-Tickets geladen. Jede Änderung wird in `data/tickets.json`
gespeichert und beim nächsten Start wieder geladen.

## Tests ausführen

Im Projektordner:

```powershell
python -m unittest discover -s tests -v
```

## Projekt herunterladen (ohne Git)

Auf GitHub: **Code → Download ZIP**, entpacken, im entpackten Ordner wie oben starten.

## Wo finde ich was? (für die Bewertung)

| Kriterium | Wo im Repo |
|---|---|
| Teil 1: Abgegebenes Konzept (Word) | [docs/Projekt01_Planung_Konzept_Gruppe2.docx](docs/Projekt01_Planung_Konzept_Gruppe2.docx) |
| Teil 1: Idee, Ziel, Komplexitätsstufe | [docs/teil1-konzept.md](docs/teil1-konzept.md) |
| Teil 1: Ablaufplan Hauptmenü | [docs/ablaufplan.png](docs/ablaufplan.png) |
| Teil 1: Detaildiagramm "Status ändern" | [docs/detail-status-aendern.png](docs/detail-status-aendern.png) |
| Teil 1: Kontrollstrukturen und Funktionen erklärt | [docs/teil1-konzept.md](docs/teil1-konzept.md#kontrollstrukturen-und-funktionen) |
| Teil 2: Entwicklungsprozess (Versionen, Änderungen) | Commit-Historie |
| Teil 2: Tests | [tests/test_tickets.py](tests/test_tickets.py) |
| Teil 2: Eigenständige Problemlösung | [docs/devlog.md](docs/devlog.md) (Problem und Lösung pro Lektion) |
| Teil 2: Reflexion während der Arbeit | [docs/devlog.md](docs/devlog.md) |
| Teil 2: Programmcode | [src/main.py](src/main.py) (Menü), [src/tickets.py](src/tickets.py) (Logik) |
| Teil 2: Programmaufbau, alle Funktionen kurz erklärt | [Abschnitt Programmaufbau](#programmaufbau) |
| Screenshots vom laufenden Programm | [Abschnitt Screenshots](#screenshots), Bilder in [docs/screenshots/](docs/screenshots/) |

## Screenshots

**Ticketliste** (Menü 1): alle Tickets mit Status, Priorität, Datum und Titel.

![Ticketliste](docs/screenshots/01-ticketliste.png)

**Statuswechsel nicht erlaubt** (Menü 3): Ticket 2 steht auf "Warten" und darf nicht direkt auf "Geschlossen". Das Programm zeigt, welche Wechsel erlaubt sind.

![Status nicht erlaubt](docs/screenshots/02-status-nicht-erlaubt.png)

**Statistik** (Menü 6): total, offen, erledigt, pro Priorität und Durchschnittsalter der offenen Tickets.

![Statistik](docs/screenshots/03-statistik.png)

## Programmaufbau

Das Programm ist in zwei Dateien aufgeteilt: `src/main.py` macht alles, was mit dem Benutzer
zu tun hat (Menü, Eingaben, Ausgaben). `src/tickets.py` enthält die Logik und gibt nur Werte
zurück, ohne etwas abzufragen oder auszugeben. So lässt sich die Logik mit Tests prüfen.

### Ablauf beim Start

1. `main()` lädt die Tickets aus `data/tickets.json`. Gibt es die Datei noch nicht, nimmt es `beispiel_tickets()`.
2. Eine `while`-Schleife zeigt mit `zeige_menue()` das Menü und fragt mit `eingabe_zahl()` die Auswahl ab.
3. Je nach Zahl ruft `if/elif` die passende `menue_...`-Funktion auf. Bei 0 beendet `break` die Schleife.
4. Nach jeder Änderung speichert `speichere_tickets()` die ganze Liste in die Datei.

### Funktionen in `src/main.py` (Benutzer)

| Funktion | Was sie macht |
|---|---|
| `main()` | Lädt die Tickets und zeigt das Menü in einer Schleife, bis 0 gewählt wird. |
| `beispiel_tickets()` | Gibt 3 Beispiel-Tickets für den ersten Start zurück. |
| `eingabe_zahl(text, minimum, maximum)` | Fragt so lange nach, bis eine ganze Zahl im erlaubten Bereich kommt (Prüfung mit `.isdigit()`). |
| `eingabe_text(text)` | Fragt so lange nach, bis der Text nicht leer ist. |
| `eingabe_auswahl(text, optionen)` | Zeigt eine Liste nummeriert an und gibt die gewählte Option zurück. |
| `zeige_ticket(ticket)` | Gibt ein Ticket als eine Zeile aus. |
| `zeige_liste(liste)` | Gibt mehrere Tickets aus, oder "Keine Tickets gefunden". |
| `zeige_menue()` | Zeigt das Hauptmenü. |
| `ticket_abfragen(alle)` | Fragt eine Ticket-ID ab und gibt das Ticket zurück, sonst `None` mit Meldung. |
| `menue_neues_ticket(alle)` | Fragt Titel, Beschreibung und Priorität ab und erstellt das Ticket. |
| `menue_status_aendern(alle)` | Fragt Ticket und neuen Status ab. Ist der Wechsel nicht erlaubt, zeigt es die erlaubten Stati an. |
| `menue_prioritaet_aendern(alle)` | Fragt Ticket und neue Priorität ab. Bei geschlossenen Tickets nicht möglich. |
| `menue_filtern(alle)` | Filtert nach Status, Priorität oder beidem und zeigt das Ergebnis. |
| `menue_statistik(alle)` | Zeigt total, offen, erledigt, pro Priorität und das Durchschnittsalter. |

### Funktionen in `src/tickets.py` (Logik)

| Funktion | Was sie macht |
|---|---|
| `neue_id(tickets)` | Höchste vorhandene ID + 1, bei leerer Liste 1. |
| `erstelle_ticket(...)` | Baut ein Ticket als Dictionary mit Status "Neu" und hängt es an die Liste an. |
| `finde_ticket(tickets, ticket_id)` | Sucht das Ticket mit der ID, sonst `None`. |
| `status_wechsel_erlaubt(alt, neu)` | Schaut im Dictionary `ERLAUBTE_WECHSEL` nach, ob der Wechsel erlaubt ist. |
| `status_aendern(ticket, neuer_status)` | Ändert den Status nur, wenn der Wechsel erlaubt ist. Gibt `True` oder `False` zurück. |
| `prioritaet_aendern(ticket, neue_prioritaet)` | Ändert die Priorität, ausser das Ticket ist geschlossen. |
| `filtere_tickets(tickets, status, prioritaet)` | Gibt eine neue Liste mit den passenden Tickets zurück. |
| `statistik(tickets)` | Zählt total, offen, erledigt und pro Priorität. |
| `alter_in_tagen(ticket, heute)` | Tage seit dem Erstellen. |
| `durchschnittsalter_offen(tickets, heute)` | Durchschnittsalter der offenen Tickets, auf 1 Stelle gerundet. |
| `lade_tickets(pfad)` / `speichere_tickets(tickets, pfad)` | Liest und schreibt die JSON-Datei. |

## Merkmale Stufe 6 im Code

| Merkmal | Umsetzung |
|---|---|
| Funktionen mit Parametern und Rückgabewerten | alle Funktionen in `src/tickets.py` |
| Verschachtelte Kontrollstrukturen | `status_wechsel_erlaubt`, `statistik`, Menü in `main.py` |
| Mehrere Schleifen | Menüschleife, Eingabekontrolle, Filtern, Statistik |
| Listen und Dictionaries | Liste aller Tickets, jedes Ticket ist ein Dictionary, `ERLAUBTE_WECHSEL` (Prüfung mit `in` statt if-Kette) |
| Zusatz | Speichern als JSON-Datei, Durchschnittsalter mit `datetime` |
| Mehrere Benutzerpfade | Menü mit 6 Optionen |
| Eingabekontrolle, Wiederholung | `eingabe_zahl`, `eingabe_auswahl` |
