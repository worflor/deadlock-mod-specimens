# A PNG renamed to look compiled: Steam checks the whole game

A PNG with its name changed to .vtex_c. One small file like this made Steam verify every file of the game.

> **Careful.** Makes Steam verify the whole game at the next launch, which also puts gameinfo.gi back to Valve's and so switches every mod off. Do not install it on a machine you want to play on.

**In game:** The game fails to load it, decides its own files are corrupt and tells Steam. Steam marks the install 'Files Corrupt' and verifies all of it at the next launch.

**The player sees:** An empty white disc where Vindicta's fourth ability was. The next launch waits for Steam: 17 minutes on the machine where we saw it.

**A manager should:** refuse. Every compiled file starts with its own size and the header version 12. Check that much of every _c file before it goes near the addons folder

**How we know:** seen in game on build 6916. Console, 22 December 2026, 03:36:15, as Vindicta was picked: Error loading resource "panorama/images/hud/abilities/hornet/hornet_assassinate_psd.vtex" (Invalid header version: 2573 != 12), then 'Local content might be corrupt or missing files' and an assertion in CBaseFileSystem::MarkContentCorrupt. At 03:36:16 the console had 'Sending Steam API content notification' and Steam's content_log.txt had 'AppID 1422450 state changed : Fully Installed,Files Corrupt,App Running'. The verify ran from 03:37:24 to 03:54:22. The pak itself was sound.

## Files

- `renamed-picture.zip`
  - `pak50_dir.vpk`

In the paks:

- `pak50_dir.vpk`
  - `panorama/images/hud/abilities/hornet/hornet_assassinate_psd.vtex_c`

## How it was made

From the picture the icons were compiled from. The file's name says compiled. Its bytes say PNG.

## What Magician says

- M021 not-a-resource (error)

**Where that falls short:** M021 calls it an error, which is right, and says only that the file fails to load. It should name the verify. `magician install --force` lets it in.
