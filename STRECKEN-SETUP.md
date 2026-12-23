# SpaceRacer – Aufbau neuer Strecken

## Neue Karte anlegen

1. Dupliziere `L_City` im Unreal Content Browser. Behalte den vorhandenen `PlayerStart` und setze ihn mittig über ein gerades, durchgehendes Startsegment in Fahrtrichtung.
2. Lass in den World Settings den GameMode Override auf None. Der Projektstandard BP_RaceMenuGameMode öffnet das Menü auch beim direkten Kartenstart. Erst BP_RaceMenuController → StartSelectedRace übergibt BP_RaceGameMode und die Fahrzeug-ID an Open Level. Der PlayerController leitet Eingaben über `BPI_Racer` an `BP_HoverRacerPawn` weiter. Der GameMode wählt die Strecke. Wenn mehrere Strecken vorhanden sind, kannst du die Rennstrecke explizit mit `RegisterTrack` festlegen.
3. Nutze `BP_TrackSpline` mit `DA_TrackStyle_Default` oder einer eigenen Instanz von `PDA_TrackStyle`. Setze die Spline und die Segmenttypen `Open`, `Walled` oder `Gap`. Neige die Spline-Punkte für Steilkurven und Loopings. Setze `bClosedLoop` nur bei einem geschlossenen Kurs.
4. Die erzeugten Fahrbahnsegmente brauchen `Query and Physics` und müssen `HoverSurface` blockieren. Dekorationen lassen `HoverSurface` passieren. Wähle je nach Strecke, ob der Racer an offenen Rändern herunterfahren darf.

Unter `Track Edges` im Streckenstil lassen sich `OpenEdgeModule` und `BarrierModule` austauschen. Die Modelle verwenden wie die Fahrbahn +X als Längsachse, Y=0 als Mittellinie und `GuideSourceWidth` als Vorlagenbreite. `BP_TrackSpline` übernimmt Neigung und Skalierung vom jeweiligen Fahrbahnstück. Ein leeres Mesh-Feld blendet das jeweilige Randmodul aus. Die Kollision bleibt auf den Fahrbahn- und Wandmodellen, und `Gap` erzeugt keine Randmodule.

## Wiederverwendbare Fahrlogik

Beim Spielstart lädt Unreal die integrierte Welt `/Engine/Maps/Entry` mit `BP_RaceMenuGameMode`. Das Startmenü `Blueprints/UI/BP_RaceMenuHUD` lädt Karteneinträge und den Fahrzeugkatalog aus `Data/Menu`. Lege für eine zusätzliche Rennstrecke eine Instanz von `PDA_TrackMenuEntry` an, trage den Kartenpfad ein und ergänze den Eintrag im `DA_RaceMenuCatalog` sowie in der Liste der zu paketierenden Maps. Der Menü-Controller gibt die gewählte Fahrzeug-ID beim Kartenwechsel weiter. Der Spieler-Pawn liest in InitializeVehicle → ApplyRacerModel die Option Racer und setzt VehicleMesh aus dem Feld ExteriorMesh des Katalogeintrags. Ohne Katalogeintrag bleibt die Garage leer. Für neue Fahrzeuge je eine PDA_VehicleMenuEntry-Instanz mit eindeutiger VehicleId, ExteriorMesh, Preview, Stats, PawnClass, Title und Summary in DA_RaceMenuCatalog → Vehicles eintragen.

| Funktion | Zuständigkeit |
|---|---|
| Hover und Springen | `AC_HoverPhysics` und `BP_HoverRacerPawn`. Auf flachen Abschnitten springt der Racer frei. Vor steilen und invertierten Segmenten folgt der kürzere Sprung der lokalen Streckennormale und setzt auf derselben Fahrbahn auf. |
| Landung und Bandenkontakt | Der Pawn erhält bei Landungen die Bewegung entlang der Fahrbahn. An Banden gleitet er entlang der Kontaktfläche und verliert je nach Aufprallwinkel Tempo. |
| Airbrakes, Flips und Drift | `AC_Airbrakes` für Z/X, `AC_SideFlip` für Q/E und `AC_Drift` für V. Fahrzeugwerte liegen in `DA_Racer_Default`. |
| Boost und Boost-Pads | Platziere `BP_BoostPad` bündig auf einem festen Fahrbahnsegment. Beim Überfahren gibt es einen sofortigen Impuls und zwei Sekunden höheres Tempolimit. Shift steuert weiterhin Boost und den animierten Düsenstrahl. |
| Laser und Raketen | `AC_Weapons` und die Projektil-Blueprints. Der eigene Racer und seine Projektile ignorieren sich gegenseitig. Streckenobjekte und fremde Fahrzeuge sind weiterhin Trefferziele. |

