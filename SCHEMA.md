# The label

Each case has a `case.json`. All text is English, all names are UTF-8, and every field is always there. `null` means there is nothing to say.

| Field | What it holds |
|---|---|
| `schema` | `deadlock-mod-specimens.made/1`. The number goes up when a field changes its meaning or goes away. New fields can appear without that |
| `id` | The release and the case, `LoopsViscous_1.0.3/cut-short` |
| `mod` | The release it was made from |
| `group` | `works`, `broken`, `looks-broken` or `archives` |
| `title` | What it is, for people |
| `truth` | What is true in the game |
| `hazard` | What installing it can cost you, for the few cases where that is more than a wrong picture |
| `evidence` | How we know |
| `made` | How the case was made |
| `magician` | What Magician's linter says. This is one tool's opinion, kept apart from the truth |
| `zip` | The file to give your tool |

## truth

| Field | What it holds |
|---|---|
| `effect` | One word for what the player gets, from the list below |
| `fault` | One word for what is wrong, from the list below. `null` when nothing is |
| `game` | What the game does with the files |
| `manager` | `install`, `install-with-warning`, `clean-up-and-install` or `refuse` |
| `why` | The reason for that |

`effect` is about the pak once it is in the addons folder. For `archives`, that is after the right pak was taken out.

| `effect` | Meaning |
|---|---|
| `as-made` | the mod shows as its maker meant |
| `no-change` | the game looks as if the mod were not there |
| `looks-wrong` | something is drawn or heard, and it is wrong |
| `missing` | something the game had is gone |
| `game-stops` | the game stops |
| `partly` | one of two mods shows, or part of one |

| `fault` | Meaning |
|---|---|
| `path-case` | a path in the pak has capital letters |
| `path-depth` | every path in the pak is a folder too deep |
| `not-compiled` | a file is in a form the game never asks for |
| `file-left-out` | a file names another that is in neither the pak nor the game |
| `outdated-material` | a material stores a value under a name the game no longer reads |
| `misplaced-function` | a particle effect lists a function where it does not belong |
| `events-left-out` | a sound event file lacks events the game's own has |
| `pak-name` | the pak is not called pakNN_dir.vpk |
| `cut-short` | the file ends before it should |
| `checksum` | a checksum in the pak does not match |
| `shared-path` | two mods hold the same path with different bytes |
| `unsafe-path` | an entry of the archive leads outside the folder it is unpacked into |
| `zip-in-a-zip` | the pak is in an archive inside the archive |
| `wrong-extension` | the file is not the kind its name says |
| `loose-files` | the game files are there and nobody packed them |
| `holds-a-program` | the download holds a program |

## evidence

| Field | What it holds |
|---|---|
| `kind` | `game`: these files were put in the game and looked at. `game-alike`: another mod with the same fault was, and these files were not. `format`: it follows from a file format, or from the game's own files |
| `build` | The build it was looked at on. `null` when these files were not |
| `how` | What was seen, or how it is known |

## made

| Field | What it holds |
|---|---|
| `from_sha256` | The release's checksum, as it is on the store |
| `changed` | The one thing that was changed, with the file it was changed in |
| `command`, `version` | What makes it again |

## magician

| Field | What it holds |
|---|---|
| `build` | The game build it was checked against |
| `new_codes` | What the linter says that it did not say about the release. `magician rules` explains each code |
| `stops_with` | The words it stops with when it can't read the pak |
| `expected` | The code the case should get. `null` when it is not a matter for a linter |
| `agrees` | Whether it got it |

## zip

`name`, `bytes` and `sha256` of the file, and its `members` in order. A zip of more than 40 files says how many instead.

## index.json

`cases` has one line for each case, with the words from its `truth`. `pairs` has the releases that say something together:

| `kind` | What it holds |
|---|---|
| `broken-by-an-update` | `broken` stopped looking right when the game changed, and `fixed` is the version to offer |
| `conflict` | `mods` both replace the same files, `shared_paths` of them, `first_path` the first. The lower pak number shows. `same_pak_number` says whether they also ship as the same pak, so that one overwrites the other |
