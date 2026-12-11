# Static particle budget (addon vs native Firestorm FX)

Static estimates in authored particle frames; not measured. Native baseline is Firestorm 1.11.12 BaseGameplay.

Native systems: {'n': 1513, 'peak_median': 20.0, 'peak_p95': 200.0, 'fill_p95': 360000.0, 'cpu_share': 0.35, 'persistent': 350}
Added systems: {'n': 415, 'peak_median': 12.0, 'peak_p95': 240.0, 'fill_p95': 144000.0, 'cpu_share': 0.4, 'persistent': 49}
Addon systems overriding a native id: 0

## Added particle systems by peak live particles

| System | type | persistent | rate/frame | life | peak | fill | attached |
|---|---|---|---:|---:|---:|---:|---|
| FSC_GDIArcusNukeBaseDustSuck | GPU_PARTICLE | False | 40.0 | 175 | 1640.0 | 1732250 |  |
| FSC_GDIArcusNukeBaseDustExp | GPU_PARTICLE | False | 40.0 | 125 | 840.0 | 887250 |  |
| FSC_NODBlueTibCoreMissileProjectileTrailSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODBlueTibcoreTeraMissileSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODGreenTibcoreTeraMissileSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODMissileTrailSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODMissileTrailSmokeHeroic | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODRedTibCoreMissileProjectileTrailSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODRedTibcoreTeraMissileSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_NODTibCoreMissileProjectileTrailSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 6188 |  |
| FSC_OrcaHEATFSMissileTrailSmoke | GPU_PARTICLE | False | 12.5 | 55 | 687.5 | 17188 |  |
| FSC_GDIArcusNukeTopDust | GPU_PARTICLE | False | 300.0 | 200 | 600.0 | 633750 |  |
| FSC_NODBlast_MedHit_Trail | PARTICLE | False | 5.5 | 20 | 506.0 | 4466 | FSC_NODBlast_MedHit_Source |
| FSC_GDIArcusNukeBaseFire | GPU_PARTICLE | False | 22.5 | 20 | 450.0 | 281250 |  |
| FSC_GDIArcusNukeColumnFire | GPU_PARTICLE | False | 22.5 | 20 | 450.0 | 137812 |  |
| FSC_NODMissileTrailSmokeDistortion | GPU_PARTICLE | False | 7.0 | 54 | 381.5 | 2384 |  |
| FSC_GDIArcus_Damaged | GPU_PARTICLE | True | 10.0 | 36 | 365.0 | 82125 |  |
| FSC_GDICrawlerA_BurrowDustB | GPU_PARTICLE | False | 30.0 | 25 | 330.0 | 249562 |  |
| FSC_Smokestack_NOD_Crawler | GPU_PARTICLE | True | 3.0 | 105 | 315.0 | 3859 |  |
| FSC_Smokestack_NOD_Crawler_C | GPU_PARTICLE | True | 3.0 | 105 | 315.0 | 1969 |  |
| FSC_GDIArbiterRadial | TRAIL | False | 100.0 | 2 | 250.0 | 250 |  |
| FSC_GDIArbiterEngulfDistort | GPU_PARTICLE | False | 30.0 | 8 | 240.0 | 0 |  |
| FSC_TeraGlowRingA_LgHeroic_HR | TRAIL | False | 20.0 | 12 | 240.0 | 2160 |  |
| FSC_TeraGlowRingA_Lg_HR | TRAIL | False | 20.0 | 12 | 240.0 | 2160 |  |
| FSC_GravityLaser_HitSparks | GPU_PARTICLE | False | 97.5 | 62 | 195.0 | 780 |  |
| FSC_TeraGlowRadial2EchoHeroic_HR | TRAIL | False | 35.0 | 6 | 192.5 | 192 |  |
| FSC_TeraGlowRadial2Echo_LgHeroic_HR | TRAIL | False | 35.0 | 6 | 192.5 | 192 |  |
| FSC_TeraGlowRadial2Echo_Lg_HR | TRAIL | False | 35.0 | 6 | 192.5 | 192 |  |
| FSC_Generic_AircraftFlamesTrail | GPU_PARTICLE | True | 14.0 | 13 | 182.0 | 14742 |  |
| FSC_GDIArbiterEngulf | STREAK | False | 20.0 | 8 | 160.0 | 16000 |  |
| FSC_GDIArbiterRadialSpark | GPU_PARTICLE | False | 62.5 | 2 | 156.2 | 4727 |  |
| FSC_GDIArcusNukeColumnDust | GPU_PARTICLE | False | 75.0 | 250 | 150.0 | 158438 |  |
| FSC_GDIMastodonSonicCannonProjRings | PARTICLE | True | 5.0 | 30 | 150.0 | 600 |  |
| FSC_GDIMastodonSonicCannonProjRings_HR | PARTICLE | True | 5.0 | 30 | 150.0 | 600 |  |
| FSC_GDIMastodonSonicCannonProjRings_Heroic | PARTICLE | True | 5.0 | 30 | 150.0 | 600 |  |
| FSC_GDIMastodonSonicCannonProjRings_Heroic_HR | PARTICLE | True | 5.0 | 30 | 150.0 | 600 |  |
| FSC_GDICrawlerC_PreDeployDebris | GPU_PARTICLE | False | 5.0 | 25 | 125.0 | 781 |  |
| FSC_NODVehicle_DamageFire | GPU_PARTICLE | True | 4.0 | 30 | 122.0 | 4392 |  |
| FSC_GDICrawlerA_BurrowDustA | GPU_PARTICLE | False | 20.0 | 50 | 120.0 | 126750 |  |
| FSC_TeraGlowRingAHeroic_HR | TRAIL | False | 20.0 | 6 | 120.0 | 1080 |  |

