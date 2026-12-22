---
title: "Character"
nav_order: 6
---

# Character

Every player gets `BP_FriendslopCharacter`: first person for its own player, a full
animated body for everyone else. It walks, sprints, crouches, jumps, carries things and
speaks.

## Changing values

Copy `BP_FriendslopCharacter` from the plugin's `Blueprints` folder into your project,
set the copy as **Character Class** in **Project Settings > Game > Friendslop Kit**, and
edit its Class Defaults.

| Value | Where | Default |
|---|---|---|
| `StandEyeHeight`, `CrouchEyeHeight` | Class Defaults, Camera | 135, 88 cm |
| `MaxLookPitch` | Class Defaults, Input | 85 degrees |
| `SprintSpeedMultiplier` | Character Movement component | 1.6 |
| `InteractRange` | Interaction component | 250 cm |
| `MaxCarryMass` | Interaction component | 150 kg |
| `ThrowSpeed` | Interaction component | 1300 cm a second |

Walk speed, jump height and gravity are the engine's own values on the Character Movement
component.

Mouse sensitivity, invert look and crouch mode come from each player's own settings.

## Using your own model

1. Import a skeletal mesh and its animations.
2. Make an Animation Blueprint for its skeleton with `FKAnimInstance` as the parent
   class. The parent works out the values below; your graph only reads them.
3. In your copy of the character, open the **Body** section and set:
   - `BodyMesh` and `AnimBlueprint`.
   - `ThrowAnimation`, if you have one. It plays in the slot named in
     `ThrowAnimationSlot`, so the Animation Blueprint needs a Slot node with that name.
   - `ColourSlots`: the names of the material slots that take the player's colour, and
     `DarkColourSlots` for a darker shade. `ColourParameter` is the name of the colour
     parameter in those materials.
4. Leave `bFitBodyToCapsule` on to scale the model to the character's height. Turn it
   off to keep the model's own size and use `BodyScale`.

`ABP_FriendslopCharacter` is a working example of the graph.

| `FKAnimInstance` value | Meaning |
|---|---|
| `Speed`, `bMoving` | Speed along the ground, and whether to play a moving animation |
| `MoveForward`, `MoveRight` | Direction of travel, for a directional blend space |
| `ScaledMoveForward`, `ScaledMoveRight` | The same, 0 when still, for a blend space with an idle in the middle |
| `MovePlayRate` | Play rate: 1 when walking, more when sprinting |
| `bCrouching`, `bInAir`, `bCarrying` | States |
| `UpperBodyWeight` | Blend weight for the carry and throw pose on the upper body |
| `LookPitch`, `LookBlend` | Where the player looks, in degrees and as an aim offset value |

## Colours

Players pick a colour on the main menu. It is saved in their profile and seen by
everyone. The host can change it in play with `SetBodyColor`.

The list of eight colours is in C++, in `FKCosmetics.cpp`. To change it you need the
plugin's source in your project's `Plugins` folder and a compiler.

## The character on the main menu

The menu shows the player's character beside the panel. On your own menu map, place:

- a Camera Actor with the actor tag `FKMenuCamera`: the view behind the menu
- any actor with the tag `FKMenuCharacter`: where the character stands and faces

## Useful functions

`FKCharacter` has `GetViewPoint` (eyes and look direction, right on every machine),
`GetAimPitch`, `IsCarrying`, `GetBodyColor` and `SetThirdPersonView`.
