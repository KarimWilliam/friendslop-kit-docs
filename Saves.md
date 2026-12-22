---
title: "Saves"
nav_order: 8
---

# Saves

The kit keeps two kinds of save, in separate files:

- **The profile** belongs to each player: colour, muted players, voice volumes, last
  host options and achievement counts. It is loaded and saved by itself.
- **The run** belongs to the host: the state of your game's world, in a slot the host
  picks when hosting. Players who join play in the host's run.

## Save something in your level

1. Open the actor's Blueprint. In **Class Settings > Interfaces**, add **FK Saveable**.
2. Tick **SaveGame** on each variable to keep (in the variable's details, under
   Advanced).
3. Place the actor in a level.

Its position, rotation, scale and ticked variables are now saved and restored. Only the
host saves and loads, so replicate the variables if other players need to see them.

Optional functions of the interface:

| Function | Use |
|---|---|
| `OnAfterLoad` | Update the actor's look after its variables come back. Runs on the host |
| `OnBeforeSave` | Bring variables up to date just before saving |
| `IgnoresSavedTransform` | Return true to keep the actor where the level puts it |
| `GetSaveId` | A name of your own for the actor. Leave it for actors placed in a level |

**Game-wide values**, such as money or the current day, go in an actor of the same kind:
place one in the level, give it the interface and tick its variables. It is saved per
map: values from the game map are not given to an actor on the lobby map.

Only actors placed in a level are restored. Things spawned during play are not.

## When it saves

- When the host presses Save in the pause menu.
- When the host returns everyone to the lobby.
- When the host leaves the game.

To save at another moment, call `SaveRun` on `FKSaveSubsystem` on the host.

Saveable actors also keep their state between the lobby and the game map when no save
slot is in use.

## Safety

Each save has a checksum and a backup of the version before it. If the file is damaged,
the backup is loaded and the player is told.

## Functions

On `FKSaveSubsystem`:

| Function | |
|---|---|
| `GetSlotCount`, `GetSlotInfo` | What is in each slot, for a menu |
| `StartNewRun`, `LoadRun` | Choose the run before hosting |
| `SaveRun`, `DeleteRun` | |
| `HasActiveRun`, `GetActiveSlot` | |
| `OnRunSaved`, `OnRunLoaded` | Events with the result |
| `GetProfile`, `SaveProfile` | The local player's profile |

The number of slots is **Save Slot Count** in the kit settings (3 by default).
