# VenatorGreySweatpants_1.0.0: A model whose material was left out

**What was done to it:** Took out materials/venator_grey_sweatpants/ghost_gun.vmat_c, which models/heroes_wip/priest/priest.vmdl_c asks for.

**In game:** Something is drawn, and it is wrong. The model loads and one of its materials does not. Everything it covered is bright red.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** This pak was put in the game on build 6942. The skin shows, and the gun in his right hand is solid bright red from every side. The game's log says the file was not found.

**What Magician's linter says:** It reports M030.
