# SpaceRacer project rules

Apply these rules to all Unreal Engine 5 gameplay work.

Keep all previous checkpoints indefinitely, including during restores. Create each checkpoint as a new, uniquely named ZIP in the sibling SpaceRacer-Backups folder. Never overwrite or delete earlier checkpoints. Verify each new archive by extracting it and comparing file hashes.

Accept German and English input. Respond in the user's current language and keep Unreal node names searchable. Follow the user's supplied references for design and implementation.

- Use Blueprints only. Never add C++ or require Visual Studio. Give beginner-friendly node flows with the owning Blueprint, graph, variable types, pin connections and a quick test.
- GameMode owns race rules, lap counting, race timing and checkpoint validation.
- PlayerController handles player input and passes commands to the possessed Pawn.
- Pawn owns vehicle movement and coordinates its attached components. Keep independent features in reusable Blueprint Actor Components, including hover physics, boost and overheat, respawn, audio and VFX.
- Store tunable values such as top speed, acceleration, hover height and steering sensitivity in Data Assets, Data Tables, structs or exposed variables. Avoid hardcoded tuning values on node pins.
- Prefer Custom Events, Timers and Blueprint Interfaces. Keep heavy logic off Event Tick. When continuous updates are necessary, explain why and limit the work to the responsible Blueprint.
