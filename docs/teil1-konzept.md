# Teil 1: Konzept und Planung

**Angestrebte Komplexitätsstufe: 6**

> **ENTWURF.** Diesen Text in euren eigenen Worten neu schreiben. Bewertet wird
> "in eigenen Worten, plausibel". Danach diesen Hinweis löschen.

## Idee und Ziel

**Problem:** Im IT-Support kommen viele Anfragen gleichzeitig. Ohne System geht vergessen,
was offen ist, wer wartet und was dringend ist.

**Ziel:** Ein Konsolenprogramm, mit dem man Tickets erfassen, deren Status und Priorität
ändern, Tickets filtern und eine Statistik anzeigen kann. Die Daten bleiben nach dem
Beenden gespeichert (JSON-Datei).

**Komplexitätsstufe:** 6, weil das Programm mit Listen und Dictionaries arbeitet,
ein Menü mit mehreren Benutzerpfaden hat, Eingaben prüft und eine Statuslogik mit
verschachtelten Bedingungen enthält.

## Datenmodell

Ein Ticket ist ein Dictionary, alle Tickets zusammen sind eine Liste:

```python
{
    "id": 1,
    "titel": "Drucker 2. OG druckt nicht",
    "beschreibung": "Papierstau gemeldet, Fehler bleibt",
    "prioritaet": "Hoch",
    "status": "Neu",
    "erstellt": "2026-11-27"
}
```

## Statusablauf

Nicht jeder Wechsel ist erlaubt. Ein Ticket kann zum Beispiel nicht von "Warten" direkt
auf "Geschlossen", es muss zuerst "Gelöst" sein.

```mermaid
stateDiagram-v2
    [*] --> Neu
    Neu --> InBearbeitung
    InBearbeitung --> Warten
    InBearbeitung --> Geloest
    Warten --> InBearbeitung
    Warten --> Geloest
    Geloest --> Geschlossen
    Geloest --> InBearbeitung: wieder geöffnet
    Geschlossen --> [*]
```

## Ablaufplan

```mermaid
flowchart TD
    A([Start]) --> B[Tickets aus JSON-Datei laden]
    B --> C[Menü anzeigen]
    C --> D{Auswahl}
    D -->|1| E[Alle Tickets anzeigen]
    D -->|2| F[Titel, Beschreibung, Priorität eingeben]
    F --> F2{Eingaben gültig?}
    F2 -->|nein| F
    F2 -->|ja| F3[Ticket erstellen und speichern]
    D -->|3| G[Ticket-ID eingeben]
    G --> G2{Ticket gefunden?}
    G2 -->|nein| G3[Fehlermeldung]
    G2 -->|ja| G4[Neuen Status wählen]
    G4 --> G5{Wechsel erlaubt?}
    G5 -->|nein| G6[Meldung: nicht erlaubt]
    G5 -->|ja| G7[Status ändern und speichern]
    D -->|4| H[Priorität ändern]
    D -->|5| I[Filter wählen und Liste anzeigen]
    D -->|6| J[Statistik berechnen und anzeigen]
    D -->|0| Z([Ende])
    E --> C
    F3 --> C
    G3 --> C
    G6 --> C
    G7 --> C
    H --> C
    I --> C
    J --> C
```

## Detaildiagramm: Status ändern

Der spannendste Teil mit zwei Prüfungen: *Ticket vorhanden?* und *Wechsel erlaubt?*

![Detaildiagramm Status ändern](detail-status-aendern.png)

Die erlaubten Wechsel stehen im Dictionary `ERLAUBTE_WECHSEL`. Die Prüfung ist dann
nur noch `neuer_status in ERLAUBTE_WECHSEL[alter_status]`, ohne lange if-Kette.

## Reihenfolge der Umsetzung

1. **Kern:** Das Programm läuft mit einer Liste im Speicher (Beispiel-Tickets beim Start).
2. **Zusatz am Schluss:** Speichern in einer JSON-Datei und durchschnittliches Alter
   der offenen Tickets (Datumsrechnung mit `datetime`).

## Kontrollstrukturen und Funktionen

| Wo | Kontrollstruktur | Wozu |
|---|---|---|
| Hauptmenü | `while True` mit `if/elif/else` | Programm läuft, bis der Benutzer 0 wählt |
| Eingabekontrolle | `while` mit `try/except` und `if` | Ungültige Eingaben werden wiederholt abgefragt |
| Statuswechsel | verschachteltes `if` mit Dictionary | Nur erlaubte Wechsel zulassen |
| Filtern | `for` über alle Tickets mit `if` | Nur passende Tickets in neue Liste |
| Statistik | `for` mit verschachteltem `if` | Offen/geschlossen zählen, Alter summieren |

| Funktion | Parameter | Rückgabe |
|---|---|---|
| `lade_tickets` (Zusatz) | Dateipfad | Liste von Tickets |
| `speichere_tickets` (Zusatz) | Liste, Dateipfad | nichts |
| `neue_id` | Liste | nächste freie ID (int) |
| `erstelle_ticket` | Liste, Titel, Beschreibung, Priorität, Datum | neues Ticket (dict) |
| `finde_ticket` | Liste, ID | Ticket oder `None` |
| `status_wechsel_erlaubt` | alter Status, neuer Status | `True` / `False` |
| `status_aendern` | Ticket, neuer Status | `True` / `False` |
| `prioritaet_aendern` | Ticket, neue Priorität | `True` / `False` |
| `filtere_tickets` | Liste, Status, Priorität | gefilterte Liste |
| `statistik` | Liste | Dictionary mit Kennzahlen |
| `alter_in_tagen` (Zusatz) | Ticket, heutiges Datum | Anzahl Tage (int) |
| `durchschnittsalter_offen` (Zusatz) | Liste, heutiges Datum | Tage (float) |
| `eingabe_zahl` | Text, Minimum, Maximum | gültige Zahl (int) |
| `eingabe_auswahl` | Text, Liste von Optionen | gewählte Option (str) |
