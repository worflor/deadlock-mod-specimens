# A pak renamed to .zip

The file ends in .zip and is a VPK.

**In game:** The pak is a normal one once it has its name back.

**The player sees:** 92 on Shiv's ability.

**A manager should:** clean up and install. Read the first four bytes. A VPK starts 34 12 AA 55 and a zip starts PK

**How we know:** seen in game on build 6916. The same pak, named pak92_dir.vpk, showed its icon.

## Files

- `pak-called-zip.zip`

In the paks:

- `pak92_dir.vpk`
  - `panorama/images/hud/abilities/shiv/shiv_bloodletting_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. The file's extension.

## What Magician says

- nothing

**Where that falls short:** `magician init` says it is not a zip. It could say that it is a pak.
