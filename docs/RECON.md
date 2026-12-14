# Recon: what the addon is and what it adds over Firestorm 1.12

Updated 2026-11-13. Read-only survey; nothing in the addon project was changed.

## Runtime shape
- Three files: the untouched `Firestorm_1.12.big` (2,176,939,782 bytes), `Resonant_Firestorm_Addon_1.12.big` (2,044,653,983 bytes, `compile-112-053`, runtime revision 12), and `Resonant_1.12.skudef`, which mounts the addon first.
- The addon ships a **complete merged global stream** (`data/mod.*`), not a delta: native Firestorm assets are kept byte-for-byte where unchanged (materializer, manual ch. 80.3), addon assets are appended. Mission streams are patched copies.
- TW engine facts used here (from the TW engine improvements project's engine map): logic runs at **15 Hz**, rendering is capped at 30 fps, both on **one thread**; when a frame overruns, fps and game speed fall together. The installed engine has Large Address Aware (4 GiB address space) since 23 Oct 2026.

## Sources and baselines used
| What | Where | Notes |
|---|---|---|
| Addon authored source | `_AddonBuild/source/mod.xml` (7,134 includes) + `CrawlerAI.xml`; later patches `Arrival039-041.xml`, `OpeningCrawler042.xml`, `CrawlerInfantryExit052.xml` | `tools/common.py: addon_defs()` resolves them, later files win. |
| Addon compiled stream | `_AddonBuild/release-candidate/data/mod.*` | 26,298 assets, 428.1 MiB binary. |
| Native Firestorm 1.12 compiled stream | `_AddonBuild/baseline/data/mod.*` | 19,077 assets, 298.8 MiB. |
| Native 1.12 gameplay XML | `_AddonBuild/inputs/firestorm-112-source.pkl` | 4,223 gameplay declarations (objects, weapons, OCLs, upgrades...). |
| Native FX and models XML | `..\CNC3-TW_Misc\Firestorm Unpacked\source\streams\BaseGameplay` | Firestorm 1.11.12 recovery; 1.12 changed gameplay, not the FX/art library. Stock-TW art used by native units is not in it. |
| Original Resonance source | `..\CNC3-TW_Misc\Tiberium Resonance Unpacked\Unpack\KWBuild\source` | Used to check whether imported values were changed on import. |

**Source = runtime check:** every addon-new asset compiled from the current source (`compile-112-053/mod_crawler.*`) is byte-identical to the release stream, except the four Defensive-crawler deployed objects, which come from the later `CrawlerInfantryExit052.xml` patch (and are read from that file). So the source-level analysis describes what the game runs.

## What the addon adds (from `reports/stream_diff.md`)
- **+7,221 assets, +129.3 MiB of global-stream binary (+43%)**, 240 native assets changed, none removed.
- By bytes: textures +57.3 MiB (387 added; median 170 KiB vs native 64 KiB), meshes +50.4 MiB (535), animations +17.0 MiB (508), GameObjects +2.1 MiB (334 new, 56 native overrides), the rest small.
- Gameplay content: Resonance units, crawlers (three per faction, mobile and deployed forms, veterancy variants), defenses, the crawler AI (controllers, providers, tokens, costed research timers), the balance rounds.
- AI definitions: the 236 `AIStrategicStateDefinition`, 159 `AIPersonalityDefinition` and 16 budget states are **byte-identical to native**. The 29 per-unit strategic-state XML files in `source/assets` are not included in the build.

## Git history
Addon repository `main` at `b192b91` (compile-112-053). Earlier relevant change: follow-up 034 (`reports/ai-performance-034-source.json`) removed 482 periodic startup adapters and made the 124 AI controller seeds single-shot; live fps was never measured after it.

## Tools (this project)
`python tools/run_all.py` runs, in order: `stream_diff`, `object_cost`, `fx_cost`, `helper_lifecycle`, `cascade`, `render_cost` (about 2 minutes). Each writes `reports/<name>.md` and `.json`.
