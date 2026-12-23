# MaidLash_N7-Grand-Service_1.0.6: A particle effect that crashes the game

**Careful:** Expected to crash the game the first time the effect plays, for a player with the mod. Do not install it.

**What was done to it:** In particles/abilities/lash/lash_final_strike_cast_cable.vpcf_c, moved C_OP_RopeSpringConstraint from m_Constraints to m_Operators.

**In game:** the game stops. It loads. Another mod with a function moved this way crashed the game in particles.dll the moment its effect ran.

**A mod manager should:** refuse. It ends the match for the player.

**How we know:** seen in game with another mod that had the same done to it.

**What Magician says:** It says M083.
