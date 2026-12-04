"""Hauptprogramm: Menü, Eingaben und Ausgaben.

Hier passiert alles mit input() und print(). Die eigentliche Logik steht
in tickets.py.

Start:  python src/main.py
"""

from datetime import date
from pathlib import Path

import tickets as tk

# Erst für den ZUSATZ (Speichern in einer Datei) gebraucht.
DATEI = Path(__file__).parent.parent / "data" / "tickets.json"

# Damit man beim Start gleich etwas sieht. Das Programm arbeitet zuerst nur
# mit dieser Liste im Speicher (ohne Datei).
BEISPIEL_TICKETS = [
    {"id": 1, "titel": "Drucker 2. OG druckt nicht", "beschreibung": "Papierstau",
     "prioritaet": "Hoch", "status": "Neu", "erstellt": "2026-11-20"},
    {"id": 2, "titel": "VPN trennt dauernd", "beschreibung": "Homeoffice",
     "prioritaet": "Normal", "status": "Warten", "erstellt": "2026-11-25"},
    {"id": 3, "titel": "Neuer Laptop für Lernende", "beschreibung": "",
     "prioritaet": "Niedrig", "status": "Geschlossen", "erstellt": "2026-11-01"},
]


# ---------------------------------------------------------------------------
# Eingabekontrolle
# ---------------------------------------------------------------------------

def eingabe_zahl(text, minimum, maximum):
    """Fragt so lange nach, bis eine ganze Zahl zwischen minimum und maximum
    eingegeben wurde, und gibt sie zurück."""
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
    """TODO: Zeigt die Optionen nummeriert an (1. Niedrig, 2. Normal, ...),
    lässt mit eingabe_zahl() eine Nummer wählen und gibt die gewählte
    Option (den Text, nicht die Nummer) zurück."""
    raise NotImplementedError("eingabe_auswahl ist noch nicht umgesetzt")


# ---------------------------------------------------------------------------
# Anzeige
# ---------------------------------------------------------------------------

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
    print()
    print("===== Mini-Ticketsystem =====")
    print("1  Alle Tickets anzeigen")
    print("2  Neues Ticket erfassen")
    print("3  Status ändern")
    print("4  Priorität ändern")
    print("5  Tickets filtern")
    print("6  Statistik")
    print("0  Beenden")


# ---------------------------------------------------------------------------
# Menüpunkte (TODO: 2 bis 6 selbst umsetzen)
# ---------------------------------------------------------------------------

def menue_neues_ticket(alle):
    """TODO: Titel und Beschreibung abfragen (Titel darf nicht leer sein),
    Priorität mit eingabe_auswahl() wählen, tk.erstelle_ticket(...,
    date.today()) aufrufen und das neue Ticket anzeigen."""
    raise NotImplementedError("menue_neues_ticket ist noch nicht umgesetzt")


def menue_status_aendern(alle):
    """TODO: Ablauf siehe docs/detail-status-aendern.png
    ID abfragen, Ticket suchen (nicht gefunden: Meldung),
    neuen Status mit eingabe_auswahl(text, tk.STATI) wählen,
    tk.status_aendern() aufrufen (nicht erlaubt: Meldung), Ergebnis melden."""
    raise NotImplementedError("menue_status_aendern ist noch nicht umgesetzt")


def menue_prioritaet_aendern(alle):
    """TODO: wie Status ändern, aber mit tk.prioritaet_aendern()."""
    raise NotImplementedError("menue_prioritaet_aendern ist noch nicht umgesetzt")


def menue_filtern(alle):
    """TODO: Nach Status, Priorität oder beidem filtern lassen,
    tk.filtere_tickets() aufrufen und das Ergebnis mit zeige_liste() ausgeben."""
    raise NotImplementedError("menue_filtern ist noch nicht umgesetzt")


def menue_statistik(alle):
    """TODO: tk.statistik(alle) aufrufen und schön ausgeben.
    ZUSATZ am Schluss: auch tk.durchschnittsalter_offen(alle, date.today())."""
    raise NotImplementedError("menue_statistik ist noch nicht umgesetzt")


# ---------------------------------------------------------------------------
# Hauptschleife
# ---------------------------------------------------------------------------

def main():
    # Kopie der Beispielliste, damit die Vorlage oben unverändert bleibt.
    alle = [dict(t) for t in BEISPIEL_TICKETS]
    # ZUSATZ am Schluss: stattdessen  alle = tk.lade_tickets(DATEI)
    # und nach jeder Änderung  tk.speichere_tickets(alle, DATEI)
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
            # Nur für die Entwicklung: noch nicht fertige Funktionen
            # lassen das Programm nicht abstürzen. Am Schluss entfernen.
            print(f"[noch offen] {fehler}")


if __name__ == "__main__":
    main()