## Addon FX lists by particles emitted per play

| FXList | emitted | peak | CPU peak | persistent |
|---|---:|---:|---:|---|
| FSC_FX_GDIArcus_LoneHarbinger_Nuke | 9356.0 | 4556.0 | 151.0 | False |
| FSC_FX_GDIArbiter_EMPResonatorBurst | 4875.0 | 915.3 | 417.5 | False |
| FSC_FX_GDJuggernaut_EP1_HeroicProjectile_SVFX_HarmonicResonators | 2556.0 | 890.5 | 866.5 | False |
| FSC_FX_TeraSweepExp_MLHeroic | 2556.0 | 890.5 | 866.5 | False |
| FSC_FX_TeraSweepExp_MLHeroic_HR | 2556.0 | 890.5 | 866.5 | False |
| FSC_FX_TeraSweepExp_LgHeroic_HR | 2556.0 | 890.5 | 866.5 | False |
| FSC_FX_GDI_CrawlerA_Artillery_ProjectileSoundOverride_SVFX | 1324.0 | 516.0 | 500.0 | False |
| FSC_FX_TeraSweepExp_ML | 1324.0 | 516.0 | 500.0 | False |
| FSC_FX_TeraSweepExp_ML_HR | 1324.0 | 516.0 | 500.0 | False |
| FSC_FX_GDJuggernaut_EP1_Projectile_SVFX_HarmonicResonators | 1324.0 | 516.0 | 500.0 | False |
| FSC_FX_TeraSweepExp_Lg_HR | 1324.0 | 516.0 | 500.0 | False |
| FSC_FX_GDI_Marv_CannonProjectileGrountHit_Heroic | 1232.0 | 374.5 | 366.5 | False |
| FSC_FX_GDI_Marv_CannonProjectileGrountHit | 1222.0 | 368.0 | 360.0 | False |
| FSC_FX_GDI_Arbalest_Laser_GravityLaserImpact | 661.0 | 365.7 | 8.0 | False |
| FSC_FX_GDI_Thunderhead_LaserSonata_GravityLaserHit | 661.0 | 365.7 | 8.0 | False |
| FSC_FX_GDICrawlerA_Burrow | 540.0 | 540.0 | 0.0 | False |
| FSC_FX_GDILaser_Medium_Fire_TitanEP1 | 403.0 | 387.0 | 330.0 | False |
| FSC_FX_GDILaser_Medium_Fire_Veteran_TitanEP1 | 403.0 | 387.0 | 330.0 | False |
| FX_SteelShattererOverload | 318.5 | 39.6 | 29.0 | False |
| FSC_FX_GDIShockwaveSonicFire | 269.5 | 149.5 | 63.0 | False |
| FSC_FX_GDIShockwaveSonicFireHeroic | 269.5 | 149.5 | 63.0 | False |
| FSC_FX_GDILaser_Medium_Fire_Veteran | 266.5 | 242.3 | 186.0 | False |
| FSC_FX_GDICrawlerC_PreDeploy | 265.0 | 185.0 | 0.0 | False |
| FSC_FX_GDILaser_Medium_Fire | 259.0 | 243.0 | 186.0 | False |
| FSC_FX_NODLaserLong_PreFire | 247.0 | 63.0 | 19.0 | False |
| FSC_FX_GDI_Thunderhead_LaserSonata_GravityLaserFire | 242.0 | 226.8 | 184.0 | False |
| FSC_FX_NODLaserMedium_Fire | 240.0 | 224.8 | 182.0 | False |
| FSC_FX_NODLaserMedium_Fire_Veteran | 240.0 | 224.8 | 182.0 | False |
| FX_MidAirFlakExplosion | 236.0 | 236.0 | 85.0 | False |
| FSC_FX_GDIArbiter_ArtilleryCannonHit | 208.0 | 208.0 | 18.0 | False |
| FSC_FX_GDIKodiak_ArtilleryCannonHit_Veteran | 208.0 | 208.0 | 18.0 | False |
| FSC_FX_GDIWolf_CannonHit_Veteran | 208.0 | 208.0 | 18.0 | False |
| FSC_FX_GDIKodiak_ArtilleryCannonHit | 198.0 | 198.0 | 18.0 | False |
| FSC_FX_GDIWolf_CannonHit | 198.0 | 198.0 | 18.0 | False |
| FSC_FX_NOD_Burrow_Large | 187.5 | 187.5 | 0.0 | False |
| FSC_FX_NOD_Burrow_Large_NoAudio | 187.5 | 187.5 | 0.0 | False |
| FSC_FX_GDITankHitVehicle | 162.0 | 162.0 | 2.0 | False |
| FSC_FX_GDITankHitVehicle_Vet | 162.0 | 162.0 | 2.0 | False |
| FSC_FX_NODCannon_Medium_Hit | 162.0 | 162.0 | 2.0 | False |
| FSC_FX_NODCannon_Medium_Hit_Vet | 162.0 | 162.0 | 2.0 | False |

