# Sound events in a file the game never loads

A sound event and its sound, in soundevents/soundevents_addon.vsndevts_c. Other Source 2 games load that file for mods. Deadlock does not.

**In game:** The game loads the event files its manifests list, and this one is not listed. The event does not exist.

**The player sees:** Nothing new. Whatever should have played the event is silent.

**A manager should:** refuse. Only the maker can move the events to a file that is loaded. The list is in soundevents/soundevents_manifest.vrman_c and the manifests it names

**How we know:** seen in game on build 6916. Specimens.Bell was started from the console and the sound log stayed silent. The same command, for an event in a file that is loaded, played the same bell two lines earlier.

## Files

- `sound-events-nobody-loads.zip`
  - `pak68_dir.vpk`

In the paks:

- `pak68_dir.vpk`
  - `soundevents/soundevents_addon.vsndevts_c`
  - `sounds/specimens/bell.vsnd_c`

## How it was made

From a compiled sound event file and tone of our own. The event file has a name that is in none of the game's sound event manifests.

## What Magician says

- nothing

**Where that falls short:** No rule fires. Magician can read the manifests, so it could say that nothing loads this file.
