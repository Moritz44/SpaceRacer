# City 2 für neue Strecken

Im Unreal Content Browser liegen die Bausteine unter `/Game/SpaceRacer/Environment/City2`.

1. Für dieselbe Mittagssonne die Karte `L_CivicDaylight` duplizieren. Sie enthält nur Sonne, Sky Light, Sky Atmosphere, Himmelskuppel, Höhennebel und Post Process Volume. Für eine vorhandene Karte diese sechs Actors gemeinsam kopieren. Doppelte Sonnen und überlappende globale Post Process Volumes vermeiden.
2. `SM_Block0` bis `SM_Block3` in einem Raster von 10.700 cm setzen. In City 2 liegt der Ursprung der Blöcke auf Z = −8.790 cm. In 90°-Schritten drehen, damit die Straßen anschließen. Block 0 hat Parkbuchten, Block 1 einen Park, Block 2 niedrige Gebäude und Block 3 weniger Details für die Ferne.
3. Die Türme `SM_Meridian`, `SM_Halo`, `SM_Cascade`, `SM_Wave`, `SM_Helix` und `SM_Facet` auf freie Plätze setzen. Der Fußpunkt liegt 90 cm über dem Blockursprung. `SM_SkyGarden` ist eine erhöhte Terrasse. Für Dekoration das Collision Preset `NoCollision` verwenden.
4. Für die Fahrbahn `DA_City2` beim `BP_TrackSpline` als Track Style auswählen. `MI_Asphalt` steuert die Fahrbahnoberfläche. `M_Civic` nutzt die RGB-Werte der Vertex Colors als Grundfarbe und Alpha als Roughness. Für eigene Änderungen an gemeinsam genutzten Assets zuerst eine Kopie anlegen.

Die sechs Türme sind in `Civic.blend` einzeln editierbar. In Blender entspricht eine Einheit einem Meter. `build.py` erzeugt die Ausgangsmodelle und die Geometriedaten neu und überschreibt beim Ausführen die gleichnamigen Dateien im eigenen Ordner.
