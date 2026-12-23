# LashGhostGauntlet_1.0.2: A file without the _c at the end of its name

**What was done to it:** Renamed models/heroes_wip/lash/materials/lash_glove.vmat_c to models/heroes_wip/lash/materials/lash_glove.vmat.

**In game:** The game looks as if the mod were not there. The game asks for the name with _c and never looks at this one. It shows its own file there.

**A mod manager should** clean it up and install it. Its bytes are a compiled file, so the _c is all it lacks. Had they been a source file, only its maker could compile it.

**How we know:** Another mod with the same done to it, XOXOWitch_1.0.1/not-compiled, was looked at on build 6942. The witch is the game's own, with her cup of coffee where the phone should be. Her shots are still the skin's pink ones. This pak was not looked at.

**What Magician's linter says:** It reports M010.
