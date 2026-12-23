# LashGreySweatpants_1.0.6: A material whose colour texture was left out

**What was done to it:** Took out materials/lash_grey_sweatpants/lash_body_ext_color_png_231638e9.vtex_c, which materials/lash_grey_sweatpants/lash_body_ext.vmat_c asks for.

**In game:** Something is drawn, and it is wrong. The material loads and its texture does not. What it covers is drawn wrong or not at all.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** This pak was put in the game on build 6947. A strip of bright pink and black shows above the waistband at the back, where the skin should be. The rest of him is as it was made. The game's log says the file was not found.

**What Magician's linter says:** It reports M030.