Die normalen Sprungparameter und die kürzere Variante für geneigte Strecken werden im Fahrzeug-Data-Asset eingestellt. `JumpMinTrackUpZ` und `JumpPreviewTime` bestimmen, wann die geneigte Variante greift. `BankedJumpHeight` und `BankedJumpDuration` bestimmen ihre Höhe und Dauer. Neue Karten verwenden dieselben Blueprints und profitieren automatisch von diesen Korrekturen.

## Sonderstrecken und Schnelltest

- `L_City` ist die Referenz für offene Ränder, Banden, Boost-Pads, Lücken und den Looping.
- `BP_HoverRacerPawn` aktiviert in `AcquireTrack` über `Is Player Controlled` auf jeder Strecke die freie Lenkung des Spielers mit `AC_FreeSteering`. Neue Karten brauchen kein Tag für die Steuerung. Die KI behält ihre Spline-Führung. Als gemeinsame Basis dient `DA_Racer_Default`. A/D oder der linke Stick ändern die Fahrtrichtung. Mit V driftest du und lenkst mit A/D oder dem Stick gegen. Die Werte für Lenkrate, Haftung, Neigung und Spline-Hilfe stehen im Fahrzeug-Data-Asset. Die Einstellung `bAllowTrackExit` erlaubt das Abkommen von offenen Rändern.
- `L_City_XL` ist rund 20,11 km lang. Nach der ersten Sprunglücke ersetzt eine rund 1,08 km lange Röhre zwei normale Fahrbahnsegmente. Markiere diese Segmente als `Gap`, damit dort weder Fahrbahn noch Randmodule in die Röhre ragen. Der Spline-Actor benötigt zusätzlich den Tag `TubeTest`. Stelle auf dem Röhren-Actor Einfahrt, Beginn der Rückführung, Ausfahrt, Radius und Lenkrate passend zum Mesh ein. Fahre mittig in die Röhre ein und halte A oder D für den Umlauf. Die Rückführung bringt den Racer vor der Ausfahrt zum Scheitel zurück. Pro Karte wird derzeit eine gerade, in Welt-+X verlaufende Röhrenpassage unterstützt.
- Prüfe jede neue Fahrstrecke mit einem Schuss während der Fahrt, einem Sprung über jede Lücke, einer Fahrt entlang der Bande und einem Sprung in der Steilkurve oder im Looping, falls vorhanden.

## Gemeinsame Fahrzeugeffekte
Neue Modelle im DA_RaceMenuCatalog verwenden BP_HoverRacerPawn. ApplyRacerModel tauscht nur das Außenmodell aus. DriftSparks bleibt an VehicleMesh. AC_VehicleEffects → SetDriftSparks schaltet die Funken bei bHeld UND bDrifting ein und bei Freigabe oder Reset aus. BP_LaserBolt und BP_LaserRocket tragen jeweils LaserStreaks. Keine Effektkopien pro Fahrzeug anlegen. Die kollisionsfreien Meshes liegen unter Meshes/VFX. Intensität, Geschwindigkeit und Länge der Bewegung stehen in Materials/Masters/M_Streaks_*.

## Retro Minimal HUD
BP_RaceMenuController steuert die Navigation. Race und Tracks öffnen dieselbe Streckenauswahl. Garage setzt City voraus und bietet den Wechsel über Strecken an. Settings schaltet V-Sync für die Sitzung. BP_RaceMenuHUD liest RoutePreview und Summary aus PDA_TrackMenuEntry. Bei Layoutänderungen die Draufsicht, DistanceKm, Difficulty und den Anzeigetext Summary aktualisieren. Die Übersicht stammt aus 513 Spline-Stützstellen je Karte. Die Fahrzeugbalken lesen MaxSpeed, Acceleration und BoostMaxSpeed aus Stats.
BP_BoostHUD zeigt Runde, laufende Rundenzeit, beste Runde und Gesamtzeit. Die Rangberechnung bleibt offen. AC_Weapons setzt ActiveWeaponLabel beim Schießen. Der einzelne Slot zeigt die zuletzt verwendete Waffe.

