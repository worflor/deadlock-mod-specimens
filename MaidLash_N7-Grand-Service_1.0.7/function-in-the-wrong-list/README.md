# MaidLash_N7-Grand-Service_1.0.7: A particle effect that crashes the game

**Careful:** It is expected to crash the game the first time the effect plays. Do not install it.

**What was done to it:** In particles/abilities/lash/lash_final_strike_cast_cable.vpcf_c, moved C_OP_RopeSpringConstraint from m_Constraints to m_Operators.

**In game:** The game crashes. The mod loads, and the game stops in particles.dll the moment the effect plays.

**A mod manager should** refuse it. It ends the match for the player.

**How we know:** Another mod with the same done to it, MaidLash_N7-Grand-Service_1.0.6/function-in-the-wrong-list, was looked at on build 6947. The skin loads, and the game closed on his ultimate. Its log says "Function "C_OP_RopeSpringConstraint" not found while loading particle system", and the crash is in particles.dll. This pak was not looked at.

**What Magician's linter says:** It reports M083.
