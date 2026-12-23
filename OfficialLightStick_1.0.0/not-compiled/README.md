# OfficialLightStick_1.0.0: A file without the _c at the end of its name

**What was done to it:** Renamed models/heroes_staging/magician_v2/magician.vmdl_c to models/heroes_staging/magician_v2/magician.vmdl.

**In game:** Only part of what was installed shows. The game asks for the name with _c and never looks at this one. It shows its own file there, and the rest of the mod works.

**A mod manager should** clean it up and install it. It can also install it with a warning. Its bytes are a compiled file, so the _c is all it lacks. Had they been a source file, only its maker could compile it.

**How we know:** Another mod with the same done to it, XOXOWitch_1.0.1/not-compiled, was looked at on build 6942. The witch is the game's own, with her cup of coffee where the phone should be. Her shots are still the skin's pink ones. This pak was not looked at.

**What Magician's linter says:** It reports M010.
