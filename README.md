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
