---
title: "Interacting, carrying and the hotbar"
nav_order: 9
---

# Interacting, carrying and the hotbar

## Something a player can use

For a door, a button or a shop:

1. Open the actor's Blueprint. In **Class Settings > Interfaces**, add
   **FK Interactable**.
2. Implement `Interact`. It runs on the host, so replicate whatever it changes.
3. Optionally implement `GetInteractionPrompt` (the word after the key, such as "Open")
   and `CanInteract` (return false to hide the prompt).

`CanInteract` runs on the player's own machine and again on the host. Any variable it
reads must be replicated. The actor needs collision that blocks the Visibility channel.

## Something a player can carry

The short way: make a Blueprint child of `FKPhysicsProp` and choose a static mesh that
has simple collision. `BP_RubberDuck` is an example.

- `Color` tints the materials. Turn off `bTintMaterials` for a mesh with its own colours.
- The mesh's mass decides whether it can be lifted (`MaxCarryMass` on the character).

To make another actor carryable, add the **FK Grabbable** component to it. The actor
must have:

- a mesh as its root, with **Simulate Physics** on
- **Replicates** and **Replicate Movement** on
- **Component Replicates** off on that root, or it jitters

| `FKGrabbableComponent` | |
|---|---|
| `Icon`, `IconTint` | The hotbar picture |
| `PromptText` | The word in the prompt |
| `HoldDistance` | How far in front it is held, in cm |
| `ThrowSpeedScale` | Below 1 for something that should feel heavy |
| `FollowDelay` | How far behind the thrower other players see a throw, in seconds |
| `OnGrabbed`, `OnReleased` | Events on every machine |
| `OnThrown` | An event on the host, with the velocity |
| `IsCarried`, `GetCarrier`, `IsStowed` | Its state |

## The hotbar

Each player has a row of slots. Things picked up fill it from left to right, and only
the selected one is in hand. Things do not stack.

| Kit setting | Default | |
|---|---|---|
| Enable Hotbar | On | Off, a player carries one thing at a time and no bar shows |
| Hotbar Slots | 4 | 1 to 9 |

## From your own code

On the character's `FKInteractionComponent`:

| Function | |
|---|---|
| `GetCarriedActor`, `GetSlotItem`, `GetSelectedSlot`, `HasFreeSlot` | What a player has. Right on every machine |
| `Grab`, `Drop`, `Throw` | Host only: make a player take or let go of something |
| `SelectSlot`, `CycleSlot` | The local player's selection. The first slot is 0 |
| `GetFocusedActor`, `OnFocusChanged` | What the local player is looking at |

## Who decides

Picking up, dropping and throwing happen at once on the player's own machine, and the
host passes them on. This keeps them quick on a slow connection. It also means the host
trusts players: it suits games among friends, not competitive ones.
