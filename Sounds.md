---
title: "Sounds"
nav_order: 11
---

# Sounds

The kit plays sounds from slots in **Project Settings > Game > Friendslop Kit**. An empty
slot is silent. Only the menu hover and click sounds are filled, so your game's sounds
are yours to add.

| Slot | When it plays |
|---|---|
| Hover Sound, Click Sound | The pointer moves onto a button, a button is pressed |
| Back Sound | Going back a page or closing a menu |
| Tick Sound | A slider moves a step |
| Open Sound | The pause menu opens |
| Default Footsteps | Each step. One is picked at random |
| Surface Footsteps | Steps on ground with a particular physical material |
| Jump Sounds, Land Sounds | Landing is louder after a longer fall |

**Footsteps by surface.** Add an entry to Surface Footsteps for each kind of ground, with
its physical material and its sounds. The kit has physical materials for grass, dirt,
sand and snow in its `PhysicalMaterials` folder.

## Volume sliders

The settings screen has a slider for each kind of sound. For your sounds to follow one,
set their **Sound Class** to one of these, in the plugin's `Audio/Mix` folder:

| Slider | Sound class |
|---|---|
| Music | `SC_Music` |
| Effects | `SC_Effects` |
| Voice | `SC_Voice` |
| Interface | `SC_Interface` |

Master volume always applies to everything. To use your own classes and sound mix, set
them in the kit settings under Audio.

The game keeps playing sound while its window is in the background.
