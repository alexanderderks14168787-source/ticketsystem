"""Automatische Tests für src/tickets.py.

Ausführen:  python -m unittest discover -s tests -v

Am Anfang sind viele Tests rot (ERROR/FAIL), weil die Funktionen noch fehlen.
Ziel: zuerst alle KERN-Tests grün machen, erst danach die ZUSATZ-Tests.
Jeweils committen, sobald ein Test grün ist. Eigene Tests dürft ihr ergänzen.
"""

import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

# Damit "import tickets" den Ordner src/ findet
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import tickets as tk  # noqa: E402

HEUTE = date(2026, 11, 27)


def beispiel_tickets():
    """Gibt eine frische Liste mit Testdaten zurück."""
    return [
        {"id": 1, "titel": "Drucker", "beschreibung": "", "prioritaet": "Hoch",
         "status": "Neu", "erstellt": "2026-11-20"},
        {"id": 2, "titel": "VPN", "beschreibung": "", "prioritaet": "Normal",
         "status": "Warten", "erstellt": "2026-11-25"},
        {"id": 5, "titel": "Laptop", "beschreibung": "", "prioritaet": "Normal",
         "status": "Geschlossen", "erstellt": "2026-11-01"},
    ]


# ===========================================================================
# KERN
# ===========================================================================

class TestKernNeueId(unittest.TestCase):

    def test_neue_id_leere_liste(self):
        self.assertEqual(tk.neue_id([]), 1)

    def test_neue_id_hoechste_plus_eins(self):
        self.assertEqual(tk.neue_id(beispiel_tickets()), 6)


class TestKernErstellenUndFinden(unittest.TestCase):

    def test_erstelle_ticket(self):
        liste = beispiel_tickets()
        neu = tk.erstelle_ticket(liste, "Maus", "klemmt", "Niedrig", HEUTE)
        self.assertEqual(neu["id"], 6)
        self.assertEqual(neu["status"], "Neu")
        self.assertEqual(neu["erstellt"], "2026-11-27")
        self.assertEqual(len(liste), 4)

    def test_finde_ticket(self):
        self.assertEqual(tk.finde_ticket(beispiel_tickets(), 2)["titel"], "VPN")

    def test_finde_ticket_nicht_vorhanden(self):
        self.assertIsNone(tk.finde_ticket(beispiel_tickets(), 99))


class TestKernStatus(unittest.TestCase):

    def test_erlaubter_wechsel(self):
        self.assertTrue(tk.status_wechsel_erlaubt("Neu", "In Bearbeitung"))

    def test_warten_nicht_direkt_geschlossen(self):
        self.assertFalse(tk.status_wechsel_erlaubt("Warten", "Geschlossen"))

    def test_unbekannter_status(self):
        self.assertFalse(tk.status_wechsel_erlaubt("Neu", "Erledigt"))
        self.assertFalse(tk.status_wechsel_erlaubt("Quatsch", "Neu"))

    def test_status_aendern(self):
        ticket = beispiel_tickets()[1]          # Status "Warten"
        self.assertFalse(tk.status_aendern(ticket, "Geschlossen"))
        self.assertEqual(ticket["status"], "Warten")
        self.assertTrue(tk.status_aendern(ticket, "Gelöst"))
        self.assertEqual(ticket["status"], "Gelöst")


class TestKernPrioritaet(unittest.TestCase):

    def test_prioritaet_aendern(self):
        ticket = beispiel_tickets()[0]
        self.assertTrue(tk.prioritaet_aendern(ticket, "Kritisch"))
        self.assertEqual(ticket["prioritaet"], "Kritisch")

    def test_ungueltige_prioritaet(self):
        ticket = beispiel_tickets()[0]
        self.assertFalse(tk.prioritaet_aendern(ticket, "Sofort!!"))
        self.assertEqual(ticket["prioritaet"], "Hoch")

    def test_geschlossen_nicht_aenderbar(self):
        ticket = beispiel_tickets()[2]
        self.assertFalse(tk.prioritaet_aendern(ticket, "Hoch"))


class TestKernFiltern(unittest.TestCase):

    def test_ohne_filter_alle(self):
        self.assertEqual(len(tk.filtere_tickets(beispiel_tickets())), 3)

    def test_nach_prioritaet(self):
        ids = [t["id"] for t in tk.filtere_tickets(beispiel_tickets(), prioritaet="Normal")]
        self.assertEqual(ids, [2, 5])

    def test_nach_status_und_prioritaet(self):
        ids = [t["id"] for t in tk.filtere_tickets(beispiel_tickets(), "Warten", "Normal")]
        self.assertEqual(ids, [2])


class TestKernStatistik(unittest.TestCase):

    def test_statistik(self):
        s = tk.statistik(beispiel_tickets())
        self.assertEqual(s["total"], 3)
        self.assertEqual(s["offen"], 2)
        self.assertEqual(s["erledigt"], 1)
        self.assertEqual(s["pro_prioritaet"]["Normal"], 2)
        self.assertEqual(s["pro_prioritaet"]["Kritisch"], 0)

    def test_statistik_leer(self):
        s = tk.statistik([])
        self.assertEqual(s["total"], 0)
        self.assertEqual(s["offen"], 0)


# ===========================================================================
# ZUSATZ
# ===========================================================================

class TestZusatzAlter(unittest.TestCase):

    def test_alter_in_tagen(self):
        self.assertEqual(tk.alter_in_tagen(beispiel_tickets()[0], HEUTE), 7)

    def test_durchschnittsalter_offen(self):
        # offen sind #1 (7 Tage) und #2 (2 Tage) -> (7 + 2) / 2 = 4.5
        self.assertEqual(tk.durchschnittsalter_offen(beispiel_tickets(), HEUTE), 4.5)

    def test_durchschnittsalter_leer(self):
        self.assertEqual(tk.durchschnittsalter_offen([], HEUTE), 0)


class TestZusatzDatei(unittest.TestCase):

    def test_speichern_und_laden(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "t.json"
            tk.speichere_tickets(beispiel_tickets(), pfad)
            self.assertEqual(tk.lade_tickets(pfad), beispiel_tickets())

    def test_laden_ohne_datei(self):
        self.assertEqual(tk.lade_tickets("gibt/es/nicht.json"), [])


if __name__ == "__main__":
    unittest.main()
