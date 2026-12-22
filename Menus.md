---
title: "Menus, HUD and style"
nav_order: 7
---

# Menus, HUD and style

Every screen is a Widget Blueprint in the plugin's `UI` folder that you can open and
rearrange. The behaviour is in a C++ parent class, which finds the widgets it needs by
name.

## Change the look of everything

Open `DA_UIStyle`. It holds the colours, the font, the size of each kind of text, the
shape of buttons and sheets, and the pictures for keys. Change a value and every screen
follows. To keep your changes safe from plugin updates, copy it into your project and
set the copy as **UI Style** in the kit settings.

## Change a screen

| Setting | Screen |
|---|---|
| Main Menu Widget Class | `WBP_MainMenu` |
| Pause Menu Widget Class | `WBP_PauseMenu` |
| HUD Widget Class | `WBP_HUD` |

Copy the screen into your project, set the copy in the kit settings, and edit it. The
settings screen, `WBP_Settings`, sits inside the main menu and the pause menu, so
replace it there.

- **Move or restyle** anything freely.
- **Remove** a widget by deleting it. The screen works without it.
- **Do not rename** the kit's widgets: the name is how the code finds them.
- **Add** your own widgets and give them your own logic.
- **Add a page**: put it in the `Pages` switcher and show it with `ShowPage`. In the
  settings screen, use the `Tabs` switcher and `ShowTab`.

The repeated parts are Widget Blueprints too: `WBP_Button`, `WBP_OptionRow`,
`WBP_SliderRow`, `WBP_KeyRow`, `WBP_LobbyEntry`, `WBP_PlayerEntry`, `WBP_HotbarSlot`.

## Build a new screen

These widgets are in the designer's palette and follow the style by themselves:

| Widget | Use |
|---|---|
| `FK Text` | Text. Pick a kind: Title, Heading, Label, Caption, Hud and so on |
| `FK Rich Text` | Text with key pictures between the words |
| `FK Panel` | A menu's sheet, or the dark backdrop |
| `FK Text Box`, `FK Slider`, `FK Meter` | Input and level bars |
| `WBP_Button` | The kit's button, with an On Clicked event |
| `WBP_OptionRow`, `WBP_SliderRow` | Settings rows |

For a full screen, use `FKScreenWidget` as the parent class. Override `HandleBack` for
Escape and the gamepad's B button, and call `FocusDefaultWidget` so a gamepad can move
through it.

## The HUD

`WBP_HUD` fills these in when they exist: `Hotbar`, `PromptText`, `PhaseText`,
`TalkersText`, `MicText`, `ToastText`, `ChatText`, `ChatInput`, `DebugText`.

**Text chat.** T opens the chat box, Enter sends, Escape cancels. `ChatLinesShown` and
`ChatLineSeconds` on the HUD set how much is shown and for how long. From Blueprint, use
`SendChatMessage` and `OnChatMessage` on `FKPlayerController`. To leave chat out, delete
`ChatText` and `ChatInput`.

**A short message on screen.** Call `ReportMessage` on `FKSessionSubsystem`.

## Prompts and button pictures

Prompts show a picture for gamepad buttons and a name for keyboard keys. Pictures are
the **Key Icons** list in `DA_UIStyle`: add one for any key, or swap the Xbox pictures
for another controller's.

## Loading screen

It shows on every map load, with a picture picked at random from **Loading Screen
Pictures** in the kit settings, or a plain colour when the list is empty. Set each
picture's Texture Group to UI. The screens for hosting, joining and leaving do not show
inside the editor: run a standalone game to see them.
