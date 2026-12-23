# LoopsViscous_1.0.4: A pak that ends too early

**What was done to it:** Kept the first 40937940 of the pak's 68229908 bytes.

**In game:** The game looks as if the mod were not there. The pak's list says that files run past its end, so the game can't read them.

**A mod manager should** refuse it. The download is damaged. Fetch it again.

**How we know:** It follows from how the files work. This pak was not looked at in game.

**What Magician's linter says:** It can't read the pak: bad vpk: models/heroes_staging/viscous/materials/loops_kit_color_png_be19d204.vtex_c: 5594548 bytes at offset 37593000 run past the end of the 40937940-byte archive.
