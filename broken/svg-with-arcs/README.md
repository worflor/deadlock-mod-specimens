# A vector picture with arcs

The small arrows beside the health bar, replaced by a circle drawn with two arc commands.

**In game:** The game's SVG reader skips arcs, and sometimes gives up on the whole picture.

**The player sees:** An empty space on the health dial, where two small arrows were.

**A manager should:** install with a warning. One small picture goes missing. The maker can redraw it with cubic curves, the C command

**How we know:** seen in game on build 6916. The arrows were gone, and the console said 'Don't yet support elliptical arc rendering' four times. In another session without this mod they were there and the message was not. A logo with arcs failed to load at all on build 6897.

## Files

- `svg-with-arcs.zip`
  - `pak60_dir.vpk`

In the paks:

- `pak60_dir.vpk`
  - `panorama/images/hud/healthbar/icon_regen_arrows.vsvg_c`

## How it was made

From a compiled SVG of our own. The path is drawn with A commands. The game can't draw those.

## What Magician says

- M074 svg-path-unsupported (error)
