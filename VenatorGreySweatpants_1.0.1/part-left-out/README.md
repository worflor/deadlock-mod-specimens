# VenatorGreySweatpants_1.0.1: Half of a pak in two files

**What was done to it:** Split the pak into its list, pak16_dir.vpk, and its files, pak16_000.vpk. Left the second out.

**In game:** The game looks as if the mod were not there. The pak's list points into a file that is not there, so the game can't read anything in it.

**A mod manager should** refuse it. Half of the download is missing, and nothing here puts it back.

**How we know:** It follows from how the files work. This pak was not looked at in game.

**What Magician's linter says:** It can't read the pak: bad vpk: pak16_000.vpk is missing: this pak is only the list, and materials/venator_grey_sweatpants/ghost_gun.vmat_c is in that part of it.
