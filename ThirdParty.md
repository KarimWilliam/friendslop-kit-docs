---
title: "Third-party notices"
nav_order: 12
---

# Third-party notices

The kit includes work by others. This page says what you must do when you ship a game
made with it.

| What | Where in the plugin | Licence | When you ship |
|---|---|---|---|
| RNNoise 0.1.1, noise suppression for voice chat | `Source/ThirdParty/RNNoise` | BSD 3-clause | **Include the notice** in `RNNoise_LICENSE.txt` with your game, for example on a credits page or in a text file |
| Fredoka font | `Content/UI` | SIL Open Font License 1.1 | **Include the copyright and licence** from `Fredoka_OFL.txt` with your game. Do not sell the font by itself |
| Gamepad button pictures, "Input Prompts" by Kenney | `Content/UI/Icons/Keys` | Creative Commons Zero | Nothing |
| Menu hover sound, "UI hover item" by steaq | `Content/Audio/UI` | Creative Commons Zero | Nothing |
| Menu click sound, "Ping Bing" by GameAudio | `Content/Audio/UI` | Creative Commons Zero | Nothing |

If you use the engine's voice chat (**Use Kit Voice** off), RNNoise is still part of the
plugin, so keep its notice. If you replace the font in `DA_UIStyle` and no longer ship
Fredoka, its notice is not needed.

Unreal Engine and Steam have notices of their own. See their licence terms.
