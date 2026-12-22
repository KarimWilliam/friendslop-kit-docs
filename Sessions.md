---
title: "Hosting, joining and the lobby"
nav_order: 3
---

# Hosting, joining and the lobby

Players host and join through Steam lobbies. Without Steam running, or with the
`-nosteam` launch switch, the same menus and nodes work on the local network.

## What players can do

- **Host** a game that is open to anyone, to friends only, or by invite only.
- **Find** open games in a list, or join with a six-character **invite code**. The code
  is shown in the pause menu and stays valid for as long as the game is hosted.
- **Invite** Steam friends through the Steam overlay.
- The host can **kick** a player (they can come back) or **ban** one until the game is
  closed.

| Who can join | In the game list | Invite code | Steam invite |
|---|---|---|---|
| Anyone (`Public`) | Yes | Yes | Yes |
| Friends only (`FriendsOnly`) | For the host's friends | No | Yes |
| Invite only (`Private`) | No | Yes | Yes |

Players on different builds of your game do not see each other's games.

## Blueprint nodes

These nodes have On Success and On Failure pins:

| Node | What it does |
|---|---|
| `Host Friendslop Session` | Creates a game and opens a map for it. An empty Map Path opens the lobby map |
| `Find Friendslop Sessions` | Returns the open games |
| `Join Friendslop Session` | Joins one of the games that were found |
| `Join Friendslop Session By Code` | Joins the game with an invite code |

Everything else is on `FKSessionSubsystem`. In a Blueprint, right-click and search for
"FKSession" to get it.

| Function | Who calls it | What it does |
|---|---|---|
| `TravelToMap` | Host | Moves everyone to another map and keeps them connected |
| `SetLobbyLocked` | Host | Stops or allows new players joining |
| `LeaveSession` | Anyone | Leaves the game. When the host leaves, the game closes |
| `GetInviteCode`, `CopyInviteCodeToClipboard` | Anyone | The code of the current game |
| `ShowInviteOverlay` | Anyone | Opens the Steam invite window |
| `IsInSession` | Anyone | Whether this player is in a game |

Use the event `OnConnectionLost` to react when the host disappears. The kit already
returns the player to the main menu.

## The lobby flow

1. The host opens the lobby map. Players join and press Enter to ready up.
2. When everyone is ready a countdown starts. The host can also start from the pause
   menu without waiting.
3. Everyone travels to the game map together.
4. The host ends the round from the pause menu, or your game calls `EndRound`, and
   everyone goes back to the lobby.

The current step is the phase on the game state (`FKGameState`): `None`, `Lobby`,
`Starting` or `Playing`. Every player's game can read it.

| Where | Name | Use |
|---|---|---|
| `FKGameState` | `GetPhase`, `OnPhaseChanged` | Show or hide things by phase |
| `FKGameState` | `GetPhaseTimeRemaining`, `GetReadyPlayerCount` | A countdown, a "3 of 4 ready" line |
| `FKPlayerState` | `IsReady`, `SetReady`, `IsHost`, `OnChanged` | A player list |
| `FKGameMode` | `RequestStartRound`, `EndRound` | Start or finish from your own rules (host only) |

**Your game's rules** go in your own game mode: make a Blueprint child of `FKGameMode`
and set it as the game mode of your game map.

**Moving between maps yourself.** Switch off **Enable Lobby Flow** in the kit settings.
The phase then stays at `None` and nothing travels until you call `TravelToMap`.

## Kit settings

In **Project Settings > Game > Friendslop Kit**:

| Setting | Default | |
|---|---|---|
| Lobby Map | `L_Lobby` | The main menu and the lobby are the same map |
| Game Map | `L_Main` | Where a round is played |
| Default Max Players | 8 | What the host page starts on |
| Max Players Limit | 16 | The most the host page offers |
| Enable Lobby Flow | On | The ready-up flow above |
| Start Countdown Seconds | 5 | |
| Lock Lobby During Round | Off | On, nobody can join while a round is running |

For more than 16 players, raise **Max Players Limit**, the `MaxPlayers` line in
`DefaultGame.ini` ([Setup](Setup.md)) and the number of Player Start actors on your maps.
