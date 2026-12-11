# Benchmarks: protocol and results

Written 2026-11-13. **No result has been recorded yet.** Every number below is to come from one test machine (i7-7700, RX 580); the static audit never launches the game.

## Protocol
**Fixed for every run:** the same machine, resolution, graphics preset and fps tool. Use the TWEngine profiler if installed (it also shows logic frames per second, the game-speed slowdown); otherwise RivaTuner or FRAPS. Game speed stays at default. Close other heavy programs.

**Scenario (1v1):** one 2-player map named in the result row, skirmish, the player vs one AI, the same factions every time.

**What to record:**
- average fps at minute 2;
- average and minimum fps during the biggest fight;
- whether units visibly move in slow motion (logic overrun);
- the pattern: constant, only in fights, or worse over time.

**A/B comparisons:**
1. **Base vs addon (TEST_REQUESTS #1):** plain Firestorm 1.12 (`staging/FS_1.12.skudef`) against the addon. A replay cannot be shared here because the gameplay data differs. Play the same opening and one big fight of about 10 minutes each time, and compare the patterns more than single numbers.
2. **Refraction stress (TEST_REQUESTS #2):** a Nod Offensive Crawler firing into a group or base. Measure fps before firing and while firing.
3. **Builds with identical gameplay data (deterministic):** record one replay of scenario 2 on the deployed build, then play the same replay on the other build. This applies to option C against 055, whose gameplay entries are byte-identical. Unknown: whether SAGE accepts a replay across builds whose archive differs only in draw data. If it refuses, fall back to scenario 2 played by hand three times per build, and compare the medians.

## Builds
| Build | What | Status |
|---|---|---|
| `compile-112-053` | round 6 | rollback |
| `compile-112-055` | 053 plus the regenerated low-detail alias; gameplay bytes identical to 053 | deployed 2026-11-13 |
| `compile-112-054` (branch `perf/refraction-beams-054`) | 053 plus option C (stage-2/3 refraction beams hidden) | parked; rebuild on top of 055 when it ships |

## Results
| Date | Request | Build | Map / factions | Minute-2 fps | Fight avg / min fps | Slow motion | Pattern | Notes |
|---|---|---|---|---:|---|---|---|---|
| | | | | | | | | |
