"""Hauptprogramm: Menü, Eingaben und Ausgaben."""

import os
from datetime import date

import tickets as tk

DATEI = os.path.join(os.path.dirname(__file__), "..", "data", "tickets.json")


def beispiel_tickets():
    """Gibt eine neue Liste mit Beispiel-Tickets zurück (für den ersten Start)."""
    return [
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
        eingabe = input(text).strip()
        if not eingabe.isdigit():
            print("Bitte eine ganze Zahl eingeben.")
        else:
            zahl = int(eingabe)
            if zahl >= minimum and zahl <= maximum:
                return zahl
            print("Bitte eine Zahl von", minimum, "bis", maximum, "eingeben.")


def eingabe_text(text):
    """Fragt so lange nach, bis der Text nicht leer ist, und gibt ihn zurück."""
    while True:
        eingabe = input(text).strip()
        if eingabe != "":
            return eingabe
        print("Darf nicht leer sein.")


def eingabe_auswahl(text, optionen):
    """Zeigt die Optionen nummeriert an und gibt die gewählte Option zurück."""
    print(text)
    nummer = 1
    for option in optionen:
        print(" ", nummer, option)
        nummer = nummer + 1
    wahl = eingabe_zahl("Nummer: ", 1, len(optionen))
    return optionen[wahl - 1]


def zeige_ticket(ticket):
    """Gibt ein Ticket als eine Zeile aus."""
    print("#" + str(ticket["id"]), "|", ticket["status"], "|", ticket["prioritaet"],
          "|", ticket["erstellt"], "|", ticket["titel"])


def zeige_liste(liste):
    """Gibt mehrere Tickets aus, oder einen Hinweis, wenn die Liste leer ist."""
    if len(liste) == 0:
        print("Keine Tickets gefunden.")
    else:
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


def ticket_abfragen(alle):
    """Fragt eine Ticket-ID ab und gibt das Ticket zurück, sonst None."""
    ticket_id = eingabe_zahl("Ticket-ID: ", 1, 99999)
    ticket = tk.finde_ticket(alle, ticket_id)
    if ticket is None:
        print("Ticket nicht gefunden.")
    return ticket


def menue_neues_ticket(alle):
    """Fragt die Angaben ab und erstellt ein neues Ticket."""
    titel = eingabe_text("Titel: ")
    beschreibung = input("Beschreibung (optional): ").strip()
    prioritaet = eingabe_auswahl("Priorität wählen:", tk.PRIORITAETEN)
    ticket = tk.erstelle_ticket(alle, titel, beschreibung, prioritaet, date.today())
    tk.speichere_tickets(alle, DATEI)
    print("Ticket erstellt:")
    zeige_ticket(ticket)


def menue_status_aendern(alle):
    """Fragt eine Ticket-ID ab und ändert den Status, falls erlaubt."""
    ticket = ticket_abfragen(alle)
    if ticket is not None:
        print("Aktueller Status:", ticket["status"])
        neuer_status = eingabe_auswahl("Neuen Status wählen:", tk.STATI)
        if tk.status_aendern(ticket, neuer_status):
            tk.speichere_tickets(alle, DATEI)
            print("Status geändert:")
            zeige_ticket(ticket)
        else:
            print("Wechsel von", ticket["status"], "zu", neuer_status, "ist nicht erlaubt.")
            print("Erlaubt sind:", tk.ERLAUBTE_WECHSEL[ticket["status"]])


def menue_prioritaet_aendern(alle):
    """Fragt eine Ticket-ID ab und ändert die Priorität."""
    ticket = ticket_abfragen(alle)
    if ticket is not None:
        print("Aktuelle Priorität:", ticket["prioritaet"])
        neue_prioritaet = eingabe_auswahl("Neue Priorität wählen:", tk.PRIORITAETEN)
        if tk.prioritaet_aendern(ticket, neue_prioritaet):
            tk.speichere_tickets(alle, DATEI)
            print("Priorität geändert:")
            zeige_ticket(ticket)
        else:
            print("Bei geschlossenen Tickets kann man die Priorität nicht ändern.")


def menue_filtern(alle):
    """Filtert die Tickets nach Status, Priorität oder beidem."""
    art = eingabe_auswahl("Filtern nach:", ["Status", "Priorität", "Status und Priorität"])
    status = None
    prioritaet = None
    if art == "Status" or art == "Status und Priorität":
        status = eingabe_auswahl("Welcher Status?", tk.STATI)
    if art == "Priorität" or art == "Status und Priorität":
        prioritaet = eingabe_auswahl("Welche Priorität?", tk.PRIORITAETEN)
    zeige_liste(tk.filtere_tickets(alle, status, prioritaet))


def menue_statistik(alle):
    """Zeigt die Statistik an."""
    s = tk.statistik(alle)
    print("Tickets total:", s["total"])
    print("Offen:        ", s["offen"])
    print("Erledigt:     ", s["erledigt"])
    print("Pro Priorität:")
    for prio in tk.PRIORITAETEN:
        print(" ", prio, s["pro_prioritaet"][prio])
    print("Durchschnittsalter offen:", tk.durchschnittsalter_offen(alle, date.today()), "Tage")


def main():
    """Lädt die Tickets und zeigt das Menü, bis 0 gewählt wird."""
    alle = tk.lade_tickets(DATEI)
    if len(alle) == 0:
        alle = beispiel_tickets()
    print(len(alle), "Tickets geladen.")

    while True:
        zeige_menue()
        wahl = eingabe_zahl("Auswahl: ", 0, 6)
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


main()
