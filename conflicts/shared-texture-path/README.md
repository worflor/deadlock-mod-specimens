# Two mods whose textures got the same name

One mod for Haze's body and one for her guns. They replace different files of the game, and each brings a texture that its maker called stripes_color.png in the same folder.

**In game:** Both materials load, and both get the texture of the lower-numbered pak.

**The player sees:** The guns wear the body's teal and sand. Their maker chose plum and blue.

**A manager should:** install with a warning. The mods only collide on a file neither page mentions. Name it, and say which mod will look wrong

**How we know:** seen in game on build 6916. With both in, the guns were teal and sand, like the body.

## Files

- `striped-body.zip`
  - `pak78_dir.vpk`
- `striped-guns.zip`
  - `pak79_dir.vpk`

In the paks:

- `pak78_dir.vpk`
  - `materials/specimens/stripes_color_png_c77f66cc.vtex_c`
  - `models/heroes_staging/haze/materials/hazev2.vmat_c`
  - `models/heroes_staging/haze/materials/hazev2_vmat_g_tnormalroughness_ca7c5992.vtex_c`
  - `models/heroes_staging/haze/materials/hazev2_vmat_g_tnproutlinemask_2b2ebb3f.vtex_c`
- `pak79_dir.vpk`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun.vmat_c`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun_vmat_g_tnormalroughness_ca7c5992.vtex_c`
  - `models/heroes_staging/haze_v2/materials/haze_v2_gun_vmat_g_tnproutlinemask_2b2ebb3f.vtex_c`
  - `materials/specimens/stripes_color_png_c77f66cc.vtex_c`

## How it was made

From two compiled materials with a texture each, our own. The two textures have one path and different pictures.

## What Magician says

- nothing

**Where that falls short:** No rule fires, as in conflicts/same-file.
