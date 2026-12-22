# A file whose first bytes are in the pak's directory

A good icon with its first 1,000 bytes kept in the pak's list of files and the rest in the usual place. Valve's paks do this. Few mod tools do.

**In game:** The game puts the two pieces together.

**The player sees:** 65 on Bebop's fourth ability.

**A manager should:** install. A tool that skips the preload bytes will call the file corrupt. The file is fine

**How we know:** seen in game on build 6916. The icon showed its number.

## Files

- `bytes-in-the-directory.zip`
  - `pak65_dir.vpk`

In the paks:

- `pak65_dir.vpk`
  - `panorama/images/hud/abilities/bebop/bebop_hyper_beam_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. 1,000 bytes of preload data.

## What Magician says

- nothing
