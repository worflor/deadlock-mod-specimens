# A pak that is not called pakNN_dir.vpk

A good pak named after the mod.

**In game:** The game mounts pak01_dir.vpk to pak99_dir.vpk from the addons folder and leaves every other name alone.

**The player sees:** Valve's own icon.

**A manager should:** clean up and install. Give it a free number, as in pak57_dir.vpk, and it works

**How we know:** from the files. The game's start-up log lists each addon pak it mounts, and only names of that shape are ever in it.

## Files

- `pak-with-its-own-name.zip`
  - `better_flash.vpk`

In the paks:

- `better_flash.vpk`
  - `panorama/images/hud/abilities/shiv/shiv_flash_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. The pak's name.

## What Magician says

- M050 vpk-name (warning)