## Objects by weapon fire-FX particles per second (sustained fire)

| Object | fire FX particles/s | always-on peak | always-on CPU |
|---|---:|---:|---:|
| FSC_GDIArcus | 1088.0 | 463.2 | 0 |
| FSC_GDIMastodon | 391.9 | 0 | 0 |
| FSC_GDIColossus | 371.6 | 0 | 0 |
| FSC_GDIZoneEnforcer | 366.7 | 0 | 0 |
| FSC_GDIAAScout | 360.0 | 57.0 | 0 |
| FSC_GDIPaladinTank | 340.3 | 0 | 0 |
| FSC_GDIArbalest | 330.0 | 0 | 0 |
| FSC_GDIHurricane | 120.0 | 74.0 | 2.0 |
| FSC_NODDefensiveCrawler_Deployed | 120.0 | 0 | 0 |
| FSC_NODOffensiveCrawler | 120.0 | 0 | 0 |
| FSC_NODOffensiveCrawler_Deployed | 120.0 | 0 | 0 |
| FR_AI_FSC_NODOffensiveCrawler_Deployed | 120.0 | 0 | 0 |
| FR_AI_FSC_NODDefensiveCrawler_Deployed | 120.0 | 0 | 0 |
| FSC_GDIWolf | 110.0 | 0 | 0 |
| FSC_GDIOffensiveCrawler | 86.7 | 0 | 0 |
| FSC_GDIOffensiveCrawler_Deployed | 86.7 | 0 | 0 |
| FR_AI_FSC_GDIOffensiveCrawler_Deployed | 86.7 | 0 | 0 |
| FSC_GDIJuggernaught_EP1 | 82.6 | 0 | 0 |
| FSC_NODScorpionTank_EP1 | 73.9 | 0 | 0 |
| FSC_GDIArbiter | 72.0 | 0 | 0 |
| FSC_GDITitan_EP1 | 66.3 | 0 | 0 |
| FSC_GDIZoneLancer | 64.8 | 0 | 0 |
| FSC_GDIPaladin | 60.9 | 124.0 | 2.0 |
| FSC_GDIHammerhead_EP1 | 60.0 | 194.0 | 2.0 |
| FSC_GDIAvalanche | 45.0 | 0 | 0 |
| FSC_NODMontauk | 40.5 | 0 | 0 |
| FSC_GDIThunderhead_Deployed_Elite | 40.4 | 0 | 0 |
| FSC_GDIThunderhead_Deployed | 40.4 | 0 | 0 |
| FSC_GDIThunderhead_Deployed_Heroic | 40.4 | 0 | 0 |
| FSC_GDIThunderhead_Deployed_Veteran | 40.4 | 0 | 0 |

