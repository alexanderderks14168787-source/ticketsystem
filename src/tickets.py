"""Logik des Ticketsystems.

In dieser Datei steht KEIN input() und KEIN print(). Alle Funktionen bekommen
Werte über Parameter und geben ein Ergebnis mit return zurück. Darum kann man
sie mit den Tests in tests/test_tickets.py automatisch prüfen.

Ein Ticket ist ein Dictionary:
    {"id": 1, "titel": "...", "beschreibung": "...",
     "prioritaet": "Normal", "status": "Neu", "erstellt": "2026-11-27"}

Reihenfolge (Rückmeldung Lehrperson):
    1. KERN: Das Programm läuft zuerst nur mit einer Liste im Speicher.
    2. ZUSATZ am Schluss: Speichern in einer Datei und Durchschnittsalter.
"""

import json
from datetime import date
from pathlib import Path

STATI = ["Neu", "In Bearbeitung", "Warten", "Gelöst", "Geschlossen"]
PRIORITAETEN = ["Niedrig", "Normal", "Hoch", "Kritisch"]

# Welcher Status darf in welchen wechseln?
# Schlüssel = aktueller Status, Wert = Liste der erlaubten neuen Status.
# Prüfen geht dann ohne lange if-Kette:  neuer in ERLAUBTE_WECHSEL[alter]
ERLAUBTE_WECHSEL = {
    "Neu": ["In Bearbeitung"],
    "In Bearbeitung": ["Warten", "Gelöst"],
    "Warten": ["In Bearbeitung", "Gelöst"],
    "Gelöst": ["Geschlossen", "In Bearbeitung"],
    "Geschlossen": [],
}


# ===========================================================================
# KERN
# ===========================================================================

def neue_id(tickets):
    """Fertiges Beispiel: gibt die nächste freie Ticket-ID zurück
    (höchste ID + 1, bei leerer Liste 1)."""
    hoechste = 0
    for ticket in tickets:
        if ticket["id"] > hoechste:
            hoechste = ticket["id"]
    return hoechste + 1


# TODO: Diese Funktionen setzt ihr selbst um. Von oben nach unten.
# Nach jeder Funktion die Tests laufen lassen und committen, sobald der
# passende Test grün ist.

def erstelle_ticket(tickets, titel, beschreibung, prioritaet, heute):
    """Erstellt ein neues Ticket, hängt es an die Liste an und gibt es zurück.

    - id: mit neue_id() bestimmen
    - status: immer "Neu"
    - erstellt: heute.isoformat()  (ergibt z. B. "2026-11-27")
    """
    raise NotImplementedError("erstelle_ticket ist noch nicht umgesetzt")


def finde_ticket(tickets, ticket_id):
    """Gibt das Ticket mit der passenden ID zurück, sonst None.

    Tipp: for-Schleife über alle Tickets, mit if die ID vergleichen.
    """
    raise NotImplementedError("finde_ticket ist noch nicht umgesetzt")


def status_wechsel_erlaubt(alter_status, neuer_status):
    """Gibt True zurück, wenn der Wechsel laut ERLAUBTE_WECHSEL erlaubt ist.

    Unbekannte Status (nicht in STATI) sind nie erlaubt.
    Tipp: zuerst prüfen, ob beide Status bekannt sind (if), dann mit
    "in" im Dictionary nachschauen. Keine lange if/elif-Kette nötig.
    """
    raise NotImplementedError("status_wechsel_erlaubt ist noch nicht umgesetzt")


def status_aendern(ticket, neuer_status):
    """Ändert den Status, falls erlaubt. Gibt True (geändert) oder False zurück.

    Nutzt status_wechsel_erlaubt().
    """
    raise NotImplementedError("status_aendern ist noch nicht umgesetzt")


def prioritaet_aendern(ticket, neue_prioritaet):
    """Ändert die Priorität, falls sie in PRIORITAETEN vorkommt.

    Bei geschlossenen Tickets darf die Priorität nicht mehr geändert werden.
    Gibt True (geändert) oder False zurück.
    """
    raise NotImplementedError("prioritaet_aendern ist noch nicht umgesetzt")


def filtere_tickets(tickets, status=None, prioritaet=None):
    """Gibt eine NEUE Liste mit den passenden Tickets zurück.

    status=None bedeutet: Status egal. Gleich bei prioritaet.
    Beispiel: filtere_tickets(tickets, status="Neu", prioritaet="Hoch")
    """
    raise NotImplementedError("filtere_tickets ist noch nicht umgesetzt")


def statistik(tickets):
    """Berechnet Kennzahlen und gibt sie als Dictionary zurück:

    {
        "total": 5,
        "offen": 3,          # alle ausser "Gelöst" und "Geschlossen"
        "erledigt": 2,       # "Gelöst" oder "Geschlossen"
        "pro_prioritaet": {"Niedrig": 1, "Normal": 2, "Hoch": 1, "Kritisch": 1},
    }
    """
    raise NotImplementedError("statistik ist noch nicht umgesetzt")


# ===========================================================================
# ZUSATZ: erst einbauen, wenn der KERN fertig ist und alle Kern-Tests grün sind
# ===========================================================================

def alter_in_tagen(ticket, heute):
    """Gibt zurück, wie viele Tage das Ticket alt ist.

    Tipp: date.fromisoformat(ticket["erstellt"]) gibt ein Datum.
    Zwei Daten kann man subtrahieren, das Ergebnis hat .days
    """
    raise NotImplementedError("alter_in_tagen ist noch nicht umgesetzt")


def durchschnittsalter_offen(tickets, heute):
    """Durchschnittliches Alter der offenen Tickets in Tagen, gerundet auf
    1 Nachkommastelle (round(x, 1)). Gibt 0 zurück, wenn keine offen sind.
    Nutzt alter_in_tagen().
    """
    raise NotImplementedError("durchschnittsalter_offen ist noch nicht umgesetzt")


def lade_tickets(pfad):
    """Fertig: liest alle Tickets aus der JSON-Datei und gibt sie als Liste
    zurück. Gibt es die Datei noch nicht, kommt eine leere Liste zurück."""
    datei = Path(pfad)
    if not datei.exists():
        return []
    with open(datei, "r", encoding="utf-8") as f:
        return json.load(f)


def speichere_tickets(tickets, pfad):
    """Fertig: schreibt die Liste aller Tickets in die JSON-Datei."""
    datei = Path(pfad)
    datei.parent.mkdir(parents=True, exist_ok=True)
    with open(datei, "w", encoding="utf-8") as f:
        json.dump(tickets, f, ensure_ascii=False, indent=2)
