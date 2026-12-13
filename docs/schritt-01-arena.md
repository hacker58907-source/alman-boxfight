# Schritt 1 – Die Arena bauen

Ziel: eine schlichte, quadratische Boxfight-Arena mit Holzboden, Holzwänden und Meme-Plakaten.
Noch kein Verse-Code, keine Spawns, keine Barriere – das kommt in Schritt 2 und 3.

Zeitaufwand: etwa 30–45 Minuten.

## Maße (bitte so übernehmen, spätere Schritte bauen darauf auf)

| Was | Wert | Warum |
| --- | --- | --- |
| Grundfläche | **8 × 8 Kacheln** (40,96 m × 40,96 m) | genug Platz für bis zu 8 Spieler, ohne dass es leer wirkt |
| Wandhöhe | **4 Etagen** | Spieler dürfen max. 2 Etagen hoch bauen; 4 Etagen Wand verhindern, dass jemand über die Wand springt oder hinaussieht |
| Plakate | auf der **3. Wandetage** (über der Bauhöhe) | dort können Spielerbauten sie nie verdecken, sie sind von überall sichtbar |
| Lage | mindestens **10 Kacheln** entfernt von der späteren Starterinsel | die Starterinsel kommt in Schritt 2 |

1 Kachel = 512 cm. Die Arena muss genau auf dem Fortnite-Baugitter liegen, sonst halten die
Bauteile der Spieler nicht am Boden.

## A. Neues Projekt anlegen

1. UEFN starten → **New Project** → Vorlage **Blank** (leere Insel) wählen.
2. Projektname: `AlmanBoxfight`. **Create**.
3. Speichern: **Strg + S**. Das machst du ab jetzt nach jedem Unterschritt.

## B. Gitter einstellen

1. Oben rechts: **Window → World Settings** öffnen.
2. Dort **Editor Cell Snap** einschalten. Damit rasten Bauteile (Building Actors) auf das
   Fortnite-Gitter ein.
3. In der Viewport-Leiste oben die Raster-Schrittweite (Symbol mit dem Gitter) auf **512**
   stellen, solange du Boden und Wände setzt.

## C. Holzboden (8 × 8)

1. **Content Browser** öffnen (Strg + Leertaste).
2. Im Ordner **Fortnite** nach Bauteilen suchen: in die Suche `floor` eingeben und dann ein
   **Holz**-Bodenteil wählen. Am einfachsten findest du passende Holzteile in den
   **Galleries** (Suche: `gallery`), viele Galerien enthalten Boden, Wand und Treppe im
   gleichen Holzstil. Den genauen Namen kann ich dir nicht sicher nennen, weil er sich
   zwischen UEFN-Versionen ändert – wichtig ist nur: **Holz** und **Building Actor**
   (im Details-Panel steht dann eine Building-Kategorie).
3. Das erste Bodenteil in den Viewport ziehen. Im **Details**-Panel die Position auf
   **X = 0, Y = 0, Z = 0** setzen.
4. Teil markieren, **Alt** gedrückt halten und mit dem Pfeil zur Nachbarkachel ziehen → Kopie.
   So eine Reihe aus 8 Teilen bauen.
5. Die ganze Reihe markieren (Strg + Klick) und mit **Alt** 7-mal nach hinten kopieren, bis
   8 × 8 Teile liegen.
6. Von oben (Taste **Alt + J** bzw. die Top-Ansicht) prüfen: keine Lücken, keine doppelten
   Teile übereinander.

## D. Holzwände (4 Etagen hoch)

1. Ein **Holz-Wandteil** aus derselben Galerie wählen.
2. An die Außenkante des Bodens setzen; es rastet auf der Kachelkante ein.
3. Mit **Alt**-Ziehen eine Reihe aus 8 Wandteilen bauen, dann die Reihe 3-mal nach oben
   kopieren → 4 Etagen.
4. Diese 4 × 8 Wand für die anderen drei Seiten kopieren und um **90°** drehen
   (Taste **E**, beim Drehen rastet es in 90°-Schritten ein).
5. Ecken von innen prüfen: Es darf keine Lücke geben, durch die man schauen oder schießen kann.

Kein Dach: Die Arena bleibt oben offen, das ist bei Boxfights üblich. Die Bauhöhe begrenzen
wir in Schritt 3.

