# A particle effect that crashes the game

One part of the effect of Haze's fourth ability, with one of its functions in the wrong list.

> **Careful.** Crashes the game when a Haze in the match uses her fourth ability.

**In game:** It loads. The moment the effect runs, the game crashes in particles.dll.

**The player sees:** A crash to the desktop when a Haze uses her fourth ability.

**A manager should:** refuse. It ends the match for the player, and any Haze in the match can set it off

**How we know:** seen in game with another mod that has the same fault. Thirteen effects of another mod had this same function in the wrong list. The console said it was not found while loading, and particles.dll crashed the first time the ability played. The build was not noted. These files have not been run, on purpose.

## Files

- `particle-crash.zip`
  - `pak54_dir.vpk`

In the paks:

- `pak54_dir.vpk`
  - `materials/specimens/star.vtex_c`
  - `particles/abilities/haze/haze_bullet_flurry_cast_streak.vpcf_c`

## How it was made

From a compiled particle effect of our own. C_OP_WorldTraceConstraint is listed under m_Operators. It belongs under m_Constraints.

## What Magician says

- M083 particle-class-list (error)
