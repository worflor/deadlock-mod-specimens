# A new sound that only an event names

A sound event of the mod's own and the new sound it plays, in soundevents/ui_temp.vsndevts_c. The game loads that file, and on build 6916 Valve ships it empty, which is the only reason it is safe to replace. A mod replaces a whole event file, so the same trick on a file with events in it silences them all: see broken/sound-events-left-out. The event names the sound as plain text, so the file's list of references is empty.

**In game:** The game reads the event and plays the sound it names.

**The player sees:** A short bell when the event is started.

**A manager should:** install. Follow the paths written inside sound event files before calling a sound unused. If a later build puts events in ui_temp, this mod would remove them

**How we know:** seen in game on build 6916. Specimens.Bell was started from the console and the sound log had the bell.

## Files

- `sound-named-in-text.zip`
  - `pak93_dir.vpk`

In the paks:

- `pak93_dir.vpk`
  - `soundevents/ui_temp.vsndevts_c`
  - `sounds/specimens/bell.vsnd_c`

## How it was made

From a compiled sound event file and tone of our own. Nothing is wrong. The sound looks like a leftover to a tool that reads reference lists only.

## What Magician says

- nothing
