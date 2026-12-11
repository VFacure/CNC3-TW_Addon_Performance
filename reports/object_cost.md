# Static per-object logic cost (addon vs native Firestorm 1.12)

Scores are relative static proxies (see tools/object_cost.py), not measured time. Frame-count fields assume 15 logic frames/s (unverified).

Native unit distribution: scan median 8.31, p95 43.0, max 160.0; weapon events/s median 0, p95 24.63, max 601.0.

## Top addon objects by periodic-scan score

| Object | origin | scan | native scan | modules |
|---|---|---:|---:|---|
| FSC_GDIArbalest | addon-new | 126.39 | None | StealthDetectorUpdate 0.4s r400; AttributeModifierAuraUpdate 0.3s r250; AISpecialPowerUpdate 1.0s r350; AISpecialPowerUpdate 1.0s r250 |
| FSC_GDIArbiter | addon-new | 70.25 | None | StealthDetectorUpdate 0.4s r400; AISpecialPowerUpdate 1.0s r550 |
| NODObliterator | native-override | 50.5 | 50.5 | EmotionTrackerUpdate 2.0s r0; StealthDetectorUpdate 0.4s r400; InvisibilityUpdate 0.1s r0 |
| NODMantis | native-override | 50.0 | 50.0 | InvisibilityUpdate 0.1s r0; StealthDetectorUpdate 0.4s r400 |
| GDIJetpackTrooper | native-override | 45.62 | 45.62 | StealthDetectorUpdate 0.4s r150; StealthDetectorUpdate 0.4s r400 |
| GDICommando_EA | native-override | 43.0 | 43.0 | StealthDetectorUpdate 0.4s r100; EmotionTrackerUpdate 2.0s r0; StealthDetectorUpdate 0.4s r400 |
| GDIZoneDefenderSquad | native-override | 43.0 | 43.0 | EmotionTrackerUpdate 2.0s r0; StealthDetectorUpdate 0.4s r100; StealthDetectorUpdate 0.4s r400 |
| FSC_GDIJuggernaught_EP1 | addon-new | 42.96 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r640 |
| FSC_AlienPhantasm | addon-new | 42.0 | None | InvisibilityUpdate 0.5s r0; StealthDetectorUpdate 0.4s r400 |
| FSC_GDIArcus | addon-new | 41.31 | None | InvisibilityUpdate 0.5s r0; StealthDetectorUpdate 0.4s r300; AISpecialPowerUpdate 1.0s r410 |
| FSC_NODEiffel | addon-new | 40.31 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r425; AISpecialPowerUpdate 1.0s r450 |
| FSC_NODCyborgCommando_EP1 | addon-new | 40.0 | None | StealthDetectorUpdate 0.4s r400 |
| FSC_NODGenericProjectileFirestormEffect_Artillery | addon-new | 40.0 | None | FireWeaponUpdate 0.1s r0 |
| FSC_NODIgnitor | addon-new | 40.0 | None | StealthDetectorUpdate 0.4s r400 |
| FSC_GDIRhino | addon-new | 38.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r600 |
| FSC_GDIRhino_Veteran | addon-new | 38.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r600 |
| FSC_GDIRhino_Heroic | addon-new | 38.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r600 |
| FSC_GDIRhino_Elite | addon-new | 38.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r600 |
| FSC_GDIRhino_Deployed_Elite | addon-new | 31.86 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r350; AISpecialPowerUpdate 1.0s r400; FireWeaponUpdate 1.866s r0 |
| FSC_GDIRhino_Deployed_Veteran | addon-new | 31.86 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r350; AISpecialPowerUpdate 1.0s r400; FireWeaponUpdate 1.866s r0 |
| FSC_GDIRhino_Deployed_Heroic | addon-new | 31.86 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r350; AISpecialPowerUpdate 1.0s r400; FireWeaponUpdate 1.866s r0 |
| FSC_GDIRhino_Deployed | addon-new | 31.86 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r350; AISpecialPowerUpdate 1.0s r400; FireWeaponUpdate 1.866s r0 |
| FSC_GDIThunderhead_Deployed_Elite | addon-new | 31.25 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r300; AISpecialPowerUpdate 1.0s r450 |
| FSC_GDIThunderhead_Deployed | addon-new | 31.25 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r300; AISpecialPowerUpdate 1.0s r450 |
| FSC_GDIThunderhead_Deployed_Heroic | addon-new | 31.25 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r300; AISpecialPowerUpdate 1.0s r450 |
| FSC_GDIThunderhead_Deployed_Veteran | addon-new | 31.25 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r300; AISpecialPowerUpdate 1.0s r450 |
| FSC_GDIThunderhead_Heroic | addon-new | 27.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r500 |
| FSC_GDIThunderhead_Veteran | addon-new | 27.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r500 |
| FSC_GDIThunderhead_Elite | addon-new | 27.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r500 |
| FSC_GDIThunderhead | addon-new | 27.0 | None | InvisibilityUpdate 0.5s r0; AISpecialPowerUpdate 1.0s r500 |
| NODTerrorDrone | native-override | 25.62 | 25.62 | InvisibilityUpdate 0.1s r0; StealthDetectorUpdate 0.4s r150; InvisibilityUpdate 0.1s r0 |
| FSC_GDIBulldog | addon-new | 25.5 | None | InvisibilityUpdate 0.5s r0; StealthDetectorUpdate 0.4s r300; AttributeModifierAuraUpdate 1.0s r0 |
| FSC_GDISheppardTank | addon-new | 24.5 | None | InvisibilityUpdate 0.5s r0; StealthDetectorUpdate 0.4s r300 |
| FSC_NODDefensiveCrawler_Deployed | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |
| FSC_NODOffensiveCrawler_Deployed | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |
| FSC_NODSupportCrawler_StructureAircraft | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |
| FSC_NODSupportCrawler_StructureVehicle | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |
| FR_AI_FSC_NODOffensiveCrawler_Deployed | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |
| FR_AI_FSC_NODDefensiveCrawler_Deployed | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |
| FR_AI_FSC_NODSupportCrawler_StructureAircraft | addon-new | 22.0 | None | PassiveAreaEffectBehavior 1.3333333333333333s r400; InvisibilityUpdate 0.1s r0 |

