# LoopsViscous_1.0.3: A material whose colour texture was left out

**What was done to it:** Took out models/heroes_staging/viscous/materials/loops_kit_color_png_be19d204.vtex_c, which models/heroes_staging/viscous/materials/loops_kit.vmat_c asks for.

**In game:** Something is drawn, and it is wrong. The material loads and its texture does not. What it covers is drawn wrong or not at all.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** This pak was put in the game on build 6947. The collar of the helmet, the gloves and the cuffs are bright pink and black. The rest of the skin is as it was made.

**What Magician's linter says:** It reports M030.
