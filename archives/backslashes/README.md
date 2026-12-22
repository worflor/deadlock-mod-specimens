# Backslashes between folders

A good pak at addons\pak89_dir.vpk. Some older Windows tools write zips this way.

**In game:** The pak is a normal one.

**The player sees:** 89 on Wraith's second ability.

**A manager should:** install. Treat both slashes as folders. On Linux a plain unzip leaves one file called addons\pak89_dir.vpk

**How we know:** seen in game on build 6916. The pak taken out of the zip showed its icon.

## Files

- `backslashes.zip`
  - `addons\pak89_dir.vpk`

In the paks:

- `pak89_dir.vpk`
  - `panorama/images/hud/abilities/wraith_teleport_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. The entry's name has a backslash where the zip format asks for a forward slash.

## What Magician says

- nothing
