# A checksum that does not match

A good icon whose entry in the pak states another checksum. Paks edited by hand look like this.

**In game:** The game does not check it.

**The player sees:** 63 on Haze's fourth ability.

**A manager should:** install with a warning. It works as it is. A checksum that is off can also mean a damaged download, so compare it with the source when you can

**How we know:** seen in game with another mod that has the same fault. A pak made the same way with another mark on the icon and the same wrong checksum showed it, and the console said nothing about it.

## Files

- `wrong-checksum.zip`
  - `pak63_dir.vpk`

In the paks:

- `pak63_dir.vpk`
  - `panorama/images/hud/abilities/haze/haze_bullet_flurry_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. The entry's CRC-32 is 12345678. The file is whole.

## What Magician says

- M020 crc-mismatch (error)

**Where that falls short:** M020 calls this an error and says the engine may reject the file. The game loads it.