## Respawn und Absturzschutz

- Alle Modelle auf BP_HoverRacerPawn verwenden AC_Respawn. Der PlayerController leitet IA_Respawn (R) über BPI_Racer → RequestRespawn weiter. Für eine sofortige Rücksetzung ziehe BP_RespawnKillZone aus Blueprints/Track unter eine Absturzkante und passe den Trigger an. Halte Start, reguläre Flugbahnen und Landungen frei.
- PollRecovery → ObserveSurface liest alle 0,05 s den Hover-Kontakt. LastSafeTrackDistance speichert die letzte sichere Spline-Distanz in cm. Die Röhrenfahrt behält den letzten sicheren Punkt vor der Einfahrt. Bei 1,5 s ohne Kontakt prüft die Komponente seitlichen Abstand und Höhe relativ zur Strecke. Flug im Streckenkorridor ist bis MaximumFlight (6,5 s) möglich. Prüfe längere Sprünge gesondert.
- ResolveSafeTarget → CheckRoad prüft ab 15 m hinter dem letzten sicheren Kontakt rückwärts in 5-m-Schritten bis 400 m. Die Entfernung bleibt mindestens null. GetTrackTransform liefert die Ausrichtung. Nur befahrbare Flächen dürfen HoverSurface blockieren. Der lokale Up-Vektor bestimmt die Prüfrichtung und den Höhenversatz. Bei fehlendem Treffer bleibt der zuletzt geprüfte Transform oder der Start als Rückfallposition.
- Nach Set Actor Transform setzt ResetMovement die Bewegung zurück. Die Steuerung bleibt aktiv. BeginRecoveryGrace → EndRecoveryGrace schützt eine Sekunde vor Schaden. RestoreSolidContact wartet bei überlappenden Fahrzeugen mit der Blockierung bis zur Trennung. Fahrzeuge nutzen den Pawn-Kanal. Fahrbahn und Leitplanken müssen andere Objektkanäle verwenden.
- Kurztest je neuer Strecke: R nach dem Start, offener Rand, reguläre Sprünge und R kurz nach einer Lücke. Kontrolliere Position und Rollwinkel in Steilkurven und Loopings. Teste Killzonen separat.

## Runden und Zeitmessung

- In BP_RaceGameMode unter Class Defaults → Race legt TotalLaps die Rundenanzahl fest (Standard 3, mindestens 1). Event BeginPlay → InitializeRace → StartRace startet die Messung mit Get Game Time in Seconds. Ein Timer aktualisiert die Anzeige. CompleteLap liest beim Zieleinlauf die Spielzeit erneut.
- Pro Karte genau eine Ziellinie mit BP_Checkpoint und CheckpointIndex 0 platzieren. Die übrigen Tore in Fahrtrichtung fortlaufend ab 1 nummerieren. City, City XL und Salt Works verwenden 1 bis 5. Beim Umbau der Strecke die Tore manuell mitversetzen. Lokales +X zeigt vorwärts, +Z entlang der Fahrbahnnormale. CheckpointTrigger muss die volle Breite abdecken.
- BP_Checkpoint → Event ActorBeginOverlap prüft Spieler, Ausrichtung und Respawn-Status. BP_RaceGameMode → ValidateCheckpoint ignoriert falsche Reihenfolge und verfrühte Zieldurchfahrten. Nach dem letzten gültigen Tor zählt die nächste Zieldurchfahrt.
- LAP zeigt die laufende Runde. TIME zeigt CurrentLapTime. BEST zeigt BestLapTime des laufenden Rennens. LastLapTime und LapTimes speichern die letzten Durchfahrten. RACE zeigt CurrentRaceTime. FinishRace beendet die Wertung und stoppt die Uhr. Das Fahrzeug bleibt fahrbar.

