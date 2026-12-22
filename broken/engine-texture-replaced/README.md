# One of the engine's own default textures, replaced by accident

A black picture at the path of the shading texture that thousands of materials fall back on. Compilers leave such files beside a mod's own.

**In game:** Every material that names this file for its shading gets the black one. How much that shows depends on the material.

**The player sees:** Some heroes the mod has nothing to do with lose the bright side of their clothes and look darker. Others, and the street, look the same.

**A manager should:** clean up and install. Leave out everything under materials/default/ and the rest of the mod works

**How we know:** seen in game on build 6916. Haze's jacket had lost its lit side: its brightness fell from 106 to 61, on a scale to 255, against a session without this mod. Wraith, Infernus, Celeste and the street looked the same with and without it.

## Files

- `engine-texture-replaced.zip`
  - `pak61_dir.vpk`

In the paks:

- `pak61_dir.vpk`
  - `materials/default/default_ao_tga_559f1ac6.vtex_c`

## How it was made

From a compiled texture of our own, 4 x 4 and black. It sits at an engine default's path, and its pixels are different.

## What Magician says

- M071 replaces-engine-default (error)
- M090 shared-file (warning)
