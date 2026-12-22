# The label

Each case has a `case.json`. All text is English, all names are UTF-8, and every field is always there. `null` means there is nothing to say.

| Field | What it holds |
|---|---|
| `schema` | `deadlock-mod-specimens.case/1`. The number goes up when a field changes its meaning or goes away. New fields can appear without that |
| `id` | The group and the folder's name, `broken/capital-letters`. It does not change once published |
| `group` | `works`, `broken`, `looks-broken`, `conflicts` or `archives` |
| `title`, `about` | What it is, for people |
| `truth` | What is true in the game |
| `evidence` | How we know |
| `builds` | Which game builds it is true for |
| `hazard` | What installing it can cost you, for the few cases where that is more than a wrong picture |
| `magician` | What Magician's linter says |
| `provenance` | How the case was made |
| `zips` | The files to give your tool |
| `paks` | What is in them |

## truth

| Field | What it holds |
|---|---|
| `effect` | One word for what the player gets, from the list below |
| `game` | What the game does with the files |
| `player` | What the player sees or hears |
| `manager` | `install`, `install-with-warning`, `clean-up-and-install` or `refuse` |
| `why` | The reason for that |

| `effect` | Meaning |
|---|---|
| `as-made` | The mod shows as its maker meant |
| `no-change` | The game looks as if the mod were not there |
| `looks-wrong` | Something is drawn or heard, and it is wrong |
| `missing` | Something the game had is gone |
| `game-stops` | The game crashes, or never starts |
| `partly` | One of two mods shows, or part of one |

`effect` is about the pak once it is in the addons folder. For `archives`, that is after the right pak was taken out.

## evidence

| Field | What it holds |
|---|---|
| `kind` | `game`: these files were installed and looked at. `game-alike`: another mod with the same fault was, and these files were not. `format`: it follows from a file format, or from the game's own files |
| `build` | The build it was seen on, for the two `game` kinds |
| `how` | What was seen, or what it follows from |

## builds

| Field | What it holds |
|---|---|
| `since` | The first build it is true on. `null` when we know of none before which it was different |
| `checked_on` | The build the label was last checked on |
| `note` | What changed, and when |

## magician

This is one tool's opinion, kept apart from the truth.

| Field | What it holds |
|---|---|
| `version`, `build` | Which Magician, against which build |
| `installs` | One entry for each way to install the case. `paks` says which paks go in together, `codes` which rules fire, and `stops_with` the words it stops with when it can't read a pak. The codes are those of `magician lint --deep`. `magician rules` explains each |
| `agrees` | Whether that fits the truth |
| `gap` | Where it falls short |

## provenance

| Field | What it holds |
|---|---|
| `command`, `version` | What wrote it |
| `seed` | The working files it started from |
| `changed` | The one thing that was changed |

## zips and paks

| Field | What it holds |
|---|---|
| `zips[].name`, `bytes`, `sha256` | The file beside the label |
| `zips[].members` | The names inside, in order. Bytes that are not UTF-8 show as `�` |
| `zips[].magician_takes` | The paks Magician takes out of it |
| `zips[].magician_refuses` | The words it refuses with |
| `paks[].name`, `sha256`, `files` | Each pak, and the paths in it |

A zip with no `members` is not a zip.

## index.json

One line for each case: `id`, `title`, `effect`, `manager`, `evidence`, `hazard`, `since`, the linter's codes, whether they fit the truth, and the zips. `build` is the build the set is checked on, and `made_by` the version that wrote it.
