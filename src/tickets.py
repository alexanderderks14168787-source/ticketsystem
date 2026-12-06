"""Logik des Ticketsystems."""
 
import json
from datetime import date
from pathlib import Path
 
STATI = ["Neu", "In Bearbeitung", "Warten", "Gelöst", "Geschlossen"]
PRIORITAETEN = ["Niedrig", "Normal", "Hoch", "Kritisch"]
 
ERLAUBTE_WECHSEL = {
    "Neu": ["In Bearbeitung"],
    "In Bearbeitung": ["Warten", "Gelöst"],
    "Warten": ["In Bearbeitung", "Gelöst"],
    "Gelöst": ["Geschlossen", "In Bearbeitung"],
    "Geschlossen": [],
}
 
ERLEDIGT = ["Gelöst", "Geschlossen"]
 
 
def neue_id(tickets):
    """Gibt die nächste freie Ticket-ID zurück (höchste ID + 1, sonst 1)."""
    hoechste = 0
    for ticket in tickets:
        if ticket["id"] > hoechste:
            hoechste = ticket["id"]
    return hoechste + 1
 
 
def erstelle_ticket(tickets, titel, beschreibung, prioritaet, heute):
    """Erstellt ein neues Ticket, hängt es an die Liste an und gibt es zurück."""
    ticket = {
        "id": neue_id(tickets),
        "titel": titel,
        "beschreibung": beschreibung,
        "prioritaet": prioritaet,
        "status": "Neu",
        "erstellt": heute.isoformat(),
    }
    tickets.append(ticket)
    return ticket
 
 
def finde_ticket(tickets, ticket_id):
    """Gibt das Ticket mit der passenden ID zurück, sonst None."""
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    return None
 
 
def status_wechsel_erlaubt(alter_status, neuer_status):
    """Gibt True zurück, wenn der Wechsel laut ERLAUBTE_WECHSEL erlaubt ist."""
    if alter_status in STATI and neuer_status in STATI:
        if neuer_status in ERLAUBTE_WECHSEL[alter_status]:
            return True
    return False
 
 
def status_aendern(ticket, neuer_status):
    """Ändert den Status, falls erlaubt."""
    if status_wechsel_erlaubt(ticket["status"], neuer_status):
        ticket["status"] = neuer_status
        return True
    return False
 
 
def prioritaet_aendern(ticket, neue_prioritaet):
    """Ändert die Priorität, falls sie in PRIORITAETEN vorkommt."""
    if ticket["status"] == "Geschlossen":
        return False
    if neue_prioritaet not in PRIORITAETEN:
        return False
    ticket["prioritaet"] = neue_prioritaet
    return True
 
 
def filtere_tickets(tickets, status=None, prioritaet=None):
    """Gibt eine NEUE Liste mit den passenden Tickets zurück."""
    ergebnis = []
    for ticket in tickets:
        passt = True
        if status is not None and ticket["status"] != status:
            passt = False
        if prioritaet is not None and ticket["prioritaet"] != prioritaet:
            passt = False
        if passt:
            ergebnis.append(ticket)
    return ergebnis
 
 
def statistik(tickets):
    """Berechnet Kennzahlen und gibt sie als Dictionary zurück."""
    pro_prioritaet = {}
    for prio in PRIORITAETEN:
        pro_prioritaet[prio] = 0
 
    erledigt = 0
    for ticket in tickets:
        pro_prioritaet[ticket["prioritaet"]] = pro_prioritaet[ticket["prioritaet"]] + 1
        if ticket["status"] in ERLEDIGT:
            erledigt = erledigt + 1
 
    return {
        "total": len(tickets),
        "offen": len(tickets) - erledigt,
        "erledigt": erledigt,
        "pro_prioritaet": pro_prioritaet,
    }
 
 
def alter_in_tagen(ticket, heute):
    """Gibt zurück, wie viele Tage das Ticket alt ist."""
    erstellt = date.fromisoformat(ticket["erstellt"])
    differenz = heute - erstellt
    return differenz.days
 
 
def durchschnittsalter_offen(tickets, heute):
    """Durchschnittliches Alter der offenen Tickets in Tagen (1 Nachkommastelle)."""
    alter_liste = []
    for ticket in tickets:
        if ticket["status"] not in ERLEDIGT:
            alter_liste.append(alter_in_tagen(ticket, heute))
    if len(alter_liste) == 0:
        return 0
    return round(sum(alter_liste) / len(alter_liste), 1)
 
 
def lade_tickets(pfad):
    """Liest alle Tickets aus der JSON-Datei."""
    datei = Path(pfad)
    if not datei.exists():
        return []
    with open(datei, "r", encoding="utf-8") as f:
        return json.load(f)
 
 
def speichere_tickets(tickets, pfad):
    """Schreibt die Liste aller Tickets in die JSON-Datei."""
    datei = Path(pfad)
    datei.parent.mkdir(parents=True, exist_ok=True)
    with open(datei, "w", encoding="utf-8") as f:
        json.dump(tickets, f, ensure_ascii=False, indent=2)