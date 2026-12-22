# An engine default texture, the same as Valve's

The compiler's own copy of a default texture, left in the pak. It is white, and so is Valve's.

**In game:** The game reads the copy and draws what it always drew.

**The player sees:** Nothing new.

**A manager should:** install. Compare the pixels before raising the alarm. broken/engine-texture-replaced is the same path with other pixels

**How we know:** from the files. Not seen in game yet. Every pixel, at every size, is the one in Valve's file, so there is nothing to see.

## Files

- `engine-texture-copied.zip`
  - `pak69_dir.vpk`

In the paks:

- `pak69_dir.vpk`
  - `materials/default/default_ao_tga_559f1ac6.vtex_c`

## How it was made

From a compiled texture of our own, 4 x 4 and white. It sits at an engine default's path, and its pixels are the same.

## What Magician says

- M071 replaces-engine-default (warning)
- M090 shared-file (warning)

**Where that falls short:** M090 warns that installing it changes the file for 259 heroes, abilities and items. M071 says in the same breath that the pixels are Valve's, and nothing changes.
