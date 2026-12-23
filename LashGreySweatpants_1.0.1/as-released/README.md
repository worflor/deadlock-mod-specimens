# LashGreySweatpants_1.0.1: A release that a game update broke part of

**What was done to it:** Nothing. This is a real release. 5 of its materials set g_bApplyTintToVertexColors (now g_bApplyTintToVertexColors1), g_fSolidOutlineVertexColorTint (now g_fSolidOutlineVertexColorTint1), g_flSelfIllumFresnelMaskExponent (now g_flSelfIllumFresnelMaskExponent1), g_vSolidOutlineTint (now g_vSolidOutlineTint1).

**In game:** Something is drawn, and it is wrong. The game no longer reads a name that its materials use, and falls back to a value of its own. The rest of the mod works.

**A mod manager should** install it with a warning. It is still worth wearing. Say that a game update broke part of its look, and look for a newer version.

**How we know:** This pak was put in the game on build 6947. The skin shows. The thin lines on his trousers are black, where 1.0.6 draws them rust brown.

**What Magician's linter says:** It reports M150.
