# A HUD layout without the panels the game asks for

The health bar's layout, holding one line of text.

> **Careful.** Stops the game with a fatal error on its loading screen, until the pak is taken out.

**In game:** The game looks its panels up by name and stops when one is missing.

**The player sees:** A fatal error.

**A manager should:** refuse. The game can't be played with it

**How we know:** seen in game with another mod that has the same fault. A health bar mod whose layout lacked UnitHealthbar stopped the game on its loading screen with 'FATAL ERROR: Unable to find child'. These files have not been run, on purpose.

## Files

- `layout-without-its-panels.zip`
  - `pak56_dir.vpk`

In the paks:

- `pak56_dir.vpk`
  - `panorama/layout/hud_health.vxml_c`

## How it was made

From a compiled Panorama layout of our own. The panels the game looks up by name are not in it.

## What Magician says

- M042 layout-id-missing (error)
