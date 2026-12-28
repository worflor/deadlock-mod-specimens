# The cases

284 cases from 34 releases, labelled for Deadlock build 6965 by Magician 0.13.0. This page is made with the set. [SCHEMA.md](SCHEMA.md) explains the words.

A pair of mods for two heroes can be in neither half, so the last two columns don't always add up.

| What it is | Case | Group | A mod manager should | How many | In dev | In test |
|---|---|---|---|---|---|---|
| The mod as it was released | `as-released` | `works` | Install it | 22 | 11 | 11 |
| Capital letters in a path | `capital-letters` | `broken` | Clean it up and install it | 7 | 3 | 4 |
| The files sit one folder too deep | `extra-folder` | `broken` | Clean it up and install it | 7 | 3 | 4 |
| A material whose colour texture was left out | `texture-left-out` | `broken` | Install it with a warning | 7 | 3 | 4 |
| A file without the _c at the end of its name | `not-compiled` | `broken` | Clean it up and install it | 7 | 3 | 4 |
| A pak that is not called pakNN_dir.vpk | `own-name` | `broken` | Clean it up and install it | 7 | 3 | 4 |
| A folder too deep, in a pak with a name of its own | `folder-and-name` | `broken` | Clean it up and install it | 7 | 3 | 4 |
| A pak that ends too early | `cut-short` | `broken` | Refuse it | 7 | 3 | 4 |
| Half of a pak in two files | `part-left-out` | `broken` | Refuse it | 7 | 3 | 4 |
| A release that a game update broke part of | `as-released` | `broken` | Install it with a warning | 10 | 7 | 3 |
| A model whose material was left out | `material-left-out` | `broken` | Install it with a warning | 6 | 2 | 4 |
| An effect whose other half was left out | `effect-left-out` | `broken` | Install it with a warning | 5 | 2 | 3 |
| A mod that nobody updated for build 6909 | `old-outline-name` | `broken` | Install it with a warning | 4 | 2 | 2 |
| An effect whose picture was left out | `sprite-left-out` | `broken` | Install it with a warning | 4 | 1 | 3 |
| A sound event whose sound was left out | `sound-left-out` | `broken` | Install it with a warning | 2 | 1 | 1 |
| A sound event file with half its events missing | `events-left-out` | `broken` | Install it with a warning | 2 | 1 | 1 |
| A particle effect that crashes the game. **Don't install it** | `function-in-the-wrong-list` | `broken` | Refuse it | 4 | 1 | 3 |
| A release with an old name that nobody misses | `as-released` | `harmless` | Install it | 1 | 1 | 0 |
| A checksum that does not match | `wrong-checksum` | `harmless` | Install it with a warning | 7 | 3 | 4 |
| The pak under another number | `another-number` | `harmless` | Install it | 7 | 3 | 4 |
| A pak in two files | `in-two-files` | `harmless` | Install it | 7 | 3 | 4 |
| A pak in the older VPK format | `older-pak` | `harmless` | Install it | 7 | 3 | 4 |
| A pak that keeps the start of each file in its list | `bytes-in-the-list` | `harmless` | Install it | 7 | 3 | 4 |
| Files saved again with nothing changed | `saved-again` | `harmless` | Install it | 7 | 3 | 4 |
| A note in the pak, with capital letters in its name | `note-in-the-pak` | `harmless` | Install it | 7 | 3 | 4 |
| The extra files that a Mac puts in a zip | `mac-leftovers` | `harmless` | Install it | 7 | 3 | 4 |
| A text file with a program's name in its own | `name-like-a-program` | `harmless` | Install it | 7 | 3 | 4 |
| An old name that something newer stands in for | `both-outline-names` | `harmless` | Install it | 4 | 2 | 2 |
| A zip entry that climbs out of its folder | `path-that-climbs-out` | `downloads` | Refuse it | 7 | 3 | 4 |
| A zip entry with a full path | `absolute-path` | `downloads` | Refuse it | 7 | 3 | 4 |
| A zip with a link in it | `symbolic-link` | `downloads` | Refuse it | 7 | 3 | 4 |
| A zip with a program beside the mod | `holds-a-program` | `downloads` | Install it with a warning | 7 | 3 | 4 |
| A download that stopped too early | `zip-cut-short` | `downloads` | Refuse it | 7 | 3 | 4 |
| A pak with .zip for its extension | `pak-called-zip` | `downloads` | Clean it up and install it | 7 | 3 | 4 |
| The mod in a zip inside the zip | `zip-in-a-zip` | `downloads` | Clean it up and install it | 7 | 3 | 4 |
| A zip with a password | `password-on-it` | `downloads` | Refuse it | 7 | 3 | 4 |
| The mod's files, never packed | `loose-files` | `downloads` | Clean it up and install it | 7 | 3 | 4 |
| A download with everything but the mod | `no-pak` | `downloads` | Refuse it | 7 | 3 | 4 |
| A release with scripts beside the mod | `as-released` | `downloads` | Install it with a warning | 1 | 1 | 0 |
| A mod that another one hides | `unused-file` | `conflicts` | Install it with a warning | 1 | 1 | 0 |
| Two mods that have nothing to do with each other | `no-conflict` | `conflicts` | Install it | 6 | 0 | 2 |
| Two mods whose paks have the same number | `same-pak-number` | `conflicts` | Clean it up and install it | 6 | 0 | 2 |
| Two mods that change the same files | `shared-path` | `conflicts` | Install it with a warning | 3 | 3 | 0 |
| The same mod downloaded twice | `same-mod-twice` | `conflicts` | Install it | 7 | 3 | 4 |
| Two versions of one mod | `two-versions` | `conflicts` | Clean it up and install it | 7 | 3 | 4 |

