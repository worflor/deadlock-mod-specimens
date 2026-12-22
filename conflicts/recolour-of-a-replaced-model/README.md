# A recolour that a new model leaves unused

One mod replaces Celeste's star dagger with a gem that has a material of its own. The other recolours the dagger's own material.

**In game:** The game draws the gem with the gem's material and never asks for the other.

**The player sees:** The gem, in its own colours. The green mod does nothing.

**A manager should:** install with a warning. Comparing paths finds nothing here. Follow what the winning model names: a recolour it does not reach is not used

**How we know:** seen in game on build 6916. With both in, the gem placed in the sandbox kept its own colours.

## Files

- `gem-dagger.zip`
  - `pak80_dir.vpk`
- `green-dagger.zip`
  - `pak81_dir.vpk`

In the paks:

- `pak80_dir.vpk`
  - `materials/specimens/gem.vmat_c`
  - `materials/specimens/gem_color_png_1a0b1ac0.vtex_c`
  - `materials/specimens/gem_vmat_g_tnormalroughness_ca7c5992.vtex_c`
  - `models/abilities/unicorn_star_dagger.vmdl_c`
- `pak81_dir.vpk`
  - `materials/specimens/gem_green_png_fa7cf8bc.vtex_c`
  - `models/abilities/materials/unicorn_star_dagger.vmat_c`
  - `models/abilities/materials/unicorn_star_dagger_vmat_g_tnormalroughness_ca7c5992.vtex_c`

## How it was made

From the gem of works/prop-model, and a compiled material of our own. The two share no path. The first mod's model never names the material the second one changes.

## What Magician says

- M060 model-document-replaced (note)

**Where that falls short:** No rule fires. Magician has everything it needs to see that nothing reaches the second mod's material.
