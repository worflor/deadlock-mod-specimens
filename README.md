# Deadlock mod specimens

46 small Deadlock mods with labels, for people who write mod managers, mod editors and compatibility tools. Some work. Some are broken on purpose. Some look broken and work. Some only go wrong together. Some are awkward zips.

Each label says what the game does with the mod, how we know, and what a mod manager should do about it. They are true for build 6916.

## Use it

1. Read `index.json`. It lists every case with its `id`, what it does in game (`effect`), and what a manager should do (`manager`).
2. Give your tool the zips in the case's folder, as if a player had downloaded them. The two zips of a `conflicts` case go in together.
3. Compare its answer with `manager`:

| `manager` | Meaning |
|---|---|
| `install` | Install it and say nothing |
| `install-with-warning` | Install it and tell the player one thing |
| `clean-up-and-install` | Put right what is wrong, then install |
| `refuse` | Leave it out and say why |

In Python, with `my_tool.judge` standing for yours:

```python
import json, pathlib

root = pathlib.Path("deadlock-mod-specimens")
for case in json.loads((root / "index.json").read_text(encoding="utf-8"))["cases"]:
    zips = [root / case["id"] / name for name in case["zips"]]
    answer = my_tool.judge(zips)
    if answer != case["manager"]:
        print(case["id"], "expected", case["manager"], "got", answer)
```

Start with `looks-broken`. A tool that cries wolf gets ignored, and those are the mods it cries at.

Every case folder has a `README.md` to read, a `case.json` for programs, and the zips. `SCHEMA.md` explains each field, and `case.schema.json` is the same as JSON Schema.

## Handle with care

Reading any of these files is safe. There is no code in them, and nothing is made to harm a computer. The entries in `archives` that point outside their folder are plain text, and no zip here unpacks to more than 250 KB.

Installing them is another matter. The broken ones are broken, and these do more than look wrong:

- [A PNG renamed to look compiled: Steam checks the whole game](broken/renamed-picture/): Makes Steam verify the whole game at the next launch, which also puts gameinfo.gi back to Valve's and so switches every mod off. Do not install it on a machine you want to play on.
- [A particle effect that crashes the game](broken/particle-crash/): Crashes the game when a Haze in the match uses her fourth ability.
- [A HUD layout without the panels the game asks for](broken/layout-without-its-panels/): Stops the game with a fatal error on its loading screen, until the pak is taken out.

## The cases

"Known from" says how sure a label is. `game`: we installed these files and looked. `game-alike`: we saw another mod with the same fault. `format`: it follows from the file format or from the game's own files.

For `archives`, "In game" is about the pak once it is out of the zip. The trouble there is in getting it out.

### works (6)

| Case | In game | A manager should | Known from |
|---|---|---|---|
| [A replaced ability icon](works/ability-icon/) | works | install | game |
| [A recoloured material](works/recoloured-material/) | works | install | game |
| [A replaced sound](works/replaced-sound/) | works | install | game |
| [A replaced particle effect](works/particle-effect/) | works | install | game |
| [A replaced prop model](works/prop-model/) | works | install | game |
| [An icon two heroes share](works/shared-icon/) | works | install with a warning | game |

### broken (16)

