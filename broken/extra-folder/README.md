# The files sit one folder too deep

A good icon inside a folder named after the mod.

**In game:** No path matches one the game asks for.

**The player sees:** Valve's own icon.

**A manager should:** clean up and install. Drop the first folder when every path under it is one the game has

**How we know:** seen in game on build 6916. Bebop's ability kept Valve's icon.

## Files

- `extra-folder.zip`
  - `pak48_dir.vpk`

In the paks:

- `pak48_dir.vpk`
  - `my_mod/panorama/images/hud/abilities/bebop/bebop_sticky_bomb_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. Every path in the pak starts with my_mod/.

## What Magician says

- M031 orphan-new-file (warning)
- M073 texture-not-pow2 (warning)
