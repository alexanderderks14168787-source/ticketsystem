"""Hauptprogramm: Menü, Eingaben und Ausgaben."""

from datetime import date
from pathlib import Path

import tickets as tk

DATEI = Path(__file__).parent.parent / "data" / "tickets.json"

BEISPIEL_TICKETS = [
    {"id": 1, "titel": "Drucker 2. OG druckt nicht", "beschreibung": "Papierstau",
     "prioritaet": "Hoch", "status": "Neu", "erstellt": "2026-11-20"},
    {"id": 2, "titel": "VPN trennt dauernd", "beschreibung": "Homeoffice",
     "prioritaet": "Normal", "status": "Warten", "erstellt": "2026-11-25"},
    {"id": 3, "titel": "Neuer Laptop für Lernende", "beschreibung": "",
     "prioritaet": "Niedrig", "status": "Geschlossen", "erstellt": "2026-11-01"},
]


def eingabe_zahl(text, minimum, maximum):
    """Fragt so lange nach, bis eine gültige Zahl eingegeben wurde."""
    while True:
        eingabe = input(text)
        try:
            zahl = int(eingabe)
        except ValueError:
            print("Bitte eine ganze Zahl eingeben.")
            continue
        if minimum <= zahl <= maximum:
            return zahl
        print(f"Bitte eine Zahl von {minimum} bis {maximum} eingeben.")


def eingabe_auswahl(text, optionen):
    """Zeigt die Optionen nummeriert an und gibt die gewählte Option zurück."""
    raise NotImplementedError("eingabe_auswahl ist noch nicht umgesetzt")


def zeige_ticket(ticket):
    """Gibt ein Ticket als eine Zeile aus."""
    print(f"#{ticket['id']:<4} {ticket['status']:<15} {ticket['prioritaet']:<9} "
          f"{ticket['erstellt']}  {ticket['titel']}")


def zeige_liste(liste):
    """Gibt mehrere Tickets aus, oder einen Hinweis, wenn die Liste leer ist."""
    if not liste:
        print("Keine Tickets gefunden.")
        return
    print(f"{'ID':<5} {'Status':<15} {'Priorität':<9} {'Erstellt':<11} Titel")
    for ticket in liste:
        zeige_ticket(ticket)


def zeige_menue():
    """Zeigt das Hauptmenü an."""
    print()
    print("===== Mini-Ticketsystem =====")
    print("1  Alle Tickets anzeigen")
    print("2  Neues Ticket erfassen")
    print("3  Status ändern")
    print("4  Priorität ändern")
    print("5  Tickets filtern")
    print("6  Statistik")
    print("0  Beenden")


def menue_neues_ticket(alle):
    """Fragt die Angaben ab und erstellt ein neues Ticket."""
    raise NotImplementedError("menue_neues_ticket ist noch nicht umgesetzt")


def menue_status_aendern(alle):
    """Fragt eine Ticket-ID ab und ändert den Status, falls erlaubt."""
    raise NotImplementedError("menue_status_aendern ist noch nicht umgesetzt")


def menue_prioritaet_aendern(alle):
    """Fragt eine Ticket-ID ab und ändert die Priorität."""
    raise NotImplementedError("menue_prioritaet_aendern ist noch nicht umgesetzt")


def menue_filtern(alle):
    """Filtert die Tickets nach Status, Priorität oder beidem."""
    raise NotImplementedError("menue_filtern ist noch nicht umgesetzt")


def menue_statistik(alle):
    """Zeigt die Statistik an."""
    raise NotImplementedError("menue_statistik ist noch nicht umgesetzt")


def main():
    """Lädt die Tickets und zeigt das Menü, bis 0 gewählt wird."""
    alle = [dict(t) for t in BEISPIEL_TICKETS]
    print(f"{len(alle)} Tickets geladen.")

    while True:
        zeige_menue()
        wahl = eingabe_zahl("Auswahl: ", 0, 6)

        try:
            if wahl == 1:
                zeige_liste(alle)
            elif wahl == 2:
                menue_neues_ticket(alle)
            elif wahl == 3:
                menue_status_aendern(alle)
            elif wahl == 4:
                menue_prioritaet_aendern(alle)
            elif wahl == 5:
                menue_filtern(alle)
            elif wahl == 6:
                menue_statistik(alle)
            else:
                print("Auf Wiedersehen.")
                break
        except NotImplementedError as fehler:
            print(f"[noch offen] {fehler}")


if __name__ == "__main__":
    main()
