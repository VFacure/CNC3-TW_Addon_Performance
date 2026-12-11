# Spawn cascades per root weapon shot (worst case)

One shot of the listed weapon, following warheads -> OCL -> spawned objects -> their weapons. Worst case assumes every spawned helper finds a target for every shot during its lifetime. TW logic runs at 15 Hz (engine project); 5 and 30 Hz columns bound the sensitivity. **Objects** = helpers + projectiles (a laser activation creates no object: the firing helper draws the beam with its own LaserDraw). **Beams** = laser activations, all / drawn; **beam helpers** = helpers that draw a beam (each holds at most one live beam, so this bounds the beams on screen).

## Addon (candidate branch `perf/refraction-beams-054`)

| Root weapon | native id? | depth | objects 5/15/30 | shots 5/15/30 | beams @15 all / drawn | beam helpers @15 | area queries @15 |
|---|---|---:|---|---|---|---:|---:|
| FSC_NODCrawlerBLaser | no | 3 | 26 / 222 / 314 | 40 / 1111 / 1885 | 1111 / 11 | 1 | 2220 |
| FSC_NODCrawlerBLaser_MillenniumLasers | no | 3 | 26 / 222 / 314 | 40 / 1111 / 1885 | 1111 / 11 | 1 | 2220 |
| FSC_NODObeliskOfRevalationLaser | no | 3 | 26 / 222 / 314 | 40 / 1111 / 1885 | 1111 / 11 | 1 | 2221 |
| FSC_NODObeliskOfRevalationLaser_MillenniumLasers | no | 3 | 26 / 222 / 314 | 40 / 1111 / 1885 | 1111 / 11 | 1 | 2221 |
| FSC_NODCrawlerB_MillenniumLasersRefractionWarheadOne | no | 3 | 25 / 221 / 313 | 40 / 1111 / 1885 | 1110 / 10 | 1 | 2220 |
| FSC_NODCrawlerB_RefractionWarheadOne | no | 3 | 25 / 221 / 313 | 40 / 1111 / 1885 | 1110 / 10 | 1 | 2220 |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWarheadOne | no | 3 | 25 / 221 / 313 | 40 / 1111 / 1885 | 1110 / 10 | 1 | 2220 |
| FSC_NODObeliskOfRevelation_RefractionWarheadOne | no | 3 | 25 / 221 / 313 | 40 / 1111 / 1885 | 1110 / 10 | 1 | 2220 |
| FSC_NODCrawlerALaser_01 | no | 3 | 14 / 86 / 114 | 15 / 259 / 400 | 259 / 7 | 1 | 518 |
| FSC_NODCrawlerALaser_02 | no | 3 | 14 / 86 / 114 | 15 / 259 / 400 | 259 / 7 | 1 | 518 |
| FSC_NODCrawlerALaser_MillenniumLasers_01 | no | 3 | 14 / 86 / 114 | 15 / 259 / 400 | 259 / 7 | 1 | 518 |
| FSC_NODCrawlerALaser_MillenniumLasers_02 | no | 3 | 14 / 86 / 114 | 15 / 259 / 400 | 259 / 7 | 1 | 518 |
| FSC_NODCrawlerA_MillenniumLasersRefractionWarheadOne | no | 3 | 13 / 85 / 113 | 15 / 259 / 400 | 258 / 6 | 1 | 516 |
| FSC_NODCrawlerA_RefractionWarheadOne | no | 3 | 13 / 85 / 113 | 15 / 259 / 400 | 258 / 6 | 1 | 516 |
| FSC_GDIPaladinLaserEmitter | no | 3 | 26 / 62 / 62 | 40 / 156 / 156 | 156 / 6 | 1 | 312 |
| FSC_GDIPaladinRefractionWarheadOne | no | 3 | 25 / 61 / 61 | 40 / 156 / 156 | 155 / 5 | 1 | 310 |
| FSC_GDIJuggernaught_EP1StickyBombLauncher | no | 1 | 24 / 24 / 24 | 1 / 1 / 1 | 0 / 0 | 0 | 0 |
| FSC_NODCrawlerB_LaserRefractionWeaponOne | no | 2 | 8 / 22 / 26 | 13 / 111 / 157 | 111 / 1 | 0 | 222 |
| FSC_NODCrawlerB_MillenniumLasersRefractionWeaponOne | no | 2 | 8 / 22 / 26 | 13 / 111 / 157 | 111 / 1 | 0 | 222 |
| FSC_NODObeliskOfRevelation_LaserRefractionWeaponOne | no | 2 | 8 / 22 / 26 | 13 / 111 / 157 | 111 / 1 | 0 | 222 |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponOne | no | 2 | 8 / 22 / 26 | 13 / 111 / 157 | 111 / 1 | 0 | 222 |
| FSC_NODCrawlerB_MillenniumLasersRefractionWarheadTwo | no | 2 | 7 / 21 / 25 | 13 / 111 / 157 | 110 / 0 | 0 | 220 |
| FSC_NODCrawlerB_RefractionWarheadTwo | no | 2 | 7 / 21 / 25 | 13 / 111 / 157 | 110 / 0 | 0 | 220 |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWarheadTwo | no | 2 | 7 / 21 / 25 | 13 / 111 / 157 | 110 / 0 | 0 | 220 |
| FSC_NODObeliskOfRevelation_RefractionWarheadTwo | no | 2 | 7 / 21 / 25 | 13 / 111 / 157 | 110 / 0 | 0 | 220 |
| FSC_NODCrawlerA_LaserRefractionWeaponOne | no | 2 | 6 / 14 / 16 | 7 / 43 / 57 | 43 / 1 | 0 | 86 |
| FSC_NODCrawlerA_MillenniumLasersRefractionWeaponOne | no | 2 | 6 / 14 / 16 | 7 / 43 / 57 | 43 / 1 | 0 | 86 |
| FSC_NODCrawlerA_MillenniumLasersRefractionWarheadTwo | no | 2 | 5 / 13 / 15 | 7 / 43 / 57 | 42 / 0 | 0 | 84 |
| FSC_NODCrawlerA_RefractionWarheadTwo | no | 2 | 5 / 13 / 15 | 7 / 43 / 57 | 42 / 0 | 0 | 84 |
| FSC_GDIPaladinLaserRefractionWeaponOne | no | 2 | 8 / 12 / 12 | 13 / 31 / 31 | 31 / 1 | 0 | 62 |
| FSC_GDIPaladinRefractionWarheadTwo | no | 2 | 7 / 11 / 11 | 13 / 31 / 31 | 30 / 0 | 0 | 60 |
| FSC_NODCrawlerBFlameWeapon_FirestormIgnition | no | 1 | 3 / 3 / 3 | 12 / 22 / 22 | 0 / 0 | 0 | 1 |
| FSC_NODFlameColumnLauncher_FirestormIgnition | no | 1 | 3 / 3 / 3 | 12 / 22 / 22 | 0 / 0 | 0 | 3 |
| FSC_NODIndraElectricalLassoCannon_FirestormIgnition | no | 1 | 3 / 3 / 3 | 12 / 22 / 22 | 0 / 0 | 0 | 2 |
| FSC_GDIPaladinLaserRefractionWeaponTwo | no | 1 | 2 / 2 / 2 | 4 / 6 / 6 | 6 / 1 | 0 | 12 |
| FSC_NODCrawlerA_LaserRefractionWeaponTwo | no | 1 | 2 / 2 / 2 | 3 / 7 / 8 | 7 / 1 | 0 | 14 |
| FSC_NODCrawlerA_MillenniumLasersRefractionWeaponTwo | no | 1 | 2 / 2 / 2 | 3 / 7 / 8 | 7 / 1 | 0 | 14 |
| FSC_NODCrawlerB_LaserRefractionWeaponTwo | no | 1 | 2 / 2 / 2 | 4 / 11 / 13 | 11 / 1 | 0 | 22 |
| FSC_NODCrawlerB_MillenniumLasersRefractionWeaponTwo | no | 1 | 2 / 2 / 2 | 4 / 11 / 13 | 11 / 1 | 0 | 22 |
| FSC_NODMontaukDrillerPodSummonWeapon_NODDevilsTongue | no | 1 | 2 / 2 / 2 | 1 / 1 / 1 | 0 / 0 | 0 | 0 |

