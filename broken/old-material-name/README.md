# A material that worked before build 6909

Haze's body in stripes with a pink outline, its colour stored under the name the game used until build 6909.

**In game:** The game no longer reads the old name, and uses the shader's own near-black. The rest of the material still works.

**The player sees:** The stripes are right. The outline is black, and the maker chose pink.

**A manager should:** install with a warning. It is still worth wearing. The player should know that an update broke a colour and that the maker has to compile it again

**How we know:** seen in game on build 6916. Haze wore the new colours, and her outline was black where the material sets pink. In another session the working material, with the new name, drew it pink.

**Builds:** Fine up to 6897, wrong from 6909, when 37 inputs of the game's main material shader got a 1 at the end of their names. A mod nobody touched broke that day.

## Files

- `old-material-name.zip`
  - `pak52_dir.vpk`

In the paks:

- `pak52_dir.vpk`
  - `materials/specimens/stripes_color_png_c77f66cc.vtex_c`
  - `models/heroes_staging/haze/materials/hazev2.vmat_c`
  - `models/heroes_staging/haze/materials/hazev2_vmat_g_tnormalroughness_ca7c5992.vtex_c`
  - `models/heroes_staging/haze/materials/hazev2_vmat_g_tnproutlinemask_2b2ebb3f.vtex_c`

## How it was made

From the material of works/recoloured-material, in other stripes. The outline's colour is called g_vSolidOutlineTint. Since 6909 the game reads g_vSolidOutlineTint1.

## What Magician says

- M150 material-param-unread (warning)
