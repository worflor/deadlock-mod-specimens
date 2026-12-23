# Deadlock mod specimens

Real Deadlock mods, broken on purpose. Each copy has a label that says what was done to it, what the game does with it and what a mod manager should do.

It's for anyone who builds something that touches Deadlock mods: a mod manager, an importer, a linter, a compatibility fixer. Use it to test imports, find out what your checks miss, tune a fixer, measure speed on real files, or whatever else you need.

- **They're my own released skins**, from [my store](https://woflo.dev/deadlock-skins/). The working ones are the very files players download.
- **Nothing is placed by hand.** [Magician](https://github.com/worflor/magician) finds where each mod can go wrong, does it to a copy and writes the label from what it did. The same releases always give the same bytes.
- **It includes things that only look broken**, such as a wrong checksum the game never reads. A tool that refuses those is too strict.
- **It has two mods at once**: ones that change the same files, one that hides another without sharing a path, two versions of one mod, one mod twice, and ones that get along.

[CASES.md](CASES.md) lists what's in it now and the game build it was made for.

## Look at a case

Every case is a folder with a `README.md` to read and a `case.json` for programs:

- [a model whose material was left out](https://github.com/worflor/deadlock-mod-specimens/tree/main/XOXOWitch_1.0.1/material-left-out)
- [an old name that nobody misses](https://github.com/worflor/deadlock-mod-specimens/tree/main/LashGhostGauntlet_1.0.0/as-released)
- [a mod that another one hides](https://github.com/worflor/deadlock-mod-specimens/tree/main/conflicts/LashGhostGauntlet_1.0.2%2BLashGreySweatpants_1.0.6)

`index.json` has them all in one file, and [SCHEMA.md](SCHEMA.md) explains every field.

## Get the downloads

This repository holds the labels. The downloads are too big for it, so there are two ways to get them.

**The starter pack** is one of every kind of case, ready to use, from [the latest release](https://github.com/worflor/deadlock-mod-specimens/releases/latest). It's about 600 MB. You need nothing else.

**The whole set** is made on your machine. You need Python 3.9, Deadlock installed, [Magician](https://github.com/worflor/magician/releases/latest) 0.10 or newer, and about 10 GB:

```
git clone https://github.com/worflor/deadlock-mod-specimens
cd deadlock-mod-specimens
python update.py --zips ../specimens
```

It fetches my releases from GitHub, makes every case, and tells you if a file differs from the one its label is about. If Deadlock has updated since the labels were made, it says so.

## Score a tool

In the folder with the downloads:

```
python score.py --blind ../blind
```

That copies the downloads into `../blind` under random numbers, with an `answers.json` to fill in:

```json
{
  "001": "install",
  "002": "install-with-warning",
  "003": {"manager": "refuse", "fault": "cut-short"},
  "004": {"manager": "clean-up-and-install", "fault": "path-depth"}
}
```

Those are the four answers. The fault is optional, and [SCHEMA.md](SCHEMA.md) has the words for it. Then:

```
python score.py ../blind/answers.json
```

You get how many answers are the best one, how many are good enough, what giving the same answer every time would have scored, and each answer that differs.

**If your tool repairs mods**, let it write what it would install into `../out/001`, `../out/002` and so on. This compares every file with the one that should be there:

```
python score.py --fixed ../out --key ../blind
```

If you tune on this set, tune on `--split dev` and report `--split test`. The dev half is all Lash and the test half has every other hero, with every way to break one mod in both. The pairs differ: mods that change the same files are only in dev, and mods that get along are only in test. [CASES.md](CASES.md) counts them.

## What not to run

- `function-in-the-wrong-list` **crashes the game**. `--blind` leaves it out unless you ask.
- Older Maid Lash releases have **real installer scripts** in them, which add a map to your game and take it out again. They're there as they were released. Don't run them to see what your tool does.

Both have a `hazard` in the label. The programs that were added on purpose do nothing.

## Use your own mods

```
magician specimens --mod MyMod_1.0.0.zip --out my-specimens
```

It takes any mod with one `pakNN_dir.vpk`, or a folder of them.

## How far to trust it

Each label says how it's known:

- `game`: somebody put that very pak in the game and looked.
- `game-alike`: another mod with the same thing done to it was looked at. The label names it.
- `released`: its maker made and played it on an older build, and nothing in it is out of date now.
- `format`: it follows from how the files work.

[seen.tsv](https://github.com/worflor/deadlock-mod-specimens/blob/main/seen.tsv) has a line for every look: the pak, the build and what was on the screen.

The mods are all by one person and all are hero skins, so a tool that does well here still needs other people's mods. There are no maps, no HUD mods and no sound packs yet.

What a manager *should* do is an opinion, with the rule for it in [SCHEMA.md](SCHEMA.md).

Found a wrong label, or want a case that isn't here? [Open an issue](https://github.com/worflor/deadlock-mod-specimens/issues).

## How it stays current

When Deadlock updates or a skin does, I run `update.py`, which makes everything again and releases it under the new build's number. When an update breaks a mod in a way Magician can see, its label changes with it. A new way to break needs a new rule first.

If you test against this set, use a tag, such as `build-6947`, so that it doesn't move under you.

## Licence

The labels and scripts are [MIT](LICENSE). The skins are mine, and [LICENSE-SKINS.md](LICENSE-SKINS.md) lets you use them to build and test software that works with mods, paid or free, and pass them on with it.

- **Contact woflo for permission before you train AI on the skins**: **woflo** on Discord, or [an issue](https://github.com/worflor/deadlock-mod-specimens/issues) here.
- Don't put them up as mods for people to play with. The ones for playing are on [my store](https://woflo.dev/deadlock-skins/).

Made by woflo ([worflor](https://github.com/worflor) on GitHub). Fan-made, not affiliated with Valve.
