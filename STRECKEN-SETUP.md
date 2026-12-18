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
- PollRecovery → ObserveSurface liest alle 0,05 s den Hover-Kontakt. LastSafeTrackDistance speichert die letzte sichere Spline-Distanz in cm. Die Röhrenfahrt behält den letzten sicheren Punkt vor der Einfahrt. Bei 1,5 s ohne Kontakt prüft die Komponente seitlichen Abstand und Höhe relativ zur Strecke. Flug im Streckenkorridor ist bis MaximumFlight (4 s) möglich. Prüfe längere Sprünge gesondert.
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
