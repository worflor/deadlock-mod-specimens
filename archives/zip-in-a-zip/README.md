# A zip inside the zip

The mod's zip holds another zip, and the pak is in that one.

**In game:** The pak is a normal one.

**The player sees:** 91 on Shiv's ability.

**A manager should:** clean up and install. Open one zip further and no more, with the same limits on size as the first

**How we know:** seen in game on build 6916. The pak taken out of the inner zip showed its icon.

## Files

- `zip-in-a-zip.zip`
  - `the-actual-mod.zip`
  - `README.txt`

In the paks:

- `pak91_dir.vpk`
  - `panorama/images/hud/abilities/shiv/shiv_flash_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. The pak is one archive further in.

## What Magician says

- nothing

**Where that falls short:** `magician init` finds no pak and does not say that there is a zip to open.
