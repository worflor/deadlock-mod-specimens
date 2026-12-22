# Two mods for the same file

Two icons for the same ability.

**In game:** The pak with the lower number wins.

**The player sees:** 74 on Vindicta's ability. The other mod does nothing.

**A manager should:** install with a warning. Say which one will show, and let the player swap the numbers

**How we know:** seen in game on build 6916. With both in, the icon showed the lower number.

## Files

- `icon-a.zip`
  - `pak74_dir.vpk`
- `icon-b.zip`
  - `pak75_dir.vpk`

In the paks:

- `pak74_dir.vpk`
  - `panorama/images/hud/abilities/hornet/hornet_crow_psd.vtex_c`
- `pak75_dir.vpk`
  - `panorama/images/hud/abilities/hornet/hornet_crow_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. Both paks hold the same path, with different pictures.

## What Magician says

- nothing

**Where that falls short:** No rule fires. `magician lint` prints a line that the second file is shadowed, and `magician install --status` lists shared paths, but neither is a finding a program can read by code.
