# ALMAN BOXFIGHT (Fortnite / UEFN)

Free-for-All-Boxfight für 2–8 Spieler mit zufälligen Fähigkeitspaketen, deutschen
Meme-Plakaten und Siegespräsentation.

## Stand

| Schritt | Inhalt | Status |
| --- | --- | --- |
| 1 | Arena: Holzboden, Holzwände, Plakate | Anleitung und Plakate fertig – **Test in UEFN offen** |
| 2–10 | siehe `docs/00-machbarkeit-und-architektur.md` | noch nicht begonnen |

## Inhalt

- `docs/00-machbarkeit-und-architektur.md` – was in UEFN/Verse geprüft möglich ist, offene
  Punkte, Architektur, verbindliche Fähigkeitenliste
- `docs/schritt-01-arena.md` – Klick-für-Klick-Anleitung für die Arena
- `assets/plakate/` – 8 eigene Meme-Plakate (PNG, 1024 × 1024)
- `assets/plakate_uebersicht.png` – Vorschau aller Plakate
- `tools/plakate_erzeugen.py` – erzeugt die Plakate neu (Texte dort änderbar;
  benötigt Python 3 mit Pillow)

UEFN läuft nur unter Windows: Das Bauen im Editor und alle Tests passieren auf deinem PC.
Verse-Dateien kommen ab Schritt 4 in diesen Ordner und werden von dort in das UEFN-Projekt
kopiert.
