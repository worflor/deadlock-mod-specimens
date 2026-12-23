# LoopsViscous_1.0.1: A release that a game update broke part of

**What was done to it:** Nothing. This is a real release. 5 of its materials set TextureJitterMask (now TextureJitterMask1), g_flCloakBlurAmount (now g_flCloakBlurAmount1), g_flCloakBlurFactorMaxRoughness (now g_flCloakBlurFactorMaxRoughness1), g_flCloakBlurFactorMinRoughness (now g_flCloakBlurFactorMinRoughness1), g_flCloakBlurNoiseAmount (now g_flCloakBlurNoiseAmount1), g_flCloakRefractAmount (now g_flCloakRefractAmount1), g_flSelfIllumFresnelMaskExponent (now g_flSelfIllumFresnelMaskExponent1).

**In game:** Something is drawn, and it is wrong. The game no longer reads a name that its materials use, and falls back to a value of its own. The rest of the mod works.

**A mod manager should** install it with a warning. It is still worth wearing. Say that a game update broke part of its look, and look for a newer version.

**How we know:** This pak was put in the game on build 6947. The skin shows, but the suit no longer blurs what is in it: the cereal and the fur are sharp through the milk, where 1.0.3 is cloudy.

**What Magician's linter says:** It reports M150.
