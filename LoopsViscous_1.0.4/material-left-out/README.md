# LoopsViscous_1.0.4: A model whose material was left out

**What was done to it:** Took out materials/loops_viscous/fx/fx_cereal.vmat_c, which models/loops_viscous/fx/coin_loop_blue.vmdl_c and 18 more ask for.

**In game:** Something is drawn, and it is wrong. The model loads and one of its materials does not. Everything it covered is bright red.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** Another mod with the same done to it, XOXOWitch_1.0.1/material-left-out, was looked at on build 6942. The skin shows, and the flip phone beside her is solid bright red. The game's log says the file was not found. This pak was not looked at.

**What Magician's linter says:** It reports M030.
