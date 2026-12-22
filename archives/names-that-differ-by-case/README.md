# Two names that differ only in case

pak87_dir.vpk and PAK87_DIR.VPK, side by side, with different icons.

**In game:** Either pak is a normal one.

**The player sees:** 87 or 03 on Infernus's ability, whichever was kept.

**A manager should:** install with a warning. Compare names without case before writing, and ask which one. On Windows the second replaces the first

**How we know:** from the files. Windows file names ignore case, and a zip's names do not.

## Files

- `names-that-differ-by-case.zip`
  - `pak87_dir.vpk`
  - `PAK87_DIR.VPK`

In the paks:

- `pak87_dir.vpk`
  - `panorama/images/hud/abilities/inferno_dash_psd.vtex_c`
- `pak87_dir.vpk`
  - `panorama/images/hud/abilities/inferno_dash_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. Two entries are one file on Windows and two on Linux.

## What Magician says

- pak87_dir.vpk: nothing
- PAK87_DIR.VPK: nothing
