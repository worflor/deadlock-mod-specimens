# OfficialLightStick_1.0.0: Capital letters in a path

**What was done to it:** Renamed models/heroes_staging/magician_v2/magician.vmdl_c to models/heroes_staging/Magician_v2/magician.vmdl_c.

**In game:** Only part of what was installed shows. The game looks paths up in lowercase and never finds this one. It shows its own file there, and the rest of the mod works.

**A mod manager should** clean it up and install it. It can also install it with a warning. Lowercase every path in the pak and it works.

**How we know:** Another mod with the same done to it, VenatorGreySweatpants_1.0.0/capital-letters, was looked at on build 6947. Venator is in his own clothes with his own guns. This pak was not looked at.

**What Magician's linter says:** It reports M001.