| Case | In game | A manager should | Known from |
|---|---|---|---|
| [Capital letters in a path](broken/capital-letters/) | nothing changes | clean up and install | game |
| [The files sit one folder too deep](broken/extra-folder/) | nothing changes | clean up and install | game |
| [A picture nobody compiled](broken/loose-picture/) | nothing changes | refuse | game |
| [A PNG renamed to look compiled: Steam checks the whole game](broken/renamed-picture/) | something is gone | refuse | game |
| [A material whose texture was left out](broken/missing-texture/) | looks wrong | refuse | game |
| [A material that worked before build 6909](broken/old-material-name/) | looks wrong | install with a warning | game |
| [A replacement for a file Valve removed](broken/path-the-game-dropped/) | nothing changes | install with a warning | format |
| [A particle effect that crashes the game](broken/particle-crash/) | the game stops | refuse | game-alike |
| [A sound event file with most of its events missing](broken/sound-events-left-out/) | something is gone | install with a warning | game |
| [Sound events in a file the game never loads](broken/sound-events-nobody-loads/) | nothing changes | refuse | game |
| [A HUD layout without the panels the game asks for](broken/layout-without-its-panels/) | the game stops | refuse | game-alike |
| [A pak that is not called pakNN_dir.vpk](broken/pak-with-its-own-name/) | nothing changes | clean up and install | format |
| [A pak that was not downloaded to the end](broken/cut-short/) | nothing changes | refuse | format |
| [A model that is inside out](broken/inside-out-model/) | looks wrong | refuse | game |
| [A vector picture with arcs](broken/svg-with-arcs/) | something is gone | install with a warning | game |
| [One of the engine's own default textures, replaced by accident](broken/engine-texture-replaced/) | looks wrong | clean up and install | game |

### looks-broken (10)

| Case | In game | A manager should | Known from |
|---|---|---|---|
| [A readme inside the pak](looks-broken/readme-in-the-pak/) | works | install | game |
| [A checksum that does not match](looks-broken/wrong-checksum/) | works | install with a warning | game-alike |
| [A pak in the older VPK format](looks-broken/version-1-pak/) | works | install | game |
| [A file whose first bytes are in the pak's directory](looks-broken/bytes-in-the-directory/) | works | install | game |
| [A whole number where a decimal belongs](looks-broken/whole-number/) | works | install | game |
| [A mono sound where the game's is stereo](looks-broken/mono-for-stereo/) | works | install | game |
| [A new sound that only an event names](looks-broken/sound-named-in-text/) | works | install | game |
| [An engine default texture, the same as Valve's](looks-broken/engine-texture-copied/) | nothing changes | install | format |
| [The pak is two folders down](looks-broken/folders-in-the-zip/) | works | install | game |
| [One zip, one pak to install and two to choose from](looks-broken/optional-paks/) | works | install | game |

### conflicts (5)

| Case | In game | A manager should | Known from |
|---|---|---|---|
| [Two mods for the same file](conflicts/same-file/) | one of two shows | install with a warning | game |
| [Two mods with an identical file](conflicts/same-file-same-bytes/) | works | install | game |
| [Two mods whose textures got the same name](conflicts/shared-texture-path/) | one of two shows | install with a warning | game |
| [A recolour that a new model leaves unused](conflicts/recolour-of-a-replaced-model/) | one of two shows | install with a warning | game |
| [A colour add-on for another mod](conflicts/add-on-for-a-mod/) | works | install | game |

### archives (9)

| Case | In game | A manager should | Known from |
|---|---|---|---|
| [Two versions of a mod with the same pak name](archives/same-name-variants/) | works | install with a warning | game |
| [An entry that climbs out of the folder](archives/path-that-climbs-out/) | works | refuse | format |
| [Entries with absolute paths](archives/absolute-paths/) | works | refuse | format |
| [Two names that differ only in case](archives/names-that-differ-by-case/) | works | install with a warning | format |
| [An entry that is a symbolic link](archives/symbolic-link/) | works | refuse | format |
| [Backslashes between folders](archives/backslashes/) | works | install | game |
| [A folder name in Shift-JIS](archives/name-in-another-encoding/) | works | install | game-alike |
| [A zip inside the zip](archives/zip-in-a-zip/) | works | clean up and install | game |
| [A pak renamed to .zip](archives/pak-called-zip/) | works | clean up and install | game |

## What about zip bombs?

There is none here, because mail filters, browsers and virus scanners would block the whole set. Your tool should still expect one. A few kilobytes can unpack to gigabytes, by repeating one byte or by pointing many entries at the same data. So:

- Read the sizes in the zip's directory before unpacking, and add them up. Real mods are rarely over 1 GB.
- Count the bytes as they come out and stop at the size the directory gave. The directory can lie.
- Open a zip inside a zip once, with the same limits, and no deeper.

## Where they come from

[Magician](https://github.com/worflor/magician), a toolkit for Deadlock mods, writes the whole set from nothing:

```
magician specimens --out DIR
```

The same version writes the same bytes, so a checksum in a label stays true. This set was written by 0.9.1. The pictures, sounds, materials, effects and the model are our own, made for this and compiled with Valve's tools. None of Valve's files are here.

Before it writes anything, the command runs Magician's own linter over every case and stops if the linter's answer is not the one in the label. The label keeps the truth and the linter's answer apart. Where the two differ, the truth stands and the label says so. Today that is:

- [A PNG renamed to look compiled: Steam checks the whole game](broken/renamed-picture/): M021 calls it an error, which is right, and says only that the file fails to load. It should name the verify. `magician install --force` lets it in.
- [Sound events in a file the game never loads](broken/sound-events-nobody-loads/): No rule fires. Magician can read the manifests, so it could say that nothing loads this file.
- [A checksum that does not match](looks-broken/wrong-checksum/): M020 calls this an error and says the engine may reject the file. The game loads it.
- [An engine default texture, the same as Valve's](looks-broken/engine-texture-copied/): M090 warns that installing it changes the file for 259 heroes, abilities and items. M071 says in the same breath that the pixels are Valve's, and nothing changes.
- [Two mods for the same file](conflicts/same-file/): No rule fires. `magician lint` prints a line that the second file is shadowed, and `magician install --status` lists shared paths, but neither is a finding a program can read by code.
- [Two mods whose textures got the same name](conflicts/shared-texture-path/): No rule fires, as in conflicts/same-file.
- [A recolour that a new model leaves unused](conflicts/recolour-of-a-replaced-model/): No rule fires. Magician has everything it needs to see that nothing reaches the second mod's material.
- [An entry that climbs out of the folder](archives/path-that-climbs-out/): `magician init` takes the pak by its file name, writes nothing else, and does not mention the other entry.
- [Entries with absolute paths](archives/absolute-paths/): `magician init` takes the pak by its file name, writes nothing else, and does not mention the other entry.
- [An entry that is a symbolic link](archives/symbolic-link/): `magician init` takes the pak by its file name, writes nothing else, and does not mention the other entry.
- [A zip inside the zip](archives/zip-in-a-zip/): `magician init` finds no pak and does not say that there is a zip to open.
- [A pak renamed to .zip](archives/pak-called-zip/): `magician init` says it is not a zip. It could say that it is a pak.

## Something wrong or missing?

Open an issue with the mod's files, or a small one that does the same, and what you saw in game on which build.

Made by woflo, who also makes [skins](https://woflo.dev/deadlock-skins/). MIT licence: use it for anything.
