# An entry that is a symbolic link

A good pak, and a link called latest that points out of the folder, at a file that does not exist.

**In game:** The game only ever sees the pak, which is a normal one.

**The player sees:** 88 on Mirage's ability, if the pak is taken out by itself.

**A manager should:** refuse. A mod has no use for a link. A tool that makes it and then writes through it leaves the folder

**How we know:** from the files. The upper half of the entry's external attributes is 0o120777, the mode of a link.

## Files

- `symbolic-link.zip`
  - `pak88_dir.vpk`
  - `latest`

In the paks:

- `pak88_dir.vpk`
  - `panorama/images/hud/abilities/mirage/mirage_teleport_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. One entry's Unix mode says it is a link.

## What Magician says

- nothing

**Where that falls short:** `magician init` takes the pak by its file name, writes nothing else, and does not mention the other entry.
