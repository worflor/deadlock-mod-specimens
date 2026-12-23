# XOXOWitch_1.0.1: An effect whose other half was left out

**What was done to it:** Took out particles/weapon_fx/baba/coven_hotline_signal.vpcf_c, which particles/weapon_fx/baba/baba_muzzle_flash.vpcf_c asks for.

**In game:** Something is drawn, and it is wrong. The effect runs without the part that is missing.

**A mod manager should** install it with a warning. It can also refuse it. The rest of the mod works, and only its maker has the missing piece. A strict tool can refuse it.

**How we know:** It follows from how the files work. This pak was not looked at in game.

**What Magician's linter says:** It reports M030.
