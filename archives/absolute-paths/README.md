# Entries with absolute paths

A good pak, and two text files whose names start at the root of a disk.

**In game:** The game only ever sees the pak, which is a normal one.

**The player sees:** 86 on Mirage's ability, if the pak is taken out by itself.

**A manager should:** refuse. Joining a folder and an absolute path gives the absolute path in most languages, so checking for ../ alone misses it

**How we know:** from the files. The names are in the zip as written here.

## Files

- `absolute-paths.zip`
  - `pak86_dir.vpk`
  - `/specimen/outside.txt`
  - `C:/specimen/outside.txt`

In the paks:

- `pak86_dir.vpk`
  - `panorama/images/hud/abilities/mirage/mirage_fire_beetles_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. Two entries' names are absolute, one the Unix way and one the Windows way.

## What Magician says

- nothing

**Where that falls short:** `magician init` takes the pak by its file name, writes nothing else, and does not mention the other entry.
