# SpaceRacer – Aufbau neuer Strecken

## Neue Karte anlegen

1. Dupliziere `L_TrackEditor` im Unreal Content Browser. Behalte den vorhandenen `PlayerStart` und setze ihn mittig über ein gerades, durchgehendes Startsegment in Fahrtrichtung.
2. Behalte `BP_RaceGameMode` als GameMode. Der PlayerController leitet Eingaben über `BPI_Racer` an `BP_HoverRacerPawn` weiter. Der GameMode wählt die Strecke. Wenn mehrere Strecken vorhanden sind, kannst du die Rennstrecke explizit mit `RegisterTrack` festlegen.
3. Nutze `BP_TrackSpline` mit `DA_TrackStyle_Default` oder einer eigenen Instanz von `PDA_TrackStyle`. Setze die Spline und die Segmenttypen `Open`, `Walled` oder `Gap`. Neige die Spline-Punkte für Steilkurven und Loopings. Setze `bClosedLoop` nur bei einem geschlossenen Kurs.
4. Die erzeugten Fahrbahnsegmente brauchen `Query and Physics` und müssen `HoverSurface` blockieren. Dekorationen lassen `HoverSurface` passieren. Wähle je nach Strecke, ob der Racer an offenen Rändern herunterfahren darf.

## Wiederverwendbare Fahrlogik

| Funktion | Zuständigkeit |
|---|---|
| Hover und Springen | `AC_HoverPhysics` und `BP_HoverRacerPawn`. Auf flachen Abschnitten springt der Racer frei. Vor steilen und invertierten Segmenten folgt der kürzere Sprung der lokalen Streckennormale und setzt auf derselben Fahrbahn auf. |
| Landung und Bandenkontakt | Der Pawn erhält bei Landungen die Bewegung entlang der Fahrbahn. An Banden gleitet er entlang der Kontaktfläche und verliert je nach Aufprallwinkel Tempo. |
| Airbrakes, Flips und Drift | `AC_Airbrakes` für Z/X, `AC_SideFlip` für Q/E und `AC_Drift` für V. Fahrzeugwerte liegen in `DA_Racer_Default`. |
| Boost und Boost-Pads | Platziere `BP_BoostPad` bündig auf einem festen Fahrbahnsegment. Beim Überfahren gibt es einen sofortigen Impuls und zwei Sekunden höheres Tempolimit. Shift steuert weiterhin Boost und den animierten Düsenstrahl. |
| Laser und Raketen | `AC_Weapons` und die Projektil-Blueprints. Der eigene Racer und seine Projektile ignorieren sich gegenseitig. Streckenobjekte und fremde Fahrzeuge sind weiterhin Trefferziele. |

Die normalen Sprungparameter und die kürzere Variante für geneigte Strecken werden im Fahrzeug-Data-Asset eingestellt. `JumpMinTrackUpZ` und `JumpPreviewTime` bestimmen, wann die geneigte Variante greift. `BankedJumpHeight` und `BankedJumpDuration` bestimmen ihre Höhe und Dauer. Neue Karten verwenden dieselben Blueprints und profitieren automatisch von diesen Korrekturen.

## Sonderstrecken und Schnelltest

- `L_AnalogCity` ist die Referenz für offene Ränder, Banden, Boost-Pads, Lücken und den Looping.
- `L_TubePractice` verwendet `AC_TubeRide` mit einer geraden, an der Welt-X-Achse ausgerichteten Röhre und dem Strecken-Tag `TubeTest`. Dupliziere für eine weitere Röhrenübung diese Karte. Für versetzte, gedrehte oder gebogene Röhren muss die Röhrenlogik auf die neue Geometrie angepasst werden.
- `L_RacerAI` zeigt den KI-Racer. Die Sprungfenster des aktuellen KI-Controllers beziehen sich auf die Distanzen dieser Strecke. Passe sie für neue Layouts an und teste eine vollständige Runde.
- Prüfe jede neue Fahrstrecke mit einem Schuss während der Fahrt, einem Sprung über jede Lücke, einer Fahrt entlang der Bande und einem Sprung in der Steilkurve oder im Looping, falls vorhanden.