## Top addon objects by weapon event rate

| Object | origin | events/s | native | busiest weapons |
|---|---|---:|---:|---|
| FSC_GDIArcus | addon-new | 815.29 | None | FSC_GDIArcusLaserA (0.5), FSC_GDIArcusLaserB (0.5), FSC_GDIArcusAntiAirMachineGun (270.0), FSC_GDIArcusAntiAirMachineGun (270.0), FSC_GDIArcusAntiAirMachineGun (270.0), FSC_GDIArcusMissileLauncherA (2.143), FSC_GDIArcusMissileLauncherB (2.143) |
| FSC_GDIAAScout | addon-new | 270.0 | None | FSC_GDIAAScoutGun (270.0) |
| FSC_GDIZoneEnforcer | addon-new | 200.5 | None | FSC_GDIZoneEnforcerMinigun_APIAmmo (200.0), FSC_GDIZoneEnforcerGrenade (0.5), FSC_GDIZoneEnforcer_DummyTurret (0.0) |
| FSC_GDIColossus | addon-new | 182.22 | None | FSC_GDIColossusRocketPodsWeapon (1.429), FSC_GDIColossusTitanGun_APIAmmo (180.0), FSC_GDIColossusRailGun_InductorAmplifiers (0.789) |
| FSC_GDIPaladinTank | addon-new | 180.86 | None | FSC_GDIPaladinTankRailgun (0.857), FSC_GDIPaladinTankGun_APIAmmo (180.0) |
| FSC_GDIHurricane | addon-new | 90.0 | None | FSC_GDIHurricaneRotaryCannon_APIAmmo (45.0), FSC_GDIHurricaneRotaryCannon_APIAmmo (45.0) |
| FSC_NODPurifier | addon-new | 81.67 | None | FSC_NODAvatarBeamCannonLaser_MilleniumLasers (1.667), NODAvatarFlamer (80.0) |
| FSC_NODCrawlerA_LaserRefractionObjectOne | addon-new | 75.0 | None | FSC_NODCrawlerA_LaserRefractionWeaponOne (75.0) |
| FSC_NODCrawlerA_LaserRefractionObjectTwo | addon-new | 75.0 | None | FSC_NODCrawlerA_LaserRefractionWeaponTwo (75.0) |
| FSC_NODCrawlerA_MillenniumLasersRefractionObjectOne | addon-new | 75.0 | None | FSC_NODCrawlerA_MillenniumLasersRefractionWeaponOne (75.0) |
| FSC_NODCrawlerA_MillenniumLasersRefractionObjectTwo | addon-new | 75.0 | None | FSC_NODCrawlerA_MillenniumLasersRefractionWeaponTwo (75.0) |
| FSC_NODCrawlerB_LaserRefractionObjectOne | addon-new | 75.0 | None | FSC_NODCrawlerB_LaserRefractionWeaponOne (75.0) |
| FSC_NODCrawlerB_LaserRefractionObjectTwo | addon-new | 75.0 | None | FSC_NODCrawlerB_LaserRefractionWeaponTwo (75.0) |
| FSC_NODCrawlerB_MillenniumLasersRefractionObjectOne | addon-new | 75.0 | None | FSC_NODCrawlerB_MillenniumLasersRefractionWeaponOne (75.0) |
| FSC_NODCrawlerB_MillenniumLasersRefractionObjectTwo | addon-new | 75.0 | None | FSC_NODCrawlerB_MillenniumLasersRefractionWeaponTwo (75.0) |
| FSC_NODObeliskOfRevelation_LaserRefractionObjectOne | addon-new | 75.0 | None | FSC_NODObeliskOfRevelation_LaserRefractionWeaponOne (75.0) |
| FSC_NODObeliskOfRevelation_LaserRefractionObjectTwo | addon-new | 75.0 | None | FSC_NODObeliskOfRevelation_LaserRefractionWeaponTwo (75.0) |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionObjectOne | addon-new | 75.0 | None | FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponOne (75.0) |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionObjectTwo | addon-new | 75.0 | None | FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponTwo (75.0) |
| FSC_NODViper | addon-new | 75.0 | None | FSC_NODViperLaserEmitter (45.0), FSC_NODViperThermalProjector (30.0) |
| FSC_GDIWolf | addon-new | 60.0 | None | FSC_GDIWolfMinigun_APIAmmo (30.0), FSC_GDIWolfMinigun_APIAmmo (30.0) |
| FSC_NODCrawlerA_LaserRefractionObjectThird | addon-new | 60.0 | None | FSC_NODCrawlerA_LaserRefractionWeaponThree (60.0) |
| FSC_NODCrawlerA_MillenniumLasersRefractionObjectThird | addon-new | 60.0 | None | FSC_NODCrawlerA_MillenniumLasersRefractionWeaponThree (60.0) |
| FSC_NODCrawlerB_LaserRefractionObjectThird | addon-new | 60.0 | None | FSC_NODCrawlerB_LaserRefractionWeaponThree (60.0) |
| FSC_NODCrawlerB_MillenniumLasersRefractionObjectThird | addon-new | 60.0 | None | FSC_NODCrawlerB_MillenniumLasersRefractionWeaponThree (60.0) |
| FSC_NODObeliskOfRevelation_LaserRefractionObjectThird | addon-new | 60.0 | None | FSC_NODObeliskOfRevelation_LaserRefractionWeaponThree (60.0) |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionObjectThird | addon-new | 60.0 | None | FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponThree (60.0) |
| FSC_GDIHammerhead_EP1 | addon-new | 49.44 | None | FSC_GDIHammerhead_EP1_RocketWeapon (4.444), FSC_GDIHammerhead_EP1_GatlingGun_APIAmmo (45.0) |
| FSC_GDIOffensiveCrawler | addon-new | 48.63 | None | FSC_GDIOffensiveCrawlerCannon (2.0), FSC_GDICrawlerRotaryCannon (45.0), FSC_GDIOffensiveCrawlerRocketPod (1.633) |
| FSC_GDIOffensiveCrawler_Deployed | addon-new | 48.63 | None | FSC_GDIOffensiveCrawlerCannon_Deployed (2.0), FSC_GDICrawlerRotaryCannon (45.0), FSC_GDIOffensiveCrawlerRocketPod (1.633) |
| FR_AI_FSC_GDIOffensiveCrawler_Deployed | addon-new | 48.63 | None | FSC_GDIOffensiveCrawlerCannon_Deployed (2.0), FSC_GDICrawlerRotaryCannon (45.0), FSC_GDIOffensiveCrawlerRocketPod (1.633) |
| FSC_GDIThunderhead_Deployed_Elite | addon-new | 48.33 | None | FSC_GDIThunderhead_LaserResonatorWeapon_Deployed (0.833), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_LaserTargeter_A_Air (20.0), FSC_GDIThunderhead_LaserTargeter_B_Air (20.0) |
| FSC_GDIThunderhead_Deployed | addon-new | 48.33 | None | FSC_GDIThunderhead_LaserResonatorWeapon_Deployed (0.833), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_LaserTargeter_A_Air (20.0), FSC_GDIThunderhead_LaserTargeter_B_Air (20.0) |
| FSC_GDIThunderhead_Deployed_Heroic | addon-new | 48.33 | None | FSC_GDIThunderhead_LaserResonatorWeapon_Deployed (0.833), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_LaserTargeter_A_Air (20.0), FSC_GDIThunderhead_LaserTargeter_B_Air (20.0) |
| FSC_GDIThunderhead_Deployed_Veteran | addon-new | 48.33 | None | FSC_GDIThunderhead_LaserResonatorWeapon_Deployed (0.833), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_RocketWeapon_AA (3.75), FSC_GDIThunderhead_LaserTargeter_A_Air (20.0), FSC_GDIThunderhead_LaserTargeter_B_Air (20.0) |
| FSC_NODFlameTank_EP1 | addon-new | 47.06 | None | FSC_NODFlameTank_EP1Flamer (23.529), FSC_NODFlameTank_EP1Flamer (23.529) |
| FSC_NODDevilsTongue | addon-new | 45.71 | None | FSC_NODDevilsTongueFlameWeapon (22.857), FSC_NODDevilsTongueFlameWeapon (22.857) |
| FSC_GDIMammothTank_EP1 | addon-new | 44.5 | None | FSC_GDIMammothTank_EP1LaserPainter (40.0), FSC_GDIMammothTank_EP1RocketPods (1.0), FSC_GDIMammothTank_EP1RocketPodsB (1.19), FSC_GDIMammothTank_EP1Cannon (2.308) |
| FSC_GDIThunderhead_Heroic | addon-new | 44.4 | None | FSC_GDIThunderhead_LaserResonatorWeapon (0.6), FSC_GDIThunderhead_RocketWeapon_AG (1.899), FSC_GDIThunderhead_RocketWeapon_AG (1.899), FSC_GDIThunderhead_LaserTargeter_A (20.0), FSC_GDIThunderhead_LaserTargeter_B (20.0) |
| FSC_GDIThunderhead_Veteran | addon-new | 44.4 | None | FSC_GDIThunderhead_LaserResonatorWeapon (0.6), FSC_GDIThunderhead_RocketWeapon_AG (1.899), FSC_GDIThunderhead_RocketWeapon_AG (1.899), FSC_GDIThunderhead_LaserTargeter_A (20.0), FSC_GDIThunderhead_LaserTargeter_B (20.0) |

