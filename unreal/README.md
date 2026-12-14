# JAMECA-MART 3D (Unreal Engine 5)

A third-person, realistic remake of the phone game. You can still swing the mop, but now in real time: hybrid combat with live attacks and dodges, plus a quick menu for skills and items, FF7 Remake style.

## What's in here so far
- `Data/*.json`: every piece of game data pulled from the phone version. That's the 5-night story, day objectives, all dialogue, the 20+ enemies and bosses, items, gear, skills, street weapons and the XP curve. The C++ loads these, so the 3D game tells the same story.
- `Scripts/build_greybox.py`: builds the world out of grey blocks in the editor, laid out exactly like the phone maps. That's the store interior (shelves, coolers, counter, register, hot dog roller), the parking lot with pumps and a lowrider, the back alley, and Florence Ave with buildings, palms, streetlights and the road. Interactive objects are already tagged (`Pickup_a`, `Register`, `Loot`, `BusStop`...) so the gameplay code can find them.

## PC setup (Alienware)
1. **Epic Games Launcher**: install it, sign in, go to Unreal Engine > Library, and install the latest version (**5.9**). It's about 100 GB, so let it run.
2. **Visual Studio 2022 Community** (free). In the installer, check **"Game development with C++"**, and in the right-hand panel also check the **Unreal Engine installer** option and the latest **Windows 11 SDK**.
3. **Git for Windows** and **Git LFS** (Git LFS handles the huge art files).
4. **Create the project**: Unreal Engine > Games > **Third Person** template > set it to **C++** (not Blueprint) > Starter Content **on** > name it **JamecaMart** (no spaces or dashes) > Create.
5. **Claude Code** on the same PC, so Claude can write code straight into the project and run the editor scripts.
6. **Run the greybox**: in the editor, Edit > Plugins > search "Python Editor Script Plugin" > enable it > restart. Then File > New Level > Basic, save it as `Content/JamecaMart/Maps/Florence`, and run Tools > Execute Python Script > `Scripts/build_greybox.py`.

## Free assets plan ($0)
Everything here is free on Fab or from Epic. Claim each one with your Epic account. Once Claude in Chrome is on the Alienware, Claude can do the claiming for you.
- **Quixel Megascans** (the whole library went free again in Nov 2026): scanned concrete, asphalt, brick, trash, dumpsters, debris and street clutter. Use it to make the store and Florence Ave look real.
- **Quixel Megaplants** (free, UE 5.7+): palm trees and LA street plants.
- **MetaHuman** (free): realistic Jamekas, Keisha, Walt, Marcus, Sinclair and the crews.
- **City Sample** (free, from Epic): realistic city streets, traffic and parked cars. We'll restyle it into 90s South Central.
- **Game Animation Sample** (free, from Epic): hundreds of pro third-person animations (walk, run, turn, dodge) with motion matching.
- **Mixamo** (free, Adobe): punches, bat swings, hit reactions and deaths for the fights.
- **Fab's monthly free picks**: they rotate, so we check them each month and grab anything that fits (stores, streets, cars, weapons).
- **What we'll make ourselves:** the JAMECA-MART signs, store branding and 90s posters (textures Claude can generate), plus anything we can't find free.

## Build order
1. Greybox world + third-person movement (walk from the counter out to Florence)
2. Interact system: shelves, register save, NPC talk, dialogue box
3. Combat v1: light/heavy attack with the mop, dodge, lock-on, enemy AI, one fight with Pager Pete
4. Skills/items quick menu (time slows while it's open), Keisha as an AI partner
5. Day/night cycle and the 5-night story driven by `Data/story.json`
6. Real art: MetaHuman for Jamekas, Keisha and the crew, plus store, street and lowrider assets from Fab
7. Street weapons, the Swap Meet, the park, bosses, and the ending
