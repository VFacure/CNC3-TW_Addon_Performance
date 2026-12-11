# CNC3-TW_Addon_Performance

A performance audit of the former Resonant Firestorm Addon 1.12 for Command & Conquer 3: Tiberium Wars (and its Kane's Wrath port, Flaming Resonance). Players reported lag, even in a 1v1. The audit asked one question: what does the addon add on top of plain Firestorm 1.12 that could cost frame time?

It is finished (closed 2026-11-15). **Short answer: the addon is within the range of the base mod.** The lag that started the audit came from the engine and from an old Minimap Rotator build, and both have since been fixed in their own projects.

## How it was measured

Static analysis of the addon's XML and compiled streams against native Firestorm, with no game launched. Each tool in `tools/` writes a report to `reports/`, and `python tools/run_all.py` regenerates them all. The tools count objects, shots, area queries, particles, triangles and memory, not milliseconds. The in-game measurements that would turn those counts into milliseconds are written up in `TEST_REQUESTS.md`; none had been recorded when the audit closed.

A finding counted as significant if it cost about 3 ms or more per frame in a 1v1, if it caused bursts of work 5 times or more the worst native equivalent, or if it used 100 MiB or more of the 32-bit address space.

## Findings, worst first

1. **Laser-refraction cascades** (Nod Offensive and Defensive Crawlers, Obelisk of Revelation, GDI Paladin). Each laser hit spawns helpers that refire every logic frame, for three stages. Worst case per shot: 222 objects, 1,111 shots, 2,220 area queries and up to 111 beams on screen. That is 8.5 times the objects and 55 times the area queries of the native Spider Drone prism laser, which uses the same design at a slower cadence. Shrinking the logic side would change damage, so it was left alone. Hiding the stage-2 and stage-3 beams (damage identical, proven asset by asset) was built on a branch, but not shipped: it saves only an estimated 1 to 5 ms during a worst-case burst.
2. **Memory.** The addon's stream is 129 MiB (43%) larger than native, mostly imported textures at about 2.7 times native size. Large Address Aware, already on, covers it. It is not an fps cause.
3. **A real defect found on the way (not performance):** the low-detail copy of the stream (`data/mod_l`) had gone stale and was missing an armor entry. It was regenerated and checked entry by entry against the main stream, then deployed.

Everything else looked at, including the crawler AI helpers, periodic area scans, per-frame guns, particle effects, unit models and the AI definitions, sits in the native range. The reasons are in the "Examined, not worth touching" table.

## Where to read more

- [`docs/FINDINGS.md`](docs/FINDINGS.md): every finding with its evidence, the fixes and how each was proven not to change gameplay.
- [`docs/RECON.md`](docs/RECON.md): the survey of the addon's sources and what was compared against what.
- [`docs/BENCHMARKS.md`](docs/BENCHMARKS.md): the in-game benchmark method.
- [`docs/CLEANUP_LOG.md`](docs/CLEANUP_LOG.md): files deleted during the work.
- [`reports/`](reports/): the generated reports.

No game files are stored here. The tools read a local copy of the addon and of native Firestorm.
