# Cleanup log

Every deletion, with what it was, its size and why. Source, personal files and the installed game are never deleted.

| Date | Path | Size | Why |
|---|---|---:|---|
| 2026-11-13 | `Resonant_Firestorm_Addon_1.12\_AddonBuild\compile-112-054\release-root\` except `data\mod.*` and `data\mod_l.*` (2,555 files: maps, scripts, ini, `data\mod\` art) | 1,575,678,106 bytes (1.47 GiB) | Staging copies made by `merge_refraction_beams_112_054.py`, byte-identical to `release-candidate\` (the 053 root), already packed into `ai-candidates\compile-112-054.big` with round-trip hashes verified. The two new streams (448 MiB) are kept for `verify_refraction_beams_112_054.py`. To rebuild: delete `release-root\`, rerun merge, package, verify. |
| 2026-11-13 | `Resonant_Firestorm_Addon_1.12\_AddonBuild\ai-candidates\compile-112-054.big` | 2,044,654,511 bytes | Option C candidate, not deployed (judged too small to ship alone). Branch `perf/refraction-beams-054` is pushed to origin, so git holds the source. It must be rebuilt on top of 055 when it ships anyway. |
| 2026-11-13 | `Resonant_Firestorm_Addon_1.12\_AddonBuild\compile-112-054\` | 1,212,818,967 bytes | Compile output and staging streams of the deleted 054 candidate; its pipeline regenerates them. |
| 2026-11-13 | `Resonant_Firestorm_Addon_1.12\_AddonBuild\ai-candidates\compile-112-052.big` | 2,044,651,581 bytes | Superseded by 053 (rollback) and 055 (deployed). Before deletion, its `mod.manifest` and `mod_l.*` (9 MB), needed by the 055 alias control, were copied to `_AddonBuild\baseline\lod-alias-control-052`. `tools\verify_balance_r6_053.py`, which compared 053 with 052, can no longer be rerun; its passing result stays in `reports\revision-112-r7b-balance-validation.json`. |
| 2026-11-13 | `Resonant_Firestorm_Addon_1.12\_AddonBuild\compile-112-052\` | 9,607,756 bytes | 052-era compile output (CrawlerInfantryExit052 stream, reference stream); superseded. |
| 2026-11-13 | `Resonant_Firestorm_Addon_1.12\_Balance\deploy-backup-2026-11-12\` | 4,221,591,448 bytes listed, 2,044,651,666 freed | Backup of the 052 deployment taken before round 6; 053 is now the one rollback. Its `Firestorm_1.12.big` was a hard link to the unchanged base, which is still present elsewhere, so removing it freed nothing. |

Total freed on 2026-11-13: 7,356,384,481 bytes (6.85 GiB). Free space on C: went from 115 to 122 GiB.

Kept on purpose (2026-11-13):
- `ai-candidates\compile-112-055.big`: deployed, hard-linked to the project-root runtime.
- `ai-candidates\compile-112-053.big`: the one rollback.
- `compile-112-053\`: holds the mod stream that 055 still carries.
- `compile-112-055\release-root\`: hard links into `release-candidate\` plus 4 small alias files; the 055 verifier reads it.
