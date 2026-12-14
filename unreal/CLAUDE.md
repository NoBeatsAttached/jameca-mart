# JAMECA-MART 3D: instructions for Claude Code

You're building the Unreal Engine 5 remake of JAMECA-MART on Isaiah's Windows PC (Alienware). The phone version (`../index.html`, live on GitHub Pages and as a claude.ai artifact) is the source of truth for story, balance and content. All of its data is already exported to `Data/*.json`.

## Who you're working with
- Isaiah. He's direct, blunt and terse. No corporate softening.
- He tests live and catches issues himself. He's not a programmer: write all code yourself and give exact click-by-click editor steps when something has to happen in the editor.
- Budget is **$0**. Free assets only (Fab free listings, Megascans, Megaplants, MetaHuman, City Sample, Game Animation Sample, Mixamo).
- Keep the phone version working. People are actively playing it, so never break its saves.

## Decisions already made
- **Third person**, realistic look, Unreal **5.9**, **C++** project named **JameecusMart** (module API macro `JAMEECUSMART_API`, project folder `G:\UE_5.9\JAMEECUSMART`, repo cloned next to it at `G:\UE_5.9\jameca-mart`).
- **Hybrid combat**, FF7 Remake style: real-time light/heavy attacks, dodge and lock-on. A quick menu slows time for skills and items. Keisha is an AI partner from Night 2.
- Same story: 5 nights (Mon to Fri), day free-roam with objectives, bosses (Marcus, Lowrider Lou, Deacon, The Collector, Vance Sinclair), Swap Meet gear, street weapons dropped by armed enemies outside, SP-1200 side goal, Tia Rosa alley quest. See `Data/story.json`, `Data/enemies.json`, `Data/items_gear_skills.json`, `Data/npc_lines.json`.
- World layout matches the phone maps (1 tile = 150 cm). `Scripts/build_greybox.py` builds the store, lot, alley and Florence Ave greybox with tagged actors (`Pickup_a`..`Pickup_H`, `Register`, `Loot`, `Door`, `BusStop`, `Talk_*`, `Taco_Truck`). Gameplay code should find interactables by these tags.

## Build order (do these in order, one playable step at a time)
1. Run the greybox script in a new level `Content/JamecaMart/Maps/Florence` and confirm the third-person character can walk from the counter out to Florence Ave.
2. Interaction: a trace from the camera, prompt widget ("E / A: Grab Flamin' Chips"), shelves that restock hourly, register = save (USaveGame), NPC talk with a dialogue box fed from the JSON.
3. Combat v1: health/stamina component, mop light/heavy combo, dodge, soft lock-on, enemy base class with simple AI (approach, attack, stagger), damage numbers and health bars over enemies. First fight: Pager Pete in the store.
4. Quick menu (time dilation 0.1) for skills/items, XP and levels from `XPT`, loot and weapon drops.
5. Day/night cycle and the story state machine driven by `Data/story.json`.
6. Swap in real art: MetaHumans, Megascans surfaces, City Sample cars, Megaplants palms.

## Working rules
- Build after every change (`Build.bat` / Live Coding) and fix errors before handing back to Isaiah.
- Commit to git often with clear messages. Use Git LFS for `.uasset`/`.umap`.
- After each step, tell Isaiah exactly what to press to test it, in a few short lines.
