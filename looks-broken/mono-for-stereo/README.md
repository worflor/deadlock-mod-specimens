# A mono sound where the game's is stereo

A tone in one channel, in place of a sound that has two.

**In game:** The game reads each file's own format.

**The player sees:** A tone, at its right speed and pitch, when Haze throws her smoke bomb.

**A manager should:** install. Formats do not have to match

**How we know:** seen in game on build 6916. The game's sound log had the file start with the ability. That mono files play at their own speed and pitch was measured from a recording of test tones on build 6880.

## Files

- `mono-for-stereo.zip`
  - `pak67_dir.vpk`

In the paks:

- `pak67_dir.vpk`
  - `sounds/abilities/haze/haze_smoke_bomb_cast.vsnd_c`

## How it was made

From a compiled tone of our own. One channel. The game's file has two.

## What Magician says

- M065 sound-format-parity (note)
