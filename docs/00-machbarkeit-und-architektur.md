# ALMAN BOXFIGHT – Machbarkeit und Architektur

Stand: 13.12.2026. Alles in diesem Dokument ist in zwei Gruppen geteilt:

- **Bestätigt**: in der offiziellen Epic-Dokumentation nachgelesen (Quelle angegeben).
- **Noch offen**: nicht bestätigt. Wird im jeweiligen Schritt geprüft, bevor Code dafür entsteht.

Wichtig vorab: UEFN läuft nur auf einem Windows-PC. Verse-Code kann nur dort kompiliert und
getestet werden. Ich schreibe Code und Anleitungen; das Einbauen, Kompilieren und Testen in
UEFN machst du auf deinem PC, und du meldest mir Fehlermeldungen oder Beobachtungen zurück.

## 1. Geprüfte Grundlagen

| Thema | Ergebnis | Status |
| --- | --- | --- |
| Baugitter | 1 Kachel = 512 UU (= 512 cm). Building Actors rasten auf das Fortnite-Gitter ein (World Settings → *Editor Cell Snap*). | Bestätigt ([Grid Snapping](https://dev.epicgames.com/documentation/fortnite/using-grid-snapping-in-unreal-editor-for-fortnite)) |
| Arena unzerstörbar, Spielerbauten zerstörbar | Insel-Einstellung *Environment Damage* = **Player Built Only**, *Building Can Destroy Environment* = **No**, *Structure Damage* = **All** (so macht es Epics eigene 1v1-Boxfight-Anleitung). | Bestätigt ([1v1 Box Fight](https://dev.epicgames.com/documentation/fortnite/design-a-1v1-box-fight-in-fortnite-creative), [Island Settings](https://dev.epicgames.com/documentation/fortnite/island-settings-in-unreal-editor-for-fortnite)) |
| Barriere am Rundenstart | *Barrier Device* mit Form *Hollow Box*: Spieler können schon bauen, bevor die Barriere fällt (Epics Box-Fight-Tutorial). | Bestätigt ([Box Fight 3](https://dev.epicgames.com/documentation/fortnite/box-fight-3-add-devices-in-unreal-editor-for-fortnite)) |
| Bauhöhe max. 2 Etagen | Es gibt **keine** Insel-Einstellung „maximale Bauhöhe“. Realistische Lösung: ein *Mutator Zone Device* oberhalb der 2. Etage mit *Allow Building* = **Off** und *Allow Editing* = **Yes**. Achtung: die Zone wirkt auf **Spieler, die sich darin befinden**, nicht auf Bauteile. Deshalb muss ihre Unterkante knapp unter der Lauffläche der 2. Etage liegen. Wird in Schritt 3 im Spiel getestet und ggf. mit einer zweiten Maßnahme ergänzt. | Gerät bestätigt ([Mutator Zone](https://dev.epicgames.com/documentation/fortnite/using-mutator-zone-devices-in-fortnite-creative)); Wirksamkeit **noch offen** |
| Plakate | Eigene PNG-Texturen sind erlaubt. Außerhalb der UI: Seitenlängen als Zweierpotenz (z. B. 1024 × 1024), max. 4096, Mipmaps an, *Never Stream* aus. | Bestätigt ([Textures Best Practices](https://dev.epicgames.com/documentation/fortnite/textures-best-practices-in-fortnite)) |
| Schaden erkennen | `fort_character` erbt von `damageable`. `DamagedEvent()` liefert `damage_result` mit genau diesen Feldern: `Target`, `Amount`, `Instigator : ?game_action_instigator`, `Source : ?game_action_causer`, `IsWeakpointDamage`. | Bestätigt ([damage_result](https://dev.epicgames.com/documentation/fortnite/verse-api/fortnitedotcom/game/damage_result)) |
| Zusatzschaden | `Damage(Args : damage_args)` mit `Instigator`, `Source`, `Amount` – so wird die Eliminierung dem richtigen Spieler gutgeschrieben. | Bestätigt ([damage_args](https://dev.epicgames.com/documentation/fortnite/verse-api/fortnitedotcom/game/damage_args)) |
| Fernbedienung | Das *Signal Remote Manager Device* hat `PrimarySignalEvent` und `SecondarySignalEvent`; beide liefern den `agent`, der die Fernbedienung (*Signal Remote*) benutzt hat. Damit ist „jeder Spieler nur seine eigene Fähigkeit“ sauber lösbar. | Bestätigt ([signal_remote_manager_device](https://dev.epicgames.com/documentation/fortnite/verse-api/fortnitedotcom/devices/signal_remote_manager_device)) |
| Unverwundbar schalten | `fort_character.SetVulnerability(Vulnerable : logic)` (z. B. für die Siegespräsentation). | Bestätigt (Verse-Digest) |

## 2. Die größte technische Hürde: Mammoth-Treffer erkennen

`damage_result` enthält **kein Feld für die Waffe**. `Source` ist laut Beschreibung „Player,
weapon, vehicle, etc.“, in der Praxis berichten Entwickler aber, dass dort meist der Spieler
(`fort_character`) steht. Eine Waffe lässt sich daraus also nicht sicher ablesen.

Mögliche Wege, die ich in Schritt 7 mit einem kleinen Testgerät in deiner UEFN-Version prüfe,
bevor ich die Fähigkeiten baue:

1. **Ausgerüstetes Item abfragen.** Das neue Itemization-API (`inventory_component` mit
   `GetEquippedItems()` und `EquipItemEvent`) existiert. Noch offen ist, ob man von einem
   `fort_character` an dieses Inventar kommt. Falls ja: Beim Treffer prüfen, ob der Angreifer
   gerade die Mammoth Pistol in der Hand hat. Das wäre die saubere Lösung.
2. **Ausweichlösung ohne Waffenerkennung.** Falls Weg 1 nicht geht, wird der Auslöser
   umgestellt, ohne das Spielgefühl zu verändern – zum Beispiel: Die Mammoth-Fähigkeit wird
   mit der Fernbedienung „scharf geschaltet“ (Sekundärsignal) und löst beim **nächsten**
   Spielertreffer innerhalb weniger Sekunden aus. Das ist zuverlässig, weil es nur bestätigte
   APIs benutzt. Das entscheiden wir gemeinsam, wenn das Testergebnis da ist.

Ich rate ausdrücklich **nicht** dazu, die Waffe am Schadenswert zu erraten: Kopftreffer,
Entfernung und Schild verändern die Werte, das wäre unzuverlässig.

## 3. Regeln, die ich im Fähigkeiten-Code fest einbaue

- **Kein One-Shot durch Fähigkeiten:** Der Zusatzschaden wird so begrenzt, dass der Gegner
  danach mindestens 1 Lebenspunkt behält (Leben + Schild werden vorher abgefragt). Die Mammoth
  Pistol selbst macht schon hohen Schaden; ohne diese Grenze könnten 65 Zusatzschaden zusammen
  mit einem Kopftreffer sofort eliminieren.
- **Kein Doppelauslösen:** Der eigene Zusatzschaden löst wieder ein `DamagedEvent` aus. Der
  Code markiert ihn und ignoriert ihn, sonst würde sich die Fähigkeit selbst auslösen.
- **Nur Spielertreffer zählen:** Ausgelöst wird nur, wenn `Target` ein anderer, lebender
  Spieler aus der laufenden Runde ist. Treffer auf Gebäude erzeugen gar kein Spieler-Event.
- **Cooldowns pro Spieler und Fähigkeit**, gespeichert in einer Tabelle (`[agent]`), die bei
  jedem Rundenende komplett geleert wird.
- **Jedes Event wird genau einmal abonniert** (beim Start des Geräts bzw. beim Betreten eines
  Spielers); Abos werden beim Verlassen beendet.

## 4. Fähigkeitsnamen (entschieden am 13.12.2026)

Für veröffentlichte Inseln gelten die *Fortnite Island Developer Rules*. Damit keine fremden
Marken verwendet werden, heißen zwei Fähigkeiten anders als im ersten Entwurf. Die Sprüche
bleiben gleich. Diese Tabelle ist ab jetzt die verbindliche Liste:

| Nr. | Name | Auslösung | Schaden (Ziel) | Cooldown | Spruch |
| --- | --- | --- | --- | --- | --- |
| 1 | STROMAUSFALL | Mammoth-Treffer | 55 | 35 s | „Sicherung raus!“ |
| 2 | GERICHTSVOLLZIEHER | Mammoth-Treffer | 65 | 45 s | „Das Urteil ist gefallen!“ |
| 3 | ALMAN-POWER | Mammoth-Treffer | 35 | 30 s | „Ich bin hier der Chef!“ |
| 4 | **ZUGVERSPÄTUNG** (vorher „Deutsche Bahn“) | Fernbedienung | max. 70 | 55 s | „Achtung, Verspätung!“ |
| 5 | BÖLLERALARM | Fernbedienung | max. 50 | 40 s | „Frohes Neues!“ |
| 6 | **HAUPTUNTERSUCHUNG** (vorher „TÜV-Kontrolle“) | Fernbedienung | max. 30 | 45 s | „Papiere bitte!“ |

Im Code stehen die angezeigten Namen an einer einzigen Stelle und sind schnell änderbar. Die
Plakate in `assets/plakate/` sind eigene Motive ohne Logos oder Marken.

## 5. Architektur

Ein einziges Verse-Gerät steuert alles; die übrigen Teile sind normale Verse-Klassen. Das hält
die Event-Abos an einer Stelle und verhindert doppelte Registrierungen.

```
alman_boxfight_device      (creative_device, im Level platziert, hält alle @editable-Geräte)
 ├─ round_manager           Phasen: Auswahl → Countdown (8 s) → Kampf → Sieg → Reset
 │                          genau ein laufender Ablauf (Schutz gegen Doppelstart)
 ├─ player_manager          aktive Spieler, Beitreten/Verlassen, wer lebt noch
 ├─ ability_catalog         die 6 Fähigkeiten als Daten (Name, Schaden, Cooldown, Spruch)
 ├─ ability_selection       pro Spieler 3 zufällige Pakete (je 1 Mammoth + 1 Fernbedienung)
 ├─ ability_runtime         Auslösen, Schadensgrenze, Cooldowns, Reset nach der Runde
 ├─ loadout_manager         Ausrüstung entfernen und neu vergeben (Item Granter)
 ├─ arena_manager           Teleport, Barriere an/aus, Bauhöhen-Zone, Arena-Reset
 └─ ui_manager              Auswahlkarten, Status, Countdown, HUD mit Cooldowns
```

## 6. Reihenfolge

Wie von dir vorgegeben, Schritt für Schritt. Jeder Schritt endet mit einem Test in UEFN, den
du durchführst und mir zurückmeldest:

1. **Arena** (Holzboden, Holzwände, Plakate) – *jetzt*, siehe `schritt-01-arena.md`
2. Starterinsel, Spawnpunkte, Teleport
3. Barriere, Bauphase, Bauhöhen-Zone (inkl. Test der Mutator-Zone)
4. FFA-Rundensystem 2–8 Spieler (erstes Verse-Gerät)
5. Paketauswahl (Verse-UI, wird dann gegen die Doku geprüft)
6. Loadout und HUD
7. Fähigkeiten (zuerst Test zur Mammoth-Erkennung, siehe Abschnitt 2)
8. Eliminierung, Zuschauer, Gewinner
9. Siegespräsentation, Rückkehr
10. Gesamttest mit mehreren Spielern