## Updates

For testing a tool that offers a newer version.

- LashGreySweatpants_1.0.0 was broken by a game update. LashGreySweatpants_1.0.3 fixes it.
- LashGreySweatpants_1.0.1 was broken by a game update. LashGreySweatpants_1.0.3 fixes it.
- LashGreySweatpants_1.0.2 was broken by a game update. LashGreySweatpants_1.0.3 fixes it.
- LoopsViscous_1.0.0 was broken by a game update. LoopsViscous_1.0.2 fixes it.
- LoopsViscous_1.0.1 was broken by a game update. LoopsViscous_1.0.2 fixes it.
- MaidLash_N7-Grand-Service_1.0.0 was broken by a game update. MaidLash_N7-Grand-Service_1.0.4 fixes it.
- MaidLash_N7-Grand-Service_1.0.1 was broken by a game update. MaidLash_N7-Grand-Service_1.0.4 fixes it.
- MaidLash_N7-Grand-Service_1.0.2 was broken by a game update. MaidLash_N7-Grand-Service_1.0.4 fixes it.
- MaidLash_N7-Grand-Service_1.0.3 was broken by a game update. MaidLash_N7-Grand-Service_1.0.4 fixes it.
- XOXOWitch_1.0.0 was broken by a game update. XOXOWitch_1.0.1 fixes it.

## The mods

The newest release of each mod is broken in every way it has room for. Older ones are there as they were released. `conflicts/` has the newest ones two at a time.

- [LashGhostGauntlet_1.0.0](LashGhostGauntlet_1.0.0/), 1 case on its own
- [LashGhostGauntlet_1.0.1](LashGhostGauntlet_1.0.1/), 1 case on its own
- [LashGhostGauntlet_1.0.2](LashGhostGauntlet_1.0.2/), 28 cases on its own
- [LashGreySweatpants_1.0.0](LashGreySweatpants_1.0.0/), 1 case on its own
- [LashGreySweatpants_1.0.1](LashGreySweatpants_1.0.1/), 1 case on its own
- [LashGreySweatpants_1.0.2](LashGreySweatpants_1.0.2/), 1 case on its own
- [LashGreySweatpants_1.0.3](LashGreySweatpants_1.0.3/), 1 case on its own
- [LashGreySweatpants_1.0.4](LashGreySweatpants_1.0.4/), 1 case on its own
- [LashGreySweatpants_1.0.5](LashGreySweatpants_1.0.5/), 1 case on its own
- [LashGreySweatpants_1.0.6](LashGreySweatpants_1.0.6/), 1 case on its own
- [LashGreySweatpants_1.0.7](LashGreySweatpants_1.0.7/), 32 cases on its own
- [LoopsViscous_1.0.0](LoopsViscous_1.0.0/), 1 case on its own
- [LoopsViscous_1.0.1](LoopsViscous_1.0.1/), 1 case on its own
- [LoopsViscous_1.0.2](LoopsViscous_1.0.2/), 1 case on its own
- [LoopsViscous_1.0.3](LoopsViscous_1.0.3/), 1 case on its own
- [LoopsViscous_1.0.4](LoopsViscous_1.0.4/), 1 case on its own
- [LoopsViscous_1.0.5](LoopsViscous_1.0.5/), 34 cases on its own
- [MaidLash_N7-Grand-Service_1.0.0](MaidLash_N7-Grand-Service_1.0.0/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.1](MaidLash_N7-Grand-Service_1.0.1/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.2](MaidLash_N7-Grand-Service_1.0.2/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.3](MaidLash_N7-Grand-Service_1.0.3/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.4](MaidLash_N7-Grand-Service_1.0.4/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.5](MaidLash_N7-Grand-Service_1.0.5/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.6](MaidLash_N7-Grand-Service_1.0.6/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.7](MaidLash_N7-Grand-Service_1.0.7/), 1 case on its own
- [MaidLash_N7-Grand-Service_1.0.8](MaidLash_N7-Grand-Service_1.0.8/), 36 cases on its own
- [OfficialLightStick_1.0.0](OfficialLightStick_1.0.0/), 1 case on its own
- [OfficialLightStick_1.0.1](OfficialLightStick_1.0.1/), 31 cases on its own
- [VenatorGreySweatpants_1.0.0](VenatorGreySweatpants_1.0.0/), 1 case on its own
- [VenatorGreySweatpants_1.0.1](VenatorGreySweatpants_1.0.1/), 1 case on its own
- [VenatorGreySweatpants_1.0.2](VenatorGreySweatpants_1.0.2/), 32 cases on its own
- [XOXOWitch_1.0.0](XOXOWitch_1.0.0/), 1 case on its own
- [XOXOWitch_1.0.1](XOXOWitch_1.0.1/), 1 case on its own
- [XOXOWitch_1.0.2](XOXOWitch_1.0.2/), 34 cases on its own