## Refraction roots: addon `main` (deployed 053) vs `perf/refraction-beams-054` (054)

Gameplay columns (objects, shots, beam activations, area queries) must be identical; only drawn beams may change.

| Root weapon | objects @15 main / now | shots @15 main / now | area @15 main / now | drawn beams @15 main / now | beam helpers @15 main / now |
|---|---|---|---|---|---|
| FSC_NODCrawlerBLaser | 222 / 222 | 1111 / 1111 | 2220 / 2220 | 1111 / 11 | 111 / 1 |
| FSC_NODCrawlerBLaser_MillenniumLasers | 222 / 222 | 1111 / 1111 | 2220 / 2220 | 1111 / 11 | 111 / 1 |
| FSC_NODObeliskOfRevalationLaser | 222 / 222 | 1111 / 1111 | 2221 / 2221 | 1111 / 11 | 111 / 1 |
| FSC_NODObeliskOfRevalationLaser_MillenniumLasers | 222 / 222 | 1111 / 1111 | 2221 / 2221 | 1111 / 11 | 111 / 1 |
| FSC_NODCrawlerALaser_01 | 86 / 86 | 259 / 259 | 518 / 518 | 259 / 7 | 43 / 1 |
| FSC_NODCrawlerALaser_MillenniumLasers_01 | 86 / 86 | 259 / 259 | 518 / 518 | 259 / 7 | 43 / 1 |
| FSC_GDIPaladinLaserEmitter | 62 / 62 | 156 / 156 | 312 / 312 | 156 / 6 | 31 / 1 |