## Top addon weapons by events per second

| Weapon | shots/s | children | area | events/s | native events/s | FireFX |
|---|---:|---:|---:|---:|---:|---|
| FSC_GDIArcusAntiAirMachineGun | 90.0 | 0 | 2 | 270.0 | None | FX_GDIBatteryFire |
| FSC_GDIAAScoutTungstenAAShells | 90.0 | 0 | 2 | 270.0 | None | FX_GDIBatteryFireTungsten |
| FSC_GDIAAScoutGun | 90.0 | 0 | 2 | 270.0 | None | FX_GDIBatteryFire |
| FSC_GDIZoneEnforcerMinigun_APIAmmo | 66.667 | 0 | 2 | 200.0 | None | FX_GDIRifleManFire |
| FSC_GDIPaladinTankGun_APIAmmo | 60.0 | 0 | 2 | 180.0 | None | FX_GDIRifleManFire |
| FSC_GDIColossusTitanGun_APIAmmo | 60.0 | 0 | 2 | 180.0 | None | FX_GDIRifleManFire |
| FSC_NODIgnitorCannonWarhead | 15.0 | 0 | 9 | 150.0 | None |  |
| FSC_GDIZoneEnforcerMinigun | 66.667 | 0 | 1 | 133.333 | None | FX_GDIRifleManFire |
| FSC_GDIColossusTitanGun | 60.0 | 0 | 1 | 120.0 | None | FX_GDIRifleManFire |
| NODIncineratorTowerHeatRayWarhead | 15.0 | 0 | 5 | 90.0 | 90.0 | FX_NODHeatRay_Hit |
| NODMobileFirestormIgnitionArtilleryWarhead | 15.0 | 0 | 5 | 90.0 | 90.0 |  |
| NODFlameTankFlamer | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODFlameTankFlamer2 | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODFlameTankPurifyingFlamer | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODFlameTankPurifyingFlamer2 | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODAvatarFlamer | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODAvatarPurifyingFlamer | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODBlackHandFlamethrower | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODBlackHandPurifyingFlamethrower | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODCyborgCommandoFlamer | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| NODCyborgCommandoPurifyingFlamer | 10.0 | 2 | 5 | 80.0 | 80.0 |  |
| FSC_NODCrawlerA_LaserRefractionWeaponOne | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerA_LaserRefractionWeaponTwo | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerA_MillenniumLasersRefractionWeaponOne | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerA_MillenniumLasersRefractionWeaponTwo | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerB_LaserRefractionWeaponOne | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerB_LaserRefractionWeaponTwo | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerB_MillenniumLasersRefractionWeaponOne | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODCrawlerB_MillenniumLasersRefractionWeaponTwo | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODObeliskOfRevelation_LaserRefractionWeaponOne | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODObeliskOfRevelation_LaserRefractionWeaponTwo | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponOne | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponTwo | 15.0 | 2 | 2 | 75.0 | None |  |
| FSC_GDIArcusLoneHarbingerBombWeaponWarhead | 15.0 | 0 | 3 | 60.0 | None |  |
| FSC_GDIShockwaveSonicCannonSweep | 15.0 | 0 | 3 | 60.0 | None |  |
| FSC_NODCrawlerA_LaserRefractionWeaponThree | 15.0 | 1 | 2 | 60.0 | None |  |
| FSC_NODCrawlerA_MillenniumLasersRefractionWeaponThree | 15.0 | 1 | 2 | 60.0 | None |  |
| FSC_NODCrawlerB_LaserRefractionWeaponThree | 15.0 | 1 | 2 | 60.0 | None |  |
| FSC_NODCrawlerB_MillenniumLasersRefractionWeaponThree | 15.0 | 1 | 2 | 60.0 | None |  |
| FSC_NODFlameColumnLauncherWarhead | 15.0 | 0 | 3 | 60.0 | None |  |
| FSC_NODFlameColumnLauncherWarhead_FirestormIgnition | 15.0 | 0 | 3 | 60.0 | None |  |
| FSC_NODObeliskOfRevelation_LaserRefractionWeaponThree | 15.0 | 1 | 2 | 60.0 | None |  |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWeaponThree | 15.0 | 1 | 2 | 60.0 | None |  |
| FSC_AlienPhantasmLaserEmitterSweepWeapon_GravityLasers | 15.0 | 0 | 3 | 60.0 | None |  |
| FSC_GDIArbiterSeismicArtilleryCannonWarhead | 15.0 | 0 | 2 | 45.0 | None |  |
| FSC_GDIAvalancheGroundShakerArtilleryWarhead | 15.0 | 0 | 2 | 45.0 | None | FSC_FX_GDIAvalanche_WarheadImpact |
| FSC_GDIBulldogImpactRipshotCannonWarhead | 15.0 | 0 | 2 | 45.0 | None |  |
| FSC_GDIBulldogImpactRipshotCannonWarhead_FragmentationRegulators | 15.0 | 0 | 2 | 45.0 | None |  |
| FSC_GDICrawlerRotaryCannon | 15.0 | 0 | 2 | 45.0 | None | FX_GDIBatteryFire |
| FSC_GDIGoodBoy_CigerattePacksWarhead | 15.0 | 0 | 2 | 45.0 | None |  |
