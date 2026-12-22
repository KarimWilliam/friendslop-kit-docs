---
title: "Player settings"
nav_order: 5
---

# Player settings

The settings screen has four tabs and opens from the main menu and the pause menu.
Changes take effect at once and are saved when the screen closes.

| Tab | What is on it |
|---|---|
| Graphics | Quality, window mode, resolution, VSync, frame limit, resolution scale, field of view |
| Audio | Output device; master, music, effects, voice and interface volume |
| Controls | Mouse and gamepad sensitivity, invert look, hold or toggle crouch, keyboard and gamepad bindings |
| Voice | Microphone, open microphone or push to talk, microphone volume and sensitivity, noise suppression, a level meter |

## Default controls

| Action | Keyboard and mouse | Gamepad |
|---|---|---|
| Move, look | W A S D, mouse | Left stick, right stick |
| Jump | Space | A |
| Crouch | Left Ctrl | B |
| Sprint | Left Shift | Left stick button |
| Interact, pick up, put down | E | X |
| Throw | Left mouse button | Right trigger |
| Choose a hotbar slot | 1 to 9, mouse wheel | D-pad left and right |
| Push to talk | V | Left shoulder |
| Mute microphone | M | None |
| Ready up | Enter | D-pad up |
| Text chat | T | None |
| Pause menu | Escape | Start |

Players can change every action except look, pause, the hotbar number keys, the mouse
wheel and the gamepad sticks. Giving an action a key that is already taken swaps the two.

F3 (a developer overlay with lobby and voice details) and F4 (third-person view) are
fixed keys, and also work in a shipped game.

## Reading and changing settings in Blueprint

`FKUserSettings` holds everything the engine's own `GameUserSettings` does not: volumes,
sensitivity, field of view, and voice options.

1. Call `Get` on `FKUserSettings`.
2. Change a value, for example `FieldOfView` or `MasterVolume`.
3. Call `Apply` to make it take effect and `Save` to write it to disk.

Bind to `OnChanged` to react when the player changes something.

## Key bindings and prompts

`FKInputSubsystem` (a local player subsystem) owns the input actions and the bindings:

| Function | |
|---|---|
| `GetKeyBindings`, `RebindKey`, `ResetKeyBindings` | For a settings screen of your own |
| `IsUsingGamepad` | Whether the player last touched a gamepad |
| `GetPromptKeyName` | The key to show in a prompt, as text. Give it a binding's ID, such as `Interact` |
| `GetPromptKeyMarkup` | The same as a picture, for an `FK Rich Text` widget |

The input actions are variables on the same subsystem (`JumpAction`, `InteractAction`
and so on), so your own Blueprints can listen to them. For actions of your own, use the
engine's Enhanced Input and add your own mapping context beside the kit's.