## E. Insel-Einstellungen für eine unzerstörbare Arena

Damit Spieler nur ihre eigenen Bauten zerstören, nicht deinen Boden und deine Wände
(so stellt Epic es in der eigenen Boxfight-Anleitung ein):

1. Im **Outliner** das Gerät **IslandSettings** suchen und anklicken.
2. Im Details-Panel (Suchfeld nutzen) einstellen:

| Einstellung | Wert |
| --- | --- |
| Allow Building | **No Traps** |
| Environment Damage | **Player Built Only** |
| Building Can Destroy Environment | **No** |
| Structure Damage | **All** |
| Fall Damage | **Off** (Standard, prüfen) |
| Glider Redeploy | **Off** |

Alles Weitere (Material, Spielerzahl, Respawn) stellen wir in den späteren Schritten ein.

## F. Plakate einbauen

Die fertigen Plakate liegen im Projektordner unter `alman-boxfight/assets/plakate/`
(8 Stück, je 1024 × 1024 Pixel). Eine Vorschau ist `assets/plakate_uebersicht.png`.

### F1. Bilder importieren

1. Im Content Browser einen Ordner `Plakate` anlegen (Rechtsklick → **New Folder**).
2. Die 8 PNG-Dateien aus dem Windows-Explorer in diesen Ordner ziehen.
3. Eine Textur doppelt anklicken und prüfen: **Texture Group** = *World* (nicht *UI*),
   **Never Stream** = aus. Bei 1024 × 1024 sollte alles passen. Falls UEFN eine Textur rot
   markiert: Rechtsklick → **Conform Texture**.

### F2. Material pro Plakat

1. Im Ordner `Plakate`: Rechtsklick → **Material**, Name z. B. `M_Plakat_01`.
2. Material doppelt anklicken. Die Textur `01_ruhezeit` aus dem Content Browser in das
   Material-Fenster ziehen.
3. Den weißen Ausgang **RGB** der Textur mit **Base Color** des großen Material-Knotens
   verbinden.
4. Optional: einen Konstant-Knoten (Taste **1** + Klick) mit Wert **0.8** an **Roughness**
   hängen, damit das Plakat nicht glänzt.
5. **Save**. Für die anderen 7 Plakate: Material im Content Browser duplizieren (Strg + D)
   und nur die Textur austauschen.

### F3. Plakat an die Wand hängen

1. Eine flache Fläche erzeugen: Oben **Selection Mode → Modeling Mode → Create → Box**
   (Größe ca. 300 × 300 × 2 cm) oder ein flaches Schild-Prop aus dem Content Browser nehmen.
2. Im Details-Panel unter **Materials** das Material `M_Plakat_01` einsetzen.
3. Das Plakat auf der **Innenseite** einer Wand platzieren, mittig in der **3. Etage**
   (Unterkante ca. 8,5 m über dem Boden). Mit der Raster-Schrittweite **8** an die Wand
   heranschieben, damit es bündig sitzt und nicht in der Wand verschwindet.
4. Pro Wand 2 Plakate → 8 Plakate insgesamt.
5. Das Plakat sollte keine Kollision brauchen; falls es eine hat, im Details-Panel
   **Collision → NoCollision** wählen, damit Schüsse nicht daran hängen bleiben.

## G. Test (bitte durchführen und mir melden)

1. Oben **Launch Session** → Fortnite startet, dann **Start Game**.
2. Prüfen und mir kurz zurückmelden:
   - [ ] Boden und Wände sind Holz und lückenlos.
   - [ ] Du kannst auf dem Boden bauen (Wand, Boden, Rampe) und editieren.
   - [ ] Deine eigenen Bauten lassen sich zerstören, Arena-Boden und Arena-Wände **nicht**.
   - [ ] Alle 8 Plakate sind lesbar und nicht verzerrt.
   - [ ] Die Plakate sind auch dann sichtbar, wenn du 2 Etagen hoch baust.
3. Falls etwas nicht klappt: einen Screenshot oder den genauen Text der Fehlermeldung
   (unten im Fenster **Output Log**) an mich.

Wenn alles passt, geht es mit **Schritt 2 – Starterinsel, Spawnpunkte, Teleport** weiter.
