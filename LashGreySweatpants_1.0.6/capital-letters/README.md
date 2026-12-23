# LashGreySweatpants_1.0.6: Capital letters in a path

**What was done to it:** Renamed models/heroes_wip/lash/lash.vmdl_c to models/heroes_wip/lash/Lash.vmdl_c.

**In game:** Only part of what was installed shows. The game looks paths up in lowercase and never finds this one. It shows its own file there, and the rest of the mod works.

**A mod manager should** clean it up and install it. It can also install it with a warning. Lowercase every path in the pak and it works.

**How we know:** This pak was put in the game on build 6942. Lash is in his own clothes with his own gauntlet, and still stands with his hand on his hip, which is the skin's pose. The model is lost and the rest of the skin is not.

**What Magician's linter says:** It reports M001.
