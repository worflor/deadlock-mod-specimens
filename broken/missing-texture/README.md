# A material whose texture was left out

Haze's backpack with a material that names a texture that is not in the pak.

**In game:** The material loads and its texture does not.

**The player sees:** A backpack in bright pink and black.

**A manager should:** refuse. A piece is missing, and only the maker has it

**How we know:** seen in game on build 6916. The backpack was bright pink and black, and the console said 'Falling back to error texture!'. Steam was not told that anything is corrupt.

## Files

- `missing-texture.zip`
  - `pak51_dir.vpk`

In the paks:

- `pak51_dir.vpk`
  - `models/heroes_staging/haze/materials/haze_backpack.vmat_c`
  - `models/heroes_staging/haze/materials/haze_backpack_vmat_g_tnormalroughness_ca7c5992.vtex_c`
  - `models/heroes_staging/haze/materials/haze_backpack_vmat_g_tnproutlinemask_2b2ebb3f.vtex_c`

## How it was made

From a compiled material of our own. The texture it names was left out of the pak.

## What Magician says

- M030 dangling-ref (error)
