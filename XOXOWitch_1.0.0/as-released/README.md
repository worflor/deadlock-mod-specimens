# XOXOWitch_1.0.0: A release that a game update broke part of

**What was done to it:** Nothing. This is a real release. 7 of its materials set g_bApplyTintToVertexColors (now g_bApplyTintToVertexColors1), g_bUseSecondaryUvForAmbientOcclusion (now g_bUseSecondaryUvForAmbientOcclusion1), g_fSolidOutlineVertexColorTint (now g_fSolidOutlineVertexColorTint1), g_vSolidOutlineTint (now g_vSolidOutlineTint1).

**In game:** Something is drawn, and it is wrong. The game no longer reads a name that its materials use, and falls back to a value of its own. The rest of the mod works.

**A mod manager should** install it with a warning. It is still worth wearing. Say that a game update broke part of its look, and look for a newer version.

**How we know:** This pak was put in the game on build 6947. The witch with her pink flip phone beside her. The line around the phone is black, where 1.0.1 draws it dark red. The change is a pixel or two wide.

**What Magician's linter says:** It reports M150.
