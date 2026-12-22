---
title: "Voice chat"
nav_order: 4
---

# Voice chat

Voice chat works as soon as the config from [Setup](Setup.md) is in place. It has noise
suppression, so fans and keyboards are removed before a voice is sent.

## How it behaves

- In the lobby everyone hears everyone. On the game map a voice comes from the
  character, fades with distance and is muffled by walls.
- Each player chooses an open microphone or push to talk (V), and can mute their own
  microphone (M).
- Every player is brought to the same loudness, so a quiet microphone is still heard.
- In the pause menu's player list, each player can be turned up, turned down or muted.
  The choice is remembered for later games.
- The HUD names who is talking, and a marker shows above their head.

Voice goes from the speaker to the host, and from the host to the players in range.

## Changing how far voices carry

Open the Sound Attenuation asset `SA_Voice` in the plugin's `Audio` folder. Distance,
fade and wall muffling are the engine's own settings there. To keep your changes safe
from plugin updates, copy the asset into your project and set the copy as **Voice
Attenuation** in the kit settings.

## Kit settings

| Setting | Default | |
|---|---|---|
| Lobby Voice Is Global | On | Off, voices fade with distance in the lobby too |
| Use Kit Voice | On | Off uses the engine's own voice chat, which has no noise suppression. Every player must run the same value |
| Voice Attenuation | `SA_Voice` | How voices carry on the game map |
| Clean Up Voices | On | Removes rumble and hiss from the voices a player hears |
| Voice Low Cut Frequency | 120 | Sound below this, in Hz, is removed |
| Level Voice Loudness | On | Brings every player to the same loudness |

## Using voice in your game

On a character (`FKCharacter`):

- `IsTalking` is true while that player's voice is playing on this machine.
- `GetVoiceLevel` is how loud they are right now. Use it to drive a light, a mouth or a
  monster that hears players.

Both are always off for the local player's own character. For the local player, use the
player controller (`FKPlayerController`):

| Function | |
|---|---|
| `IsSpeaking` | True while your speech is being sent |
| `GetMicLevel` | Your microphone's level, for a meter |
| `SetMicMuted`, `IsMicMuted` | Your own microphone |
| `SetPlayerMuted`, `SetPlayerVolume` | How you hear one other player |
| `RequestMicTest` | Keeps the microphone open for a level meter. Call it every frame while the meter shows |

## If nobody can hear you

1. Check **Settings > Voice**: the right microphone is chosen and the level bar moves
   when you speak.
2. Check that you are not muted (M) and not on push to talk without holding the key.
3. Check that `bRequiresPushToTalk=true` is in your `DefaultGame.ini`
   ([Setup](Setup.md)).
4. Every player must run the same build with the same `VoiPSampleRate`.
