# Two mods with an identical file

Two mods that ship the same file, byte for byte. Mods built from one template often do.

**In game:** Whichever is read, the result is the same.

**The player sees:** 76 on Shiv's fourth ability.

**A manager should:** install. Compare the bytes before calling it a conflict. The checksums in the two paks are enough

**How we know:** seen in game on build 6916. The icon showed 76 with both in.

## Files

- `mod-a.zip`
  - `pak76_dir.vpk`
- `mod-b.zip`
  - `pak77_dir.vpk`

In the paks:

- `pak76_dir.vpk`
  - `panorama/images/hud/abilities/shiv/shiv_killing_blow_psd.vtex_c`
- `pak77_dir.vpk`
  - `panorama/images/hud/abilities/shiv/shiv_killing_blow_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. Both paks hold the same path and the same bytes.

## What Magician says

- nothing