Weapons whose gameplay columns differ between `main` and the candidate: **0** []

## Native Firestorm 1.12 (baseline)

| Root weapon | depth | objects 5/15/30 | shots 5/15/30 | beams @15 all / drawn | beam helpers @15 | area @15 |
|---|---:|---|---|---|---:|---:|
| NODSpiderDronePrismLaser | 3 | 26 / 26 / 26 | 40 / 40 / 40 | 40 / 40 | 13 | 40 |
| NODSpiderDronePrismLaserHeroic | 3 | 26 / 26 / 26 | 40 / 40 / 40 | 40 / 40 | 13 | 40 |
| NODSpiderDronePurifyingPrismLaser | 3 | 26 / 26 / 26 | 40 / 40 / 40 | 40 / 40 | 13 | 40 |
| NODSpiderDronePurifyingPrismLaserHeroic | 3 | 26 / 26 / 26 | 40 / 40 / 40 | 40 / 40 | 13 | 40 |
| NODSpiderDroneLaserPrismReflectorOneWarhead | 3 | 25 / 25 / 25 | 40 / 40 / 40 | 39 / 39 | 13 | 39 |
| NODSpiderDroneLaserPrismReflectorOneWarheadHeroic | 3 | 25 / 25 / 25 | 40 / 40 / 40 | 39 / 39 | 13 | 39 |
| OverlordsWrathWeaponTrigger | 2 | 20 / 20 / 20 | 20 / 20 / 20 | 0 / 0 | 0 | 0 |
| NODSpiderDroneLaserPrismReflectorWeaponOne | 2 | 8 / 8 / 8 | 13 / 13 / 13 | 13 / 13 | 4 | 13 |
| NODSpiderDroneLaserPrismReflectorWeaponOneHeroic | 2 | 8 / 8 / 8 | 13 / 13 / 13 | 13 / 13 | 4 | 13 |
| NODSpiderDronePurifyingLaserPrismReflectorWeaponOne | 2 | 8 / 8 / 8 | 13 / 13 / 13 | 13 / 13 | 4 | 13 |
| NODSpiderDronePurifyingLaserPrismReflectorWeaponOneHeroic | 2 | 8 / 8 / 8 | 13 / 13 / 13 | 13 / 13 | 4 | 13 |
| NODSpiderDroneLaserPrismReflectorTwoWarhead | 2 | 7 / 7 / 7 | 13 / 13 / 13 | 12 / 12 | 4 | 12 |
| NODSpiderDroneLaserPrismReflectorTwoWarheadHeroic | 2 | 7 / 7 / 7 | 13 / 13 / 13 | 12 / 12 | 4 | 12 |
| EMPControlCenterWeapon | 1 | 4 / 4 / 4 | 4 / 4 / 4 | 0 / 0 | 0 | 7 |
| IonCannonFinalWeapon | 1 | 4 / 4 / 4 | 4 / 4 / 4 | 0 / 0 | 0 | 10 |
