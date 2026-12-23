# SpaceRacer – Übergabe für den nächsten Chat

## Einstieg

Stand 21.12.2026, nach **Röhrenoverhaul V1**. Die letzte Spieländerung ist abgeschlossen. Es gibt keinen offenen Implementierungsauftrag. Vor dem Weiterarbeiten `AGENTS.md`, diese Datei und bei Streckenarbeiten `STRECKEN-SETUP.md` lesen. Mit `git status -sb` und `git log -1 --oneline` neuere Änderungen prüfen. Die Übergabe beschreibt den genannten Stand. Bei Abweichungen die aktuellen Assets prüfen.

- Projekt unter `C:\Users\Mo\Documents\ChatGPT\SpaceRacer\SpaceRacer.uproject`, Unreal Engine **5.9** auf Windows. Inhalt unter `Content/SpaceRacer/`, in Unreal `/Game/SpaceRacer/`.
- Privates GitHub-Repository [Moritz44/SpaceRacer](https://github.com/Moritz44/SpaceRacer), Branch `main`, Commit `65bf71fb4be1810ec28b9e1ddf07cc774ea5096e`, Tag `Roehrenoverhaul-V1`. Vor Anlage dieser Datei war der Arbeitsbaum sauber. Die Übergabe selbst ist eine spätere lokale Ergänzung.
- Letztes geprüftes Backup im Nachbarordner `..\SpaceRacer-Backups\Checkpoint Röhrenoverhaul V1 20261221-041852-977.zip`. 361 Dateien, ZIP-SHA-256 `CC404D28721F4EA1C88246B93F2100B7728E1AD20C6EF792C73F9E93AD990978`. Alle früheren Checkpoints dauerhaft behalten, auch bei Wiederherstellungen. Neue ZIPs eindeutig benennen, entpacken und alle Dateihashes vergleichen.
- Deutsch und Englisch verstehen. Antworten auf Deutsch bevorzugt, sehr kurz, nur wesentliche Änderungen, Tests und Probleme. Nutzer ist Blueprint-Anfänger und möchte direkte Umsetzung und echte Tests. Bei Erklärungen englische Node-Namen und Pin-Verbindungen verwenden.

## Verbindliche Architektur

**Blueprints only, kein C++, keine Chaos Vehicles, kein Visual Studio.** Editor-Automatisierung wurde zur Erstellung von Blueprint-Assets verwendet. Spiellogik bleibt in Blueprints. Keine zweite Fahrphysik oder kartenspezifischen Pawn-Kopien. Einstellwerte in Data Assets, Strukturen oder exponierten Variablen. Events, Interfaces und Timer bevorzugen. Kontinuierliche Bewegung und Hover dürfen gezielt pro Frame aktualisiert werden.

| Bereich | Einstieg und Zuständigkeit |
|---|---|
| Menü | Standardstart über Engine Entry und `Blueprints/Core/BP_RaceMenuGameMode`. `BP_RaceMenuController → StartSelectedRace` öffnet die Strecke mit Renn-GameMode, Racer und Paint. `Blueprints/UI/BP_RaceMenuHUD`, `Data/Menu/DA_RaceMenuCatalog`. Keine Menü-Rennkarte anlegen. |
| Rennen | `BP_RaceGameMode` registriert die Spline, erstellt Startfeld, verwaltet Zeiten, Richtung, Kontrollpunktreihenfolge, Runden und Platzierung. `BP_Checkpoint` meldet Durchfahrten. Standard 3 Runden. `Blueprints/UI/BP_BoostHUD` zeigt Position, Runde, Zeiten, Geschwindigkeit, Boost, Hitze und einen Item-Slot. |
| Eingabe | `BP_RacerPlayerController` nutzt Enhanced Input und `Input/IMC_Racer`. Befehle über `Blueprints/Interfaces/BPI_Racer` an den besessenen Pawn. |
| Fahrzeug | `Blueprints/Vehicles/BP_HoverRacerPawn` koordiniert Bewegung und Komponenten. `Data/DA_Racer_Default` und `PDA_VehicleStats` für Fahrwerte. Falcon, Manta und Viper verwenden gemeinsame Logik. `ApplyRacerModel` liest Fahrzeug und Lackierung aus dem Katalog. |
| Komponenten | `Blueprints/Components/` enthält `AC_FreeSteering`, `AC_HoverPhysics`, `AC_ParkRide`, `AC_TubeRide`, `AC_Drift`, `AC_Airbrakes`, `AC_SideFlip`, `AC_Boost`, `AC_Respawn`, `AC_ChaseCamera`, `AC_VehicleEffects`, `AC_VehicleAudio`, `AC_Weapons`, `AC_ItemSlot` und `AC_SplineFlight`. |
| KI | `BP_RacerAIController` gibt dieselben Fahrbefehle wie der Spieler. `AC_RaceAwareness` prüft Abstände und freie Überholseiten. `Data/Drivers/PDA_DriverProfile` mit Sprinter, Kurvenspezialist, Aggressor, Techniker und Allrounder. GameMode weist Profile zu. `BP_TrackSpline.OpponentCount` 0–5, Fun Park standardmäßig 5. |

## Steuerung und Mechaniken

W beschleunigt, A/D lenken, Z/X Luftbremsen, V Drift mit 1,5 s Bonusboost bei Erfolg, Shift manueller Boost mit Hitze, Q/E seitliche Rollen, Leertaste Sprung und Doppelsprung, C Kamera, R manueller Respawn. Boost und Rollen auch in der Luft. Linksklick blauer Laser, Rechtsklick orange Laserrakete. Taste 1 aktiviert einmalig das gehaltene Item über `IA_UseItem`. Mine, Rocket A, Torpedo B, Gravity Well und Phase Shift sind fertige Items. Gravity Well und Phase Shift wurden vom Nutzer im Spiel geprüft und funktionieren. Streckenboost ist hitzeunabhängig. Keine langen permanenten Düsenstrahlen. DualSense-Funktion wurde zuletzt nicht verifiziert.

## Karten und aktueller Schwerpunkt

Im Projekt liegen `L_City`, `L_City_XL`, `L_SaltWorks`, `L_FunPark`, `L_BuilderLab` und `L_IceOrbit`. Vorhandene Maps und Menüeinträge unterscheiden. Manche Menü-Assets tragen noch AnalogCity im Namen. Haupttestkarte ist **L_FunPark**. Andere Maps nur bei entsprechendem Auftrag ändern.

- Fun Park ist eine geschlossene Runde von ca. **21,09 km**. Lokale Spline-Distanzen in cm. Halboffene Galerie 50.000–200.000, geschlossene 360°-Röhre 250.000–550.000. Radius 3.000 cm. Rückgerade, Kontrollpunkte, Ringe und Itemreihen wurden mitversetzt. Frühere Längen und Testzeitpunkte sind überholt.
- `BP_TrackSpline` liefert die Fahrreferenz. `BP_TrackAssembler` verbindet 15 `BP_TrackSection`-Abschnitte über Entry/Exit. Daten in `Data/TrackSections` und `Environment/PolarAurora`, Übergangsmeshes in `Meshes/Track/Transitions`. `TransitionLength` am Assembler ist lokal, bei Maßstab 0,5 entsprechen 30.000 Einheiten 150 m. Profilgrenzen, Deko, Spline und Kollision nach Längenänderungen gemeinsam prüfen.
- **Kreisrunden Querschnitt bewahren.** Der frühere eckige Versuch wurde verworfen. Nur die Öffnungen laufen flach aus. Eisblau, Cyanleisten, leuchtende Innenringe, Deckenlichter. Stil Polar Aurora, helle minimalistische Sci-Fi-Architektur mit analogen, leicht abgenutzten Details. Keine Eispfeiler. Keine zusätzliche Skybox-Rotationsdämpfung.
- `AC_ParkRide → UpdateBuilderProfile / SamplePortal / FollowSurface / LocateInFlight`. Tag `BlendedPortals` aktiviert Übergangsabfragen. Im runden Hauptteil analytische Radialnormale nutzen, damit Dreiecksflächen keine Kameraruckler auslösen. An Einfahrten alle vier Grenzen prüfen, besonders am linken Galerierand nach Rundenwechsel. HoverSurface ist ein eigener Trace-Kanal.
- `BP_HoverRacerPawn → PlanFlightStep / FlyPark / CarryAcrossPortal` erhält die freie Steuerung. Bei Kurvensprüngen wird die Änderung der lokalen Achsen berücksichtigt. Beim Austritt aus der Röhre Flugimpuls beibehalten, keine magnetische Rückführung oder Teleports. Normale Kollisionen dürfen keinen vollständigen Bewegungsreset auslösen.
- `AC_Respawn → ObserveSurface / CheckFlightRecovery / RoadBelowFlight` prüft nach Kontaktverlust mögliche Landungen unter dem Fahrzeug, voraus und seitlich. Echter Absturz, Kill-Zone oder R lösen Rücksetzung aus. Eine Sekunde Schutz bei sofortiger Steuerbarkeit. Ältere Hinweise zur alleinigen Zeitgrenze nicht ungeprüft übernehmen.

## Start und Regressionstests

Für den normalen Menütest das Projekt öffnen und Play starten. Direkter Test ohne Menü aus PowerShell im Projektordner, nur wenn ein Spielstart gewünscht ist:

```powershell
& 'C:\Users\Mo\Epic Games\UE_5.9\Engine\Binaries\Win64\UnrealEditor.exe' "$PWD\SpaceRacer.uproject" '/Game/SpaceRacer/Maps/L_FunPark?game=/Game/SpaceRacer/Blueprints/Core/BP_RaceGameMode.BP_RaceGameMode_C?Racer=Falcon?Opponents=0' -game -windowed
```

Für KI-Tests `Opponents=1` oder `5`. Letzter Test mit fünf Gegnern über drei Runden ohne registrierten Respawn oder Blueprint-Laufzeitfehler. Wand-/Deckenfahrt bis 1.260 km/h, Kurvendoppelsprung, echter Absturz und linke Einfahrt in Runde zwei separat geprüft. Das subjektive Fahrgefühl bleibt vom Nutzer zu bewerten. Kein allgemeiner Nachweis für alle Maps, FPS und Eingabegeräte.

Bei Änderungen erneut prüfen: Startmenü und Skin-Übernahme, Galerie und Röhre in beide Richtungen, seitliche Einfahrt, Decke, Doppelsprung in Steilkurve, freie Landung, echte Abstürze, manueller Reset, Überholen, Ziellinie und HUD. Auf `Accessed None`, Compilerfehler und ungewollte Resets achten.

**Arbeitskopien:** `Intermediate/PortalLab` und `Intermediate/JumpQA` sind temporäre Testkopien. Maßgeblich ist das Hauptprojekt. Unter `Intermediate/` vorhandene Editor-Hilfen und Logs sind lokal und nicht versioniert. Alte Skripte können Karten überschreiben oder veraltete Maße enthalten. Vor Wiederverwendung prüfen. Frühere Vergleichslogs heißen `PreArc.log`, `ArcEdge.log`, `SmoothWall.log`, `EntryFix.log` und `GridRaceAirFix.log`. Bei größeren visuellen Änderungen zuerst in einer Kopie testen und echte Spielbilder vergleichen.

## Noch offen

Kein neuer Auftrag festgelegt. Boost-Soundmuster unter `Design/BoostSamples/` sind Entwürfe. Integration oder endgültige Wahl ist nicht bestätigt. Keine neuen Features, Commits oder Backups ohne passenden Auftrag beginnen.
