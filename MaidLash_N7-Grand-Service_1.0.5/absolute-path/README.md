# MaidLash_N7-Grand-Service_1.0.5: A zip entry with a full path

**What was done to it:** Added a text file named C:/specimen/outside.txt.

**In game:** the mod shows as its maker meant. The game only ever sees the pak, which is a normal one.

**A mod manager should:** refuse. Joining a folder and an absolute path gives the absolute path in most languages, so checking for ../ alone misses it.

**How we know:** it follows from how the files work.

**What Magician says:** This is not a matter for its linter.