## Fahrzeuglackierung
DA_RaceMenuCatalog enthält Falcon, Manta und Viper. Für weitere Lackierungen in Data/Menu ein DA_Paint_*_Standard duplizieren, PaintTitle, FinishMaterial und PaintPreview setzen und im jeweiligen DA_Vehicle_* unter Paints ergänzen. Index 0 ist die Standardlackierung. Das Material belegt Slot 0 des Außenmodells. Die Garage zeigt Standard und drei direkt anklickbare Farbfelder aus Paints[1] bis Paints[3]. HullColor und AccentColor bestimmen die Felder. Ein Klick auf den Lacknamen schaltet durch alle Einträge. PaintPreview zeigt die lackierte Außenansicht. Die Materialinstanzen unter Materials/Vehicles erben M_RacerLivery mit den Parametern Hull, Bow, Tip, Stripe, Stern und Fins. Cockpit und Lüftungen behalten ihre ursprünglichen Farben. BP_RaceMenuController → CyclePaint reicht die Auswahl per Paint an BP_HoverRacerPawn → ApplyRacerModel für diese Fahrt weiter. Alle Lackierungen nutzen TwinExhaust am gemeinsamen Pawn. AC_VehicleEffects steuert die Schubstrahlen bei aktivem Boost und den kürzeren Drift-Boost. Ohne Boost bleiben die Strahlen aus.

## Fun Park (Teststrecke)

L_FunPark ist ein geschlossener Kurs mit 16,59 km. Der Start führt nach 0,5 km in die rechts befahrbare offene Galerie. Mit D über die rechte Wand zur Decke fahren. Von km 1,25 bis 1,75 trennt eine freie Gerade die links offene Galerie vom geschlossenen 360°-Tunnel. Dieser reicht von km 1,75 bis 3,25. Bei km 3,25 beginnt die Brücke. Es folgen Twist, halber Looping, diagonale Abfahrt, seitlicher Looping, Gegengerade und überhöhte Zielkurve.

### Abschnitte wiederverwenden
1. Einen BP_TrackSection aus Blueprints/Track platzieren. Als Definition ein DA_FP_* aus Data/TrackSections wählen. Das Construction Script belegt Road mit Surface und FinishMaterial. Die Geometrie liegt unter Meshes/Track/FunPark.
2. Im BP_TrackAssembler die platzierten Actors in Fahrreihenfolge unter Sections eintragen. AssembleSections setzt den ersten Eingang auf den Assembler und jeden folgenden auf den vorigen Ausgang. Entry und Exit sind lokale Transforms in cm. Die lokale X-Achse zeigt in Fahrtrichtung, Z vom Belag weg.
3. Für Varianten das Data Asset duplizieren. SectionType und Variant kategorisieren den Abschnitt. Length, Width, Radius, Bank, Twist, OpenEdges und WallHeight beschreiben das fertige Mesh. Eine neue Form erfordert ein passendes Mesh und aktualisierte Anschlüsse.
4. Der Assembler platziert die Oberfläche. Den BP_TrackSpline für Führung und Rennfortschritt sowie die Checkpoint-Tore separat an die Strecke anpassen. Fun Park nutzt eigene Kollisionsflächen mit HoverSurface und deaktivierter Spline-Vorschau. GAP unterdrückt hier die zweite Fahrbahn.
5. Nur die Teststrecke trägt das Tag FunPark. BP_HoverRacerPawn übernimmt im Zweig TransportPark den Weg aus ForwardStep und SideStep. AC_ParkRide berechnet pro Bewegungsschritt die lokale Normale und den Kontaktpunkt. AC_HoverPhysics hält den Abstand. Die Kamera folgt der Fahrzeugrotation. Im Prototyp begrenzen RoadLimit und die Galeriewinkel das Ausfahren über den Rand. Bei anderer Tunnelposition oder anderem Radius die Parameter der Komponente anpassen. Standardkarten behalten ihren bisherigen Bewegungszweig.

## Streckenbauer im Unreal Editor