## Objects by always-on emitters

| Object | always-on peak | CPU | systems |
|---|---:|---:|---|
| FSC_GDIArcus_Col | 3525.0 | 0 | GDIVehicle_DamageFire, GDIVehicle_DamageSmoke, GDIVehicle_DamageFire, GDIVehicle_DamageSmoke, GDIVehicle_DamageFire, GDIVehicle_DamageSmoke |
| FSC_GDIDropPodBase_GDIMammothTank_EP1 | 1292.2 | 7.2 | GDIDropPodDust, GDIDropPodDust02, FSC_GDIDropPodFire, FSC_GDIDropPodEmbers, GDIDropPodExhaustFire, GDIDropPodExhaustFire |
| FSC_GDIDropPodBase_GDIColossus | 1292.2 | 7.2 | GDIDropPodDust, GDIDropPodDust02, FSC_GDIDropPodFire, FSC_GDIDropPodEmbers, GDIDropPodExhaustFire, GDIDropPodExhaustFire |
| FSC_GDIDropPodBase_GDIJuggernaught_EP1 | 1292.2 | 7.2 | GDIDropPodDust, GDIDropPodDust02, FSC_GDIDropPodFire, FSC_GDIDropPodEmbers, GDIDropPodExhaustFire, GDIDropPodExhaustFire |
| FSC_GDIDropPodBase_GDIPaladinTank | 1292.2 | 7.2 | GDIDropPodDust, GDIDropPodDust02, FSC_GDIDropPodFire, FSC_GDIDropPodEmbers, GDIDropPodExhaustFire, GDIDropPodExhaustFire |
| FSC_GDIDropPodBaseSML_SummonGDIZoneShatterer | 1292.2 | 7.2 | GDIDropPodDust, GDIDropPodDust02, FSC_GDIDropPodFire, FSC_GDIDropPodEmbers, GDIDropPodExhaustFire, GDIDropPodExhaustFire |
| FSC_NODGenericRocketProjectile_BlueTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailBlue, FSC_NODBlueTibCoreMissileTrailFire, FSC_NODMissileStreak, FSC_NODBlueTibCoreMissileProjectileTrailSmoke, FSC_NODMissileTrailSmokeDistortion |
| FSC_NODGenericRocketProjectile_RedTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailRed, FSC_NODRedTibCoreMissileTrailFire, FSC_NODMissileStreak, FSC_NODRedTibCoreMissileProjectileTrailSmoke, FSC_NODMissileTrailSmokeDistortion |
| FSC_NODGenericRocketProjectile_Tibcore | 1142.5 | 11.0 | TibCoreMissileProjectileTrail, FSC_NODTibCoreMissileTrailFire, FSC_NODMissileStreak, FSC_NODTibCoreMissileProjectileTrailSmoke, FSC_NODMissileTrailSmokeDistortion |
| FSC_NODGenericRocketProjectile_Veteran_BlueTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailBlue, OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_NODBlueTibcoreTeraMissileSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_NODGenericRocketProjectile_Veteran_RedTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailRed, OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_NODRedTibcoreTeraMissileSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_NODGenericRocketProjectile_Veteran_Tibcore | 1142.5 | 11.0 | TibCoreMissileProjectileTrail, OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_NODGreenTibcoreTeraMissileSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_NODStealthTank_VehE_RocketProjectile_BlueTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailBlue, FSC_NODBlueTibCoreMissileTrailFire, FSC_NODMissileStreak, FSC_NODBlueTibCoreMissileProjectileTrailSmoke, FSC_NODMissileTrailSmokeDistortion |
| FSC_NODStealthTank_VehE_RocketProjectile_RedTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailRed, FSC_NODRedTibCoreMissileTrailFire, FSC_NODMissileStreak, FSC_NODRedTibCoreMissileProjectileTrailSmoke, FSC_NODMissileTrailSmokeDistortion |
| FSC_NODStealthTank_VehE_RocketProjectile_Tibcore | 1142.5 | 11.0 | TibCoreMissileProjectileTrail, FSC_NODTibCoreMissileTrailFire, FSC_NODMissileStreak, FSC_NODTibCoreMissileProjectileTrailSmoke, FSC_NODMissileTrailSmokeDistortion |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran_BlueTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailBlue, OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_NODBlueTibcoreTeraMissileSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran_RedTibcore | 1142.5 | 11.0 | FSC_NODTibCoreMissileProjectileTrailRed, OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_NODRedTibcoreTeraMissileSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran_Tibcore | 1142.5 | 11.0 | TibCoreMissileProjectileTrail, OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_NODGreenTibcoreTeraMissileSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIArcusMissileProjectile | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreak, OrcaMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIArcusMissileProjectile_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreak, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIArcusMissileProjectile_Veteran | 1132.5 | 1.0 | OrcaMissileTrailFireHeroic, OrcaMissileStreak, OrcaMissileTrailSmokeHeroic, OrcaMissileTrailSmokeDistortion |
| FSC_GDIArcusMissileProjectile_Veteran_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIHammerhead_EP1_RocketProjectile | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreak, OrcaMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIHammerhead_EP1_RocketProjectile_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreak, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIHammerhead_EP1_RocketProjectile_Veteran | 1132.5 | 1.0 | OrcaMissileTrailFireHeroic, OrcaMissileStreak, OrcaMissileTrailSmokeHeroic, OrcaMissileTrailSmokeDistortion |
| FSC_GDIHammerhead_EP1_RocketProjectile_Veteran_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIHunterTankPenetratorCannonProjectile_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreak, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIHunterTankPenetratorCannonProjectile_HEATFS_Veteran | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIMammothRocketPodMissileProjectile_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreak, OrcaMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
| FSC_GDIMammothRocketPodMissileProjectile_Veteran_HEATFS | 1132.5 | 1.0 | OrcaMissileTrailFire, OrcaMissileStreakHeroic, FSC_OrcaHEATFSMissileTrailSmoke, OrcaMissileTrailSmokeDistortion |
