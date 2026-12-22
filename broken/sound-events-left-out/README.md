# A sound event file with most of its events missing

Wraith's sound event file, holding one event of the many the game's own has.

**In game:** The file replaces Valve's whole. Events it lacks are gone.

**The player sees:** Wraith's gun and footsteps make no sound.

**A manager should:** install with a warning. It loads, and the player loses sounds that matter in a fight

**How we know:** seen in game on build 6916. Wraith fired and the sound log had no shot. In another session without this mod, the same script logged every shot.

## Files

- `sound-events-left-out.zip`
  - `pak55_dir.vpk`

In the paks:

- `pak55_dir.vpk`
  - `soundevents/hero/wraith.vsndevts_c`
  - `sounds/specimens/bell.vsnd_c`

## How it was made

From a compiled sound event file and tone of our own. Every event but Wraith.CardTrick.Cast was left out.

## What Magician says

- M063 sound-cue-reduced (warning)
