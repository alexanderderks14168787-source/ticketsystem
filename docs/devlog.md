# Devlog (Reflexion während der Arbeit)


## Lektion 1 (4.12.2026): Idee, Konzept und Repo
- **Ziel:** Projektidee festlegen, Planung und Konzept abgeben, Repository auf GitHub einrichten.
- **Gemacht:** Wir haben uns für ein Mini-Ticketsystem entschieden, weil wir im IT-Support täglich mit Tickets arbeiten. Wir haben den Ablaufplan und das Detaildiagramm "Status ändern" gezeichnet, das Repo erstellt und Andrin als Collaborator eingeladen. Dazu kamen das Grundgerüst mit Platzhaltern und die Tests.
- **Problem:** Die Rückmeldung zum Konzept: Es fehlten ein Detaildiagramm und eine klare Stufe, und das Speichern in eine Datei war zu früh eingeplant.
- **Lösung / Erkenntnis:** Wir haben das Detaildiagramm ergänzt, Stufe 6 hervorgehoben und das Speichern als Zusatz ans Ende verschoben. Zuerst muss der Kern laufen, Extras kommen danach.

## Lektion 2 (5.12.2026): git/GitHub Werkstatt
- **Ziel:** git sicher bedienen, allein und zu zweit am gleichen Repo.
- **Gemacht:** Andrin hat git und Python eingerichtet, Name und E-Mail konfiguriert und ein eigenes Repo mit drei Commits erstellt. Danach hat er das Repo von Alexander geklont, und wir haben gleichzeitig daran gearbeitet.
- **Problem:** Viele kleine Stolpersteine: Python war nur als Store-Verknüpfung da, ein Tippfehler in `git config` (`usser`), die Browser-Anmeldung bei GitHub wurde vom Avira-Browser blockiert, einmal fehlte `git add` vor dem Commit, und beim Merge ging Vim auf.
- **Lösung / Erkenntnis:** Python richtig installieren und das Terminal neu öffnen. `git config --list` zur Kontrolle. Anmeldung mit Gerätecode statt Browser-Rückleitung. Vor jedem Commit `git status` lesen. Vim mit `Esc`, `:wq`, `Enter` verlassen. Den "rejected"-Fehler beim Push lösen wir mit `git pull` und nochmals `git push`.

## Lektion 3 (6.12.2026): Funktionen umsetzen
- **Ziel:** Alle Funktionen in `tickets.py` umsetzen, bis die Tests durchlaufen.
- **Gemacht:** Alexander hat `erstelle_ticket`, `finde_ticket` und die Statuslogik umgesetzt. Andrin hat `filtere_tickets`, `statistik`, `alter_in_tagen` und `durchschnittsalter_offen` umgesetzt. Jede Funktion hat einen eigenen Commit bekommen. Mit jeder Funktion gab es weniger Testfehler, am Schluss liefen alle 22 Tests durch.
- **Problem:** Beim Kopieren in Notepad ist eine `def`-Zeile doppelt hineingerutscht, einmal wurde nicht gespeichert ("nothing to commit"), und `statistik` brauchte die Liste `ERLEDIGT`, die noch fehlte. In PowerShell funktioniert `%USERPROFILE%` nicht.
- **Lösung / Erkenntnis:** Nur die Platzhalter-Zeile ersetzen und auf das `*` im Notepad-Titel achten. Die Tests zeigen sofort, ob eine Funktion stimmt. Vor jeder Arbeit `git pull`, dann gibt es keine Konflikte. In PowerShell heisst der Benutzerordner `~`.

## Lektion 4 (6.12.2026): Menü und Abschluss
- **Ziel:** Das Menü fertigstellen und das ganze Programm testen.
- **Gemacht:** Das Menü in `main.py` mit `while`-Schleife und `if/elif`, Eingabeprüfung mit `.isdigit()`, Speichern in `data/tickets.json`. Das Programm haben wir von Anfang bis Ende durchgespielt: Ticket erfassen, Status wechseln, Filtern, Statistik.
- **Problem:** Leere Zeilen enthielten nach dem Kopieren ein Leerzeichen, und während einer von uns pushte, wurde der Push des anderen abgelehnt.
- **Lösung / Erkenntnis:** Leerzeichen am Schluss in einem eigenen Commit aufgeräumt. Abgelehnte Pushes sind normal, wenn zwei am gleichen Repo arbeiten. Mit `git pull` holt man den Stand des anderen und pusht dann nochmals.
