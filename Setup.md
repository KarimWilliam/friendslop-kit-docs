# Friendslop Kit: setting up a project

The kit is a plugin. It has no example project to download: you add a few lines to your
own project's config and it runs. This takes about five minutes.

## 1. Install and enable

1. Install Friendslop Kit from Fab into your engine.
2. Open your project (a Blank project is fine). In **Edit > Plugins**, enable
   **Friendslop Kit** and restart the editor. The Steam and voice plugins it needs are
   enabled with it.

Do not name your project `FriendslopKit`. A project and a plugin module with the same
name do not build.

## 2. Add the config

Close the editor and add these lines to the files in your project's `Config` folder.
If a section already exists in the file, add the lines to that section.

### `Config/DefaultEngine.ini`

```ini
[/Script/EngineSettings.GameMapsSettings]
GameDefaultMap=/FriendslopKit/Maps/L_Lobby.L_Lobby
EditorStartupMap=/FriendslopKit/Maps/L_Lobby.L_Lobby
GlobalDefaultGameMode=/Script/FriendslopKit.FKGameMode

[/Script/Engine.GameEngine]
!NetDriverDefinitions=ClearArray
+NetDriverDefinitions=(DefName="GameNetDriver",DriverClassName="/Script/SteamSockets.SteamSocketsNetDriver",DriverClassNameFallback="/Script/OnlineSubsystemUtils.IpNetDriver")
+NetDriverDefinitions=(DefName="BeaconNetDriver",DriverClassName="/Script/OnlineSubsystemUtils.IpNetDriver",DriverClassNameFallback="/Script/OnlineSubsystemUtils.IpNetDriver")
+NetDriverDefinitions=(DefName="DemoNetDriver",DriverClassName="/Script/Engine.DemoNetDriver",DriverClassNameFallback="/Script/Engine.DemoNetDriver")

[/Script/SteamSockets.SteamSocketsNetDriver]
NetConnectionClassName="/Script/SteamSockets.SteamSocketsNetConnection"

[OnlineSubsystem]
DefaultPlatformService=Steam
bHasVoiceEnabled=true

[OnlineSubsystemSteam]
bEnabled=true
SteamDevAppId=480
bInitServerOnClient=true

[Voice]
bEnabled=true

[/Script/Engine.AudioSettings]
VoiPSampleRate=Normal24000Hz

[/Script/Engine.RendererSettings]
r.DynamicGlobalIlluminationMethod=0
r.ReflectionMethod=0
r.Shadow.Virtual.Enable=0
r.AntiAliasingMethod=1
r.DefaultFeature.MotionBlur=False
```

What these do:

- **Maps and game mode.** The game starts on the kit's lobby map with the kit's game
  mode. Change the two map lines when you have your own menu map.
- **Network drivers.** Players connect through Steam. The `ClearArray` line matters:
  without it the engine keeps its plain IP driver, the Steam driver is ignored, and
  nobody can join.
- **Steam.** `480` is Valve's public test app ("Spacewar"), which lets you test with
  friends before you have an app of your own. Replace it with your own app ID to ship.
- **Voice.** Switches voice chat on and sends it at 24 kHz. Every player must run the
  same sample rate.
- **Renderer.** Makes the game run well on low-end graphics cards. It switches off
  Lumen, virtual shadow maps and motion blur, and uses FXAA, which leaves no trails
  behind moving characters. A new Unreal project has the heavy options on. If your
  project already has these settings, replace them.

### `Config/DefaultGame.ini`

```ini
[/Script/Engine.GameSession]
bRequiresPushToTalk=true
MaxPlayers=16

[/Script/UnrealEd.ProjectPackagingSettings]
+MapsToCook=(FilePath="/FriendslopKit/Maps/L_Lobby")
+MapsToCook=(FilePath="/FriendslopKit/Maps/L_Main")
+DirectoriesToAlwaysCook=(Path="/FriendslopKit/UI")
+DirectoriesToAlwaysCook=(Path="/FriendslopKit/Audio")
+DirectoriesToAlwaysCook=(Path="/FriendslopKit/Blueprints")
```

What these do:

- **`bRequiresPushToTalk=true`** stops the engine switching microphones on by itself.
  The kit controls the microphone (always on, push to talk, mute). This line is needed
  even if your game uses always-on voice.
- **`MaxPlayers`** is the most players a game accepts. Raise it together with the
  number of Player Start actors on your maps.
- **Packaging.** The kit's screens, sounds and character are named only in settings,
  so the engine does not know to include them in a packaged game. These lines include
  them. Without them a packaged game has no menus.

## 3. Run it

Open the project and press Play. You should see the main menu on the lobby map.

To test with two players on one PC without Steam, start two copies from a command
prompt. One hosts and the other joins it:

```
"<engine>\Engine\Binaries\Win64\UnrealEditor.exe" "<your project>.uproject" -game -nosteam -windowed -FKMicOff -FKAutoHost
"<engine>\Engine\Binaries\Win64\UnrealEditor.exe" "<your project>.uproject" -game -nosteam -windowed -FKMicOff -FKAutoJoin
```

To test over Steam, both players need Steam running, and each needs their own Steam
account.

## 4. Packaged builds and Steam

Packaging needs Visual Studio with the C++ game development tools, even for a
Blueprint-only project. The engine treats any project that uses the Steam plugin as a
code project when it packages. Working in the editor does not need it.

A packaged game that is started outside Steam needs a text file named
`steam_appid.txt`, containing only your app ID (`480` while testing), next to the
game's `.exe` in `<Your game>\Binaries\Win64`. Without it Steam does not start and only
local network games work. Do not ship this file in the build you upload to Steam.

## 5. Make it yours

All kit options are in **Project Settings > Game > Friendslop Kit**. Each one defaults
to the plugin's own assets, so change only what you replace:

- **Lobby Map and Game Map.** They default to the kit's two demo maps. Set them to your
  own maps, then update the two `GameMapsSettings` lines and the two `MapsToCook` lines
  above to match.
- **Character, menus, HUD, style, sounds.** Copy the kit's asset into your project,
  edit the copy, and name the copy in the settings. Editing the plugin's own assets
  works too, but an update of the plugin overwrites them.
- **Loading screen pictures.** Add your pictures under **Loading Screen**. One is
  picked at random each time a map loads; with none the screen is a plain colour. Set
  each picture's Texture Group to UI. The loading screens for hosting, joining and
  leaving are not shown inside the editor: run a standalone game to see them.
- **Button pictures.** On-screen prompts show a picture for each gamepad button. The
  pictures are the **Key Icons** list in the style asset (`DA_UIStyle`): swap them for
  another controller's, or add pictures for keyboard keys. A key with no picture shows
  its name.
- **Text chat.** T opens the chat box (the key can be changed on the Controls tab). To
  leave text chat out, delete `ChatText` and `ChatInput` from your copy of `WBP_HUD`.
- **Steam app ID.** Replace `480` in `DefaultEngine.ini` and in `steam_appid.txt`.

### Achievements (optional)

Steam only accepts achievements that are listed in config, numbered from 0 with no
gaps. These four belong to the test app 480, so achievements can be tried before you
have an app of your own. Replace them with the API names of the achievements you
create on the Steamworks site. Add to `Config/DefaultEngine.ini`, in the
`[OnlineSubsystemSteam]` section:

```ini
Achievement_0_Id=ACH_WIN_ONE_GAME
Achievement_1_Id=ACH_WIN_100_GAMES
Achievement_2_Id=ACH_TRAVEL_FAR_ACCUM
Achievement_3_Id=ACH_TRAVEL_FAR_SINGLE
```
