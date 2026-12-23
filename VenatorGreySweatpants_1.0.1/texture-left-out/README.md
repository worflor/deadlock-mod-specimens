# VenatorGreySweatpants_1.0.1: A material whose colour texture was left out

**What was done to it:** Took out materials/venator_grey_sweatpants/sweatpants_terry_color_png_4106b221.vtex_c, which materials/venator_grey_sweatpants/sweatpants_terry.vmat_c asks for.

**In game:** Something is drawn, and it is wrong. The material loads and its texture does not. What it covers is drawn wrong or not at all.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** Another mod with the same done to it, OfficialLightStick_1.0.0/texture-left-out, was looked at on build 6947. Easy to miss: the piece it covers is the end of the handle, inside his fist, and a few bright pink pixels show between his fingers. The game's log says the file was not found. This pak was not looked at.

**What Magician's linter says:** It reports M030.
