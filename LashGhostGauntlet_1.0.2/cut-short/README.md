# LashGhostGauntlet_1.0.2: A pak that ends too early

**What was done to it:** Kept the first 3362708 of the pak's 8406771 bytes.

**In game:** The game looks as if the mod were not there. The pak's list says that files run past its end, so the game can't read them.

**A mod manager should** refuse it. The download is damaged. Fetch it again.

**How we know:** It follows from how the files work. This pak was not looked at in game.

**What Magician's linter says:** It can't read the pak: bad vpk: materials/lash_ghost_gauntlet/ghost_glove_color_png_50c75f96.vtex_c: 5594548 bytes at offset 5667 run past the end of the 3362708-byte archive.