1. Zum Ausprobieren L_BuilderLab öffnen und „TRACK BUILDER / Guide“ im Outliner wählen. Play startet auf dieser Karte direkt das Rennen. Für eigene Layouts zuerst die Karte duplizieren.
2. Die Komponente Guide auswählen. Einen Punkt mit der Maus verschieben, mit Alt und Ziehen einen weiteren anlegen oder per Rechtsklick einen Spline-Punkt einfügen. Die Tangenten beeinflussen die Richtung am Anschluss. TrackSpline ist die berechnete Fahrspur.
3. Den Actor wählen und in Details nach Specials suchen. Die Nummer des Array-Eintrags entspricht dem Guide-Punkt, beginnend bei 0. Bei Bedarf mit + Einträge hinzufügen. None lässt den Punkt frei. Zum Beispiel an Index 3 DA_Twist auswählen. Der Baustein startet am Punkt, übernimmt seine Ausrichtung und verbindet seinen Ausgang mit dem nächsten Guide-Punkt. Die Vorschau wird beim Bearbeiten aktualisiert. Strg+Z macht eine Änderung rückgängig.
4. Nach Einfügen oder Löschen von Guide-Punkten die Indizes in Specials prüfen. Ein Baustein verschiebt nachfolgende Guide-Punkte nicht. Genug Abstand lassen, besonders hinter einem halben Looping, dessen Ausgang zurückzeigt. Vor dem Tunnel und nach dem Tunnel eine gerade Verbindung vorsehen.
5. Editor Length und Editor Height sind Faktoren für die Spezialabschnitte. Editor Twist addiert Grad, Profile Width legt die gemeinsame Breite in cm fest (6000 bis 24000). Die frühere Höhenvorgabe Gap Apex steuert die Flugbahn nicht mehr. AC_ParkRide.GapImpulse gibt beim Verlassen einer Sprungrampe einen einmaligen Impuls. Closed Loop schließt die Fahrspur. Bei offenem Ende ist die Karte zum Entwerfen gedacht. Vor dem Rennen schließen. Panel Length beeinflusst die Auflösung und den Aufwand beim Ändern der Vorschau.
6. Individuelle Varianten unter Data/TrackSections/Builder durch Duplizieren eines DA_* erstellen. Length Factor, Height Factor und Extra Twist anpassen, danach in Specials zuweisen. Die gespeicherten Frames beschreiben die lokale Form. Die Steuerung nutzt Tunnel Mode 1 für eine offene Galerie und 2 für eine geschlossene Röhre. Gap From bis ausschließlich Gap Until markiert die Lücke. Die Sprunghilfe gilt nur in diesem Abschnitt. Für komplett neue Formen passende Frames anlegen.
7. BP_TrackBuilder erbt von BP_TrackSpline. Das Construction Script baut Führung und Kollisionsflächen. Es gibt keinen zusätzlichen Tick. AC_ParkRide übernimmt die lokalen Oberflächendaten beim Fahren. Die fünf BP_Checkpoint und das Ziel nach größeren Änderungen von Hand auf die neue Fahrspur versetzen. Die Karte ist eine Editor-Testkarte und steht außerhalb der normalen Streckenauswahl.

### Freies Lenken und Sprünge in Innenröhren
Die Abstimmung liegt in DA_Racer_Default. FreeSplineAssist steuert die Kurvenhilfe, FreeYawReturn die Rückstellung, FreeSideGain und FreeSideSpeed den Seitenversatz. TransportPark dreht die Fahrzeugnase um die lokale Normale, während TrackForward und TrackRight die Bezugsachsen der Strecke bleiben. An der Bande baut der Racer nach außen gerichtete Lenkung ab. CarryAcrossPortal übernimmt die Bewegung am Übergang. Beim Ausfahren richtet FlyPark den Racer auf. Die Schwerkraft wirkt wieder nach unten, die Fluggeschwindigkeit bleibt beim Wechsel erhalten.
Leertaste startet einen Sprung. Ein zweiter Tastendruck in der Luft gibt genau einen weiteren Impuls. Neue Sprünge werden nach Bodenkontakt oder Respawn freigegeben. AC_HoverPhysics.TryJump verwaltet die freie Flugphase. AirControlStrength und FreeAirSteering stehen beide auf 1. In der Innenröhre misst AC_ParkRide.LocateInFlight die Lage relativ zur Rohrwand. FlyPark bewegt den Racer mit der seitlichen Steuerung und der beim Absprung übernommenen Vorwärtsrichtung. Der nächste Streckenpunkt dient während des Flugs als Bezug für Messungen. In Steilkurven und Loopings bleibt der kürzere lokale Sprung mit einem zweiten Impuls erhalten. Bei einem verfehlten Abschnitt bleibt ein Respawn möglich.
Die Fun-Park-Module verwenden MI_Road_Analog aus City. Texturkoordinaten verlaufen längs der Fahrbahn und am Tunnelumfang. Die Standarddarstellung nutzt FXAA ohne Bewegungsunschärfe.

## Präzisionsboost in Fun Park

