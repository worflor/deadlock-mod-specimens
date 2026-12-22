# An entry that climbs out of the folder

A good pak, and a text file named ../../specimen-outside.txt.

**In game:** The game only ever sees the pak, which is a normal one.

**The player sees:** 85 on Mirage's ability, if the pak is taken out by itself.

**A manager should:** refuse. No tool writes such a name by accident. A tool that follows it writes a file wherever the zip says

**How we know:** from the files. A zip stores names as text, and joining this one to a folder gives a path two levels above it.

## Files

- `path-that-climbs-out.zip`
  - `pak85_dir.vpk`
  - `../../specimen-outside.txt`

In the paks:

- `pak85_dir.vpk`
  - `panorama/images/hud/abilities/mirage/mirage_djinns_reach_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. One entry's name starts with ../

## What Magician says

- nothing

**Where that falls short:** `magician init` takes the pak by its file name, writes nothing else, and does not mention the other entry.
