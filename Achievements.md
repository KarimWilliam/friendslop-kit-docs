---
title: "Achievements"
nav_order: 10
---

# Achievements

Achievements go through Steam. Create them on the Steamworks site, then list their API
names in `Config/DefaultEngine.ini`, under `[OnlineSubsystemSteam]`, numbered from 0
with no gaps:

```ini
Achievement_0_Id=ACH_FIRST_ROUND
Achievement_1_Id=ACH_OPEN_50_DOORS
```

Steam ignores any achievement that is not in this list. [Setup](Setup.md) has four names
that work with the test app 480.

## Giving one out

| Node | Call it on | |
|---|---|---|
| `Unlock Achievement` | The player's own game | For the local player |
| `Grant Achievement To Player` | The host | For one player |
| `Grant Achievement To All Players` | The host | For everyone in the game |

Unlocking one twice does no harm.

## Counting towards one

For "open 50 doors", call `Add Achievement Progress For Player` (or `For All Players`)
on the host with Amount 1 and Target 50 each time a door opens. It unlocks at the
target. The count is kept in the player's profile, so Steam itself shows no progress bar.

## An achievements screen

On `FKAchievementSubsystem`:

| Function | |
|---|---|
| `GetAchievements` | Every achievement with its title, description and state |
| `GetAchievementCounts` | For a "12 of 30" line |
| `OnAchievementUnlocked`, `OnAchievementsLoaded` | Events |
| `ShowAchievementsOverlay` | Opens Steam's own list |
| `ResetAllAchievements` | For testing. Does nothing in a Shipping build |
