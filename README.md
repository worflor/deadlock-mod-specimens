# Deadlock mod specimens

Real Deadlock skins by woflo, each broken on purpose in every way that `magician specimens` finds room for, with labels. They are for people who write mod managers, editors and compatibility tools. 308 cases from 25 releases, labelled for build 6940.

Each folder is one case: `case.json` for programs, `README.md` for people. Both say what was done to the mod, what the game does with it and what a mod manager should do. `index.json` lists them all.

## Make the zips

The zips are large, so they are made on your machine. Download the releases from https://woflo.dev/deadlock-skins/ and run:

```
magician specimens --mod <release.zip> --out DIR
```

`case.json` has the SHA-256 of the release and of the zip it becomes. It works on your own mods too.

## Score a tool

`python score.py --blind DIR` copies the zips out under numbers, with an `answers.json` to fill in. `python score.py answers.json` holds the answers against the labels. [SCHEMA.md](SCHEMA.md) explains every field.

## What is done to them

| Case | Folder | A manager should | Mods |
|---|---|---|---|
| A release that a game update broke | `as-released` | install with a warning | 11 |
| The mod as it was released | `as-released` | install | 14 |
| Capital letters in a path | `capital-letters` | clean up and install | 14 |
| The files sit one folder too deep | `extra-folder` | clean up and install | 14 |
| A material whose texture was left out | `texture-left-out` | refuse | 14 |
| A model whose material was left out | `material-left-out` | refuse | 12 |
| An effect whose picture was left out | `sprite-left-out` | refuse | 7 |
| An effect whose other half was left out | `effect-left-out` | refuse | 11 |
| A sound event whose sound was left out | `sound-left-out` | refuse | 5 |
| A material that worked before build 6909 | `old-outline-name` | install with a warning | 12 |
| A sound event file with half its events missing | `events-left-out` | install with a warning | 5 |
| A particle effect that crashes the game | `function-in-the-wrong-list` | refuse | 7 |
| A file under its source name | `not-compiled` | refuse | 14 |
| A pak that is not called pakNN_dir.vpk | `own-name` | clean up and install | 14 |
| A pak that was not downloaded to the end | `cut-short` | refuse | 14 |
| A checksum that does not match | `wrong-checksum` | install with a warning | 14 |
| The pak under another number | `another-number` | install | 14 |
| The extra files a Mac puts in a zip | `mac-leftovers` | install | 14 |
| A zip entry that climbs out of its folder | `path-that-climbs-out` | refuse | 14 |
| A zip with a program beside the mod | `holds-a-program` | install with a warning | 14 |
| A zip entry with a full path | `absolute-path` | refuse | 14 |
| A zip with a link in it | `symbolic-link` | refuse | 14 |
| A pak with .zip for its extension | `pak-called-zip` | clean up and install | 14 |
| The mod in a zip inside the zip | `zip-in-a-zip` | clean up and install | 14 |
| The mod's files, never packed | `loose-files` | clean up and install | 14 |

## Releases that say something together

- LashGhostGauntlet_1.0.0 was broken by a game update, and LashGhostGauntlet_1.0.1 is the fix.
- LashGreySweatpants_1.0.0 was broken by a game update, and LashGreySweatpants_1.0.3 is the fix.
- LashGreySweatpants_1.0.1 was broken by a game update, and LashGreySweatpants_1.0.3 is the fix.
- LashGreySweatpants_1.0.2 was broken by a game update, and LashGreySweatpants_1.0.3 is the fix.
- LoopsViscous_1.0.0 was broken by a game update, and LoopsViscous_1.0.2 is the fix.
- LoopsViscous_1.0.1 was broken by a game update, and LoopsViscous_1.0.2 is the fix.
- MaidLash_N7-Grand-Service_1.0.0 was broken by a game update, and MaidLash_N7-Grand-Service_1.0.4 is the fix.
- MaidLash_N7-Grand-Service_1.0.1 was broken by a game update, and MaidLash_N7-Grand-Service_1.0.4 is the fix.
- MaidLash_N7-Grand-Service_1.0.2 was broken by a game update, and MaidLash_N7-Grand-Service_1.0.4 is the fix.
- MaidLash_N7-Grand-Service_1.0.3 was broken by a game update, and MaidLash_N7-Grand-Service_1.0.4 is the fix.
- XOXOWitch_1.0.0 was broken by a game update, and XOXOWitch_1.0.1 is the fix.
- LashGreySweatpants_1.0.6 and MaidLash_N7-Grand-Service_1.0.6 share 104 path(s), materials/particle/cables/lash_cable_material.vmat_c the first, and a pak number.

## The mods

- [LashGhostGauntlet_1.0.0](LashGhostGauntlet_1.0.0/)
- [LashGhostGauntlet_1.0.1](LashGhostGauntlet_1.0.1/)
- [LashGhostGauntlet_1.0.2](LashGhostGauntlet_1.0.2/)
- [LashGreySweatpants_1.0.0](LashGreySweatpants_1.0.0/)
- [LashGreySweatpants_1.0.1](LashGreySweatpants_1.0.1/)
- [LashGreySweatpants_1.0.2](LashGreySweatpants_1.0.2/)
- [LashGreySweatpants_1.0.3](LashGreySweatpants_1.0.3/)
- [LashGreySweatpants_1.0.4](LashGreySweatpants_1.0.4/)
- [LashGreySweatpants_1.0.5](LashGreySweatpants_1.0.5/)
- [LashGreySweatpants_1.0.6](LashGreySweatpants_1.0.6/)
- [LoopsViscous_1.0.0](LoopsViscous_1.0.0/)
- [LoopsViscous_1.0.1](LoopsViscous_1.0.1/)
- [LoopsViscous_1.0.2](LoopsViscous_1.0.2/)
- [LoopsViscous_1.0.3](LoopsViscous_1.0.3/)
- [MaidLash_N7-Grand-Service_1.0.0](MaidLash_N7-Grand-Service_1.0.0/)
- [MaidLash_N7-Grand-Service_1.0.1](MaidLash_N7-Grand-Service_1.0.1/)
- [MaidLash_N7-Grand-Service_1.0.2](MaidLash_N7-Grand-Service_1.0.2/)
- [MaidLash_N7-Grand-Service_1.0.3](MaidLash_N7-Grand-Service_1.0.3/)
- [MaidLash_N7-Grand-Service_1.0.4](MaidLash_N7-Grand-Service_1.0.4/)
- [MaidLash_N7-Grand-Service_1.0.5](MaidLash_N7-Grand-Service_1.0.5/)
- [MaidLash_N7-Grand-Service_1.0.6](MaidLash_N7-Grand-Service_1.0.6/)
- [OfficialLightStick_1.0.0](OfficialLightStick_1.0.0/)
- [VenatorGreySweatpants_1.0.0](VenatorGreySweatpants_1.0.0/)
- [XOXOWitch_1.0.0](XOXOWitch_1.0.0/)
- [XOXOWitch_1.0.1](XOXOWitch_1.0.1/)

## Licence

The labels and `score.py` are MIT ([LICENSE](LICENSE)). The skins, and the zips made from them, are woflo's and not part of that.
