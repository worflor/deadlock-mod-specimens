# MaidLash_N7-Grand-Service_1.0.6: An effect whose picture was left out

**What was done to it:** Took out materials/maid_lash/fx/glove_glint.vtex_c, which particles/abilities/lash/lash_pull_weapon_buff.vpcf_c and 2 more ask for.

**In game:** Something is drawn, and it is wrong. The effect runs, and the picture it draws with does not load.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** Another mod with the same done to it, OfficialLightStick_1.0.0/sprite-left-out, was looked at on build 6942. The stick and its badge show. The handle stays one flat dark red and never lights in the badge's colour. The game's log says the file was not found. This pak was not looked at.

**What Magician's linter says:** It reports M030.
