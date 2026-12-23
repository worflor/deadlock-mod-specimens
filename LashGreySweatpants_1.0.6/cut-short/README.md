# LashGreySweatpants_1.0.6: A pak that ends too early

**What was done to it:** Kept the first 34256178 of the pak's 57093633 bytes.

**In game:** The game looks as if the mod were not there. The pak's list says that files run past its end, so the game can't read them.

**A mod manager should** refuse it. The download is damaged. Fetch it again.

**How we know:** It follows from how the files work. This pak was not looked at in game.

**What Magician's linter says:** It can't read the pak: bad vpk: materials/lash_grey_sweatpants/warmups_color_png_8985c381.vtex_c: 11186884 bytes at offset 31042485 run past the end of the 34256178-byte archive.
