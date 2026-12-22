# A pak that was not downloaded to the end

The first 40,000 bytes of a 77,000-byte pak. Its list of files is whole.

**In game:** The list says the picture's bytes run past the end of the file, so the game can't read them.

**The player sees:** Not the picture the maker made.

**A manager should:** refuse. The download is damaged. Fetch it again

**How we know:** from the files. The entry's offset and length end beyond the last byte of the pak. The list alone looks healthy, so check the ends of the entries against the size of the file.

## Files

- `cut-short.zip`
  - `pak58_dir.vpk`

In the paks:

- `pak58_dir.vpk`
  - `panorama/images/hud/abilities/shiv/shiv_bloodletting_psd.vtex_c`

## How it was made

From a compiled ability icon of our own, showing the pak's number. The end of the pak is missing.

## What Magician says

- stops: "run past the end"
