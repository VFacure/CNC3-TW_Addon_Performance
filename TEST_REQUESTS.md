# In-game test requests

The static audit cannot measure milliseconds, so these are the in-game measurements that would settle its open questions: exact steps, what to record, and a block to paste the result into.

**How to measure fps (any of these):** the TWEngine profiler from the engine project if you already run it (it also reports logic frames per second, which shows game-speed slowdown); otherwise RivaTuner/MSI Afterburner or FRAPS overlay. Use the same tool, resolution and settings for every run.

## #1 Is the lag the addon's or the base mod's? (most important, about 25 minutes)
Purpose: compare the addon against plain Firestorm 1.12 on the same machine, same map, same opponent.

1. Pick one 2-player map you know lags (write its name below). Skirmish, you vs one **Hard** AI, same factions both times (say which), default game speed.
2. Run A, **plain Firestorm 1.12**: launch it with a launcher that loads only `Firestorm_1.12.big`. Make a launcher (a copy of the native Firestorm 1.12 `.skudef`) and put it next to the addon's `Resonant_1.12.skudef` (it uses the same base BIG and does not touch the addon; keep the short name, long launcher paths failed to boot before). Delete it after the test if you like.
3. Run B, **the addon**: the normal `Resonant_1.12.skudef`.
4. In each run play about 10 minutes the same way (build up, one big fight). Record: average fps at minute 2; average and lowest fps during the biggest fight; and whether the game itself visibly slowed down (units moving in slow motion).
5. Note whether the lag is **constant**, **only during fights**, or **gets worse the longer the match runs**.

Paste here:
```
Map / factions:
A (plain Firestorm 1.12): minute 2 fps =   ; big fight avg / min fps =   /   ; slow motion? ; pattern:
B (addon):               minute 2 fps =   ; big fight avg / min fps =   /   ; slow motion? ; pattern:
```

## #2 Nod laser-refraction stress test (about 10 minutes)
Purpose: check finding F1 (`docs/FINDINGS.md`): the Nod Offensive Crawler's laser spawns chains of refraction helpers that may create hundreds of objects per shot when it hits a group.

1. Addon, skirmish, you as **Nod** vs one **Easy** GDI AI on a small map.
2. Take the **Offensive Crawler** as your free crawler. Let the AI build a base, then move the crawler (or its deployed form) into range of the AI base or of a group of AI units and let it fire for about a minute. Do nothing else.
3. Record fps (average and lowest) **before** it starts firing and **while** it fires into the group or base. Also note: does one shot visibly destroy several units or buildings at once?
4. Optional comparison: the same with a native unit group of similar cost firing at the same base.

Paste here:
```
fps before firing (avg/min):
fps while the crawler fires into a group or base (avg/min):
one shot kills several things at once? (yes/no, what):
```

## #3 compile-112-055 (deployed 2026-11-13): boot check and low detail (about 5 minutes; not blocking)
Purpose: 055 is the deployed 053 with only its low-detail alias (`data/mod_l.*`) regenerated. Gameplay data is byte-identical to 053; this checks that the game loads it at both detail levels.

1. Boot the addon with your usual settings; start a skirmish (any map, any faction) and play one minute.
2. Set the graphics detail to **Low** (or the lowest preset), restart the game if it asks, and start a skirmish again. Pick **GDI** and build or spawn a **Mastodon** if you can reach it quickly (its armor was the entry missing from the old alias); otherwise any match for one minute is enough.
3. Put your detail setting back.

Paste here:
```
boots and plays at normal detail (yes/no):
boots and plays at low detail (yes/no; Mastodon seen?):
anything odd (missing models, crash, error text):
```
If it does not boot, roll back by copying `Resonant_Firestorm_Addon_1.12\_AddonBuild\ai-candidates\compile-112-053.big` over `%USERPROFILE%\Documents\Command & Conquer 3 Tiberium Wars\Mods\Resonant_Firestorm_Addon_1.12\Resonant_Firestorm_Addon_1.12.big`.

The earlier #3 (option C beams, compile-112-054) is on hold: 054 is not deployed. It returns when option C ships with a later build.
