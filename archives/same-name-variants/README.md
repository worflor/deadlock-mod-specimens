# Two versions of a mod with the same pak name

A folder for each version. Both hold a pak84_dir.vpk.

**In game:** Either pak is a normal one.

**The player sees:** 01 or 02 on Mirage's ability, whichever was picked.

**A manager should:** install with a warning. Ask which one. A tool that unpacks both into one folder keeps the last and never says so

**How we know:** seen in game on build 6916. The first version showed 01. The second is the same kind of file and has not been installed.

## Files

- `same-name-variants.zip`
  - `Version One/pak84_dir.vpk`
  - `Version Two/pak84_dir.vpk`

In the paks:

- `pak84_dir.vpk`
  - `panorama/images/hud/abilities/mirage/mirage_tornado_psd.vtex_c`
- `pak84_dir.vpk`
  - `panorama/images/hud/abilities/mirage/mirage_tornado_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. Two different paks have one name, in two folders.

## What Magician says

- Version One: nothing
- Version Two: nothing
