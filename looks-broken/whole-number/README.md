# A whole number where a decimal belongs

Haze's guns with a glow whose strength was written as 2, so it was stored as an integer. The game's materials store it as a decimal.

**In game:** The game reads the integer as a decimal.

**The player sees:** Haze's guns glow pink.

**A manager should:** install. Nothing is wrong with it

**How we know:** seen in game on build 6916. The guns glowed pink.

## Files

- `whole-number.zip`
  - `pak66_dir.vpk`

In the paks:

- `pak66_dir.vpk`
  - `materials/specimens/stripes_color_png_c77f66cc.vtex_c`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun.vmat_c`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun_vmat_g_tnormalroughness_ca7c5992.vtex_c`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun_vmat_g_tnproutlinemask_2b2ebb3f.vtex_c`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun_vmat_g_tselfillummask_2b2ebb3f.vtex_c`

## How it was made

From a compiled material and texture of our own. g_flSelfIllumScale1 is among the material's integers.

## What Magician says

- nothing