BP_SideRing, BP_BankedRing und BP_ZigzagRings verwenden BP_PrecisionRing. Die lichte Breite bleibt für alle Fahrzeuge bei 1056 cm bei 672 cm lichter Höhe. Die Auswahl der Manta vergrößert den Ring nicht. Den Actor ohne zusätzliche Skalierung platzieren. Lokales +X ist die Durchflugrichtung und +Z zeigt von der Oberfläche weg. Die 27 Ringe liegen nur in L_FunPark. Die drei versetzten Ringe auf der Gegengeraden bilden die Zickzackfolge.

DA_Racer_Default enthält RingOpeningWidth, RingHalfHeight, RingClearance, PadSpeedImpulse und PadBoostDuration. AC_Boost.TestRingPass prüft den zurückgelegten Weg über den Kanal PrecisionBoost und wertet in lokalen Ringkoordinaten Durchflüge in beiden Richtungen aus. Ein seitliches Streifen genügt nicht. Der Boost läuft über BPI_Racer.PadBoost und AC_Boost.StartPadBoost, getrennt vom manuellen Schub und dessen Hitze. BP_BoostPad kann unabhängig davon im Editor gesetzt werden.

## Anti-Boost-Felder auf allen Karten

`/Game/SpaceRacer/Blueprints/Track/BP_AntiBoostField` aus dem Content Browser auf die Strecke ziehen. Bei Skalierung 1 liegt der Ursprung 193 cm über der Fahrbahnmitte des Feldes. Lokales +X entlang der Strecke und +Z senkrecht zur Fahrbahn ausrichten. Für weitere Felder den Actor duplizieren.

`SpeedLoss` (Float) bestimmt pro Instanz den Anteil der verlorenen Geschwindigkeit. Der Standardwert 0,5 halbiert das Tempo. `BP_HoverRacerPawn → CheckAntiBoost` erkennt Spieler und NPCs in beiden Fahrtrichtungen über den Kanal `AntiBoost`. Zum Test einmal durch die Mitte und einmal außen vorbeifahren. Nur die Durchfahrt soll das Tempo einmalig reduzieren.

## Fahrtrichtung und Runden

AC_FreeSteering.AdvanceSteering erlaubt ganze Drehungen. W beschleunigt in Blickrichtung. Das Vorzeichen von ForwardFactor bestimmt den Fortschritt entlang der Spline. Kontrollpunkte ab 1 nummerieren und die lokale X-Achse nach vorn ausrichten. Die Ziellinie hat Index 0. BP_RaceGameMode.DirectionalGate zählt die Reihe 1 bis N oder N bis 1. Der erste gültige Kontrollpunkt legt die Richtung für diese Runde fest. Die Ziellinie muss in derselben Richtung überquert werden. Itemreihen und Boost-Ringe benötigen keine Kopien für die Gegenrichtung.

## KI und Barrikaden

Bei neuen Barrikaden die Kollisionsform am Hindernis unter Collision Presets auf Custom stellen. Für Collision Enabled mindestens Query Only aktivieren und unter Trace Responses für AIBarrier die Option Block wählen. Bewegliche Teile brauchen eine mitbewegte Kollisionsform. Die Fahrzeugkollision bleibt separat konfiguriert.

BP_RacerAIController → ConsiderDodge prüft Fahrweg, freie Seiten und Streckenrand. Reaction bestimmt den Vorlauf, Precision beeinflusst die Wahrscheinlichkeit. BPI_Racer → RequestFlip erhält für links −1 und für rechts +1. Zum Test eine schmale Barrikade auf einer Geraden platzieren und seitlich eine Spur freilassen.

## Ausfahrbare Hindernisse und Laser

Die Actors aus Blueprints/Track mit lokalem X in Fahrtrichtung und dem Ursprung auf der Fahrbahn platzieren. Die Laser sind für 60 m breite Geraden ausgelegt. BP_RisePillar und BP_RiseBarrier nutzen CycleSeconds für eine volle Bewegung und StartPhase für den Versatz in Teilen eines Zyklus. Bei mehreren Hindernissen immer eine Fahrspur frei lassen.

BP_TwinLaser und BP_LaserCrossing haben tiefe Strahlen zum Überspringen. BP_LaserHigh lässt rechts Platz. BP_WallLeft, BP_WallCenter und BP_WallRight haben feste Öffnungen von links nach rechts in Fahrtrichtung. Unterschiedliche Varianten hintereinander platzieren. Die Boxen reagieren auf TrackMechanic und AIBarrier. Das Actor-Tag StopBeam löst den einmaligen Stopp aus, RoadBlock hält das Fahrzeug vor einer aktiven Säule an.
