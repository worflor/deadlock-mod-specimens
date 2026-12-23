# XOXOWitch_1.0.1: A pak that ends too early

**What was done to it:** Kept the first 12300444 of the pak's 61502226 bytes.

**In game:** The game looks as if the mod were not there. The pak's list says that files run past its end, so the game can't read them.

**A mod manager should** refuse it. The download is damaged. Fetch it again.

**How we know:** It follows from how the files work. This pak was not looked at in game.

**What Magician's linter says:** It can't read the pak: bad vpk: sounds/weapons/baba/baba_wpn_tail_buffed_02.vsnd_c: 248574 bytes at offset 12206087 run past the end of the 12300444-byte archive.
