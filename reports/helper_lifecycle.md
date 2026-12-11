# Addon helper objects: lifetime and creators

193 addon-new helper objects (SYSTEM or no draw module). Leak risk = persists and is created by a repeating source.

Leak-risk helpers: 0. Persistent helpers: 4.

| Helper | persists | lifetime | update modules | creators (host: module, repeat) |
|---|---|---|---|---|
| FR_CampaignAIBlocker | True | - |  |  |
| FSC_PaidCrawlerProviderAlien | True | - | AIUpdate |  |
| FSC_PaidCrawlerProviderGDI | True | - | AIUpdate |  |
| FSC_PaidCrawlerProviderNOD | True | - | AIUpdate |  |
| FR_AIControllerAlien | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | AlienDronePlatform: OCLUpdate once; AlienDronePlatformPVEGameMode: OCLUpdate once; AlienMCV: OCLUpdate once; AlienMCVPVEGameMode: OCLUpdate once; AlienMobileWarpBeacon: OCLUpdate once; FSC_AlienPhantasm: OCLUpdate once; FSC_AlienShardWalker: OCLUpdate once |
| FR_AIControllerGDI | False | 3s | AIUpdate, LifetimeUpdate, OCLUpdate | GDIConstructionYard: SpawnBehavior once; GDIConstructionYardPVEGameMode: SpawnBehavior once |
| FR_AIControllerGDIDefensive | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | FR_AI_FSC_GDIDefensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_GDIOffensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_GDISupportCrawler_StructureAircraft: OCLUpdate once; FSC_GDIAAScout: OCLUpdate once; FSC_GDIArcus: OCLUpdate once; FSC_GDIBulldog: OCLUpdate once; FSC_GDIColossus: OCLUpdate once |
| FR_AIControllerGDIOffensive | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | FR_AI_FSC_GDIDefensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_GDIOffensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_GDISupportCrawler_StructureAircraft: OCLUpdate once; FSC_GDIAAScout: OCLUpdate once; FSC_GDIArcus: OCLUpdate once; FSC_GDIBulldog: OCLUpdate once; FSC_GDIColossus: OCLUpdate once |
| FR_AIControllerGDISupport | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | FR_AI_FSC_GDIDefensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_GDIOffensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_GDISupportCrawler_StructureAircraft: OCLUpdate once; FSC_GDIAAScout: OCLUpdate once; FSC_GDIArcus: OCLUpdate once; FSC_GDIBulldog: OCLUpdate once; FSC_GDIColossus: OCLUpdate once |
| FR_AIControllerNOD | False | 3s | AIUpdate, LifetimeUpdate, OCLUpdate | NODConstructionYard: SpawnBehavior once; NODConstructionYardPVEGameMode: SpawnBehavior once |
| FR_AIControllerNODDefensive | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | FR_AI_FSC_NODDefensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_NODOffensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_NODSupportCrawler_StructureAircraft: OCLUpdate once; FSC_NODBasilisk: OCLUpdate once; FSC_NODCenturion: OCLUpdate once; FSC_NODCobra: OCLUpdate once; FSC_NODCyborgCommando_EP1: O |
| FR_AIControllerNODOffensive | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | FR_AI_FSC_NODDefensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_NODOffensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_NODSupportCrawler_StructureAircraft: OCLUpdate once; FSC_NODBasilisk: OCLUpdate once; FSC_NODCenturion: OCLUpdate once; FSC_NODCobra: OCLUpdate once; FSC_NODCyborgCommando_EP1: O |
| FR_AIControllerNODSupport | False | 120s | AISpecialPowerUpdate, AIUpdate, LifetimeUpdate | FR_AI_FSC_NODDefensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_NODOffensiveCrawler_Deployed: OCLUpdate once; FR_AI_FSC_NODSupportCrawler_StructureAircraft: OCLUpdate once; FSC_NODBasilisk: OCLUpdate once; FSC_NODCenturion: OCLUpdate once; FSC_NODCobra: OCLUpdate once; FSC_NODCyborgCommando_EP1: O |
| FR_AIResearchGrantGDIDefensiveUplink | False | 2s | LifetimeUpdate | FR_AIResearchTimerGDIDefensiveUplink: OCLUpdate once |
| FR_AIResearchGrantGDIDefensiveWeapons | False | 2s | LifetimeUpdate | FR_AIResearchTimerGDIDefensiveWeapons: OCLUpdate once |
| FR_AIResearchGrantGDIOffensiveUplink | False | 2s | LifetimeUpdate | FR_AIResearchTimerGDIOffensiveUplink: OCLUpdate once |
| FR_AIResearchGrantGDIOffensiveWeapons | False | 2s | LifetimeUpdate | FR_AIResearchTimerGDIOffensiveWeapons: OCLUpdate once |
| FR_AIResearchGrantGDISupportUplink | False | 2s | LifetimeUpdate | FR_AIResearchTimerGDISupportUplink: OCLUpdate once |
| FR_AIResearchGrantGDISupportWeapons | False | 2s | LifetimeUpdate | FR_AIResearchTimerGDISupportWeapons: OCLUpdate once |
| FR_AIResearchGrantNODDefensiveUplink | False | 2s | LifetimeUpdate | FR_AIResearchTimerNODDefensiveUplink: OCLUpdate once |
| FR_AIResearchGrantNODDefensiveWeapons | False | 2s | LifetimeUpdate | FR_AIResearchTimerNODDefensiveWeapons: OCLUpdate once |
| FR_AIResearchGrantNODOffensiveUplink | False | 2s | LifetimeUpdate | FR_AIResearchTimerNODOffensiveUplink: OCLUpdate once |
| FR_AIResearchGrantNODOffensiveWeapons | False | 2s | LifetimeUpdate | FR_AIResearchTimerNODOffensiveWeapons: OCLUpdate once |
| FR_AIResearchGrantNODSupportUplink | False | 2s | LifetimeUpdate | FR_AIResearchTimerNODSupportUplink: OCLUpdate once |
| FR_AIResearchGrantNODSupportWeapons | False | 2s | LifetimeUpdate | FR_AIResearchTimerNODSupportWeapons: OCLUpdate once |
| FR_AIResearchTimerGDIDefensiveUplink | False | 6.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerGDIDefensiveWeapons | False | 21.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerGDIOffensiveUplink | False | 6.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerGDIOffensiveWeapons | False | 21.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerGDISupportUplink | False | 6.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerGDISupportWeapons | False | 21.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerNODDefensiveUplink | False | 6.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerNODDefensiveWeapons | False | 21.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerNODOffensiveUplink | False | 6.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerNODOffensiveWeapons | False | 21.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerNODSupportUplink | False | 6.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_AIResearchTimerNODSupportWeapons | False | 21.0s | LifetimeUpdate, OCLUpdate | (no firer found):  ? |
| FR_ArrivalVisual_AlienDeploymentMeteor | False | 1.4s | LifetimeUpdate | AlienDeploymentMeteorBeacon: CreateObjectDie CreateObjectDie |
| FR_ArrivalVisual_AlienDeploymentMeteorPVEGameMode | False | 1.4s | LifetimeUpdate | AlienDeploymentMeteorBeacon: CreateObjectDie CreateObjectDie |
| FR_ArrivalVisual_GDIDeploymentDropPod | False | 2.5s | LifetimeUpdate | GDIDeploymentPodBeacon: CreateObjectDie CreateObjectDie |
| FR_ArrivalVisual_GDIDeploymentDropPodPVEGameMode | False | 2.5s | LifetimeUpdate | GDIDeploymentPodBeacon: CreateObjectDie CreateObjectDie |
| FR_ArrivalVisual_NODDeploymentBurrowPod | False | 1.7s | LifetimeUpdate | NODDeploymentPodBeacon: CreateObjectDie CreateObjectDie |
| FR_ArrivalVisual_NODDeploymentBurrowPodPVEGameMode | False | 1.7s | LifetimeUpdate | NODDeploymentPodBeacon: CreateObjectDie CreateObjectDie |
| FSC_Delivery_GDIDefensiveCrawler | False | 2.5s | LifetimeUpdate | FSC_FreeCrawlerProviderGDI: OCLSpecialPower OCLSpecialPower; GDISpaceCommandUplink: OCLSpecialPower OCLSpecialPower |
| FSC_Delivery_GDIOffensiveCrawler | False | 2.5s | LifetimeUpdate | FSC_FreeCrawlerProviderGDI: OCLSpecialPower OCLSpecialPower; GDISpaceCommandUplink: OCLSpecialPower OCLSpecialPower |
| FSC_Delivery_GDISupportCrawler | False | 2.5s | LifetimeUpdate | FSC_FreeCrawlerProviderGDI: OCLSpecialPower OCLSpecialPower; GDISpaceCommandUplink: OCLSpecialPower OCLSpecialPower |
| FSC_Delivery_NODDefensiveCrawler | False | 1.7s | LifetimeUpdate | FSC_FreeCrawlerProviderNOD: OCLSpecialPower OCLSpecialPower; NODTiberiumLiquidationFacility: OCLSpecialPower OCLSpecialPower |
| FSC_Delivery_NODOffensiveCrawler | False | 1.7s | LifetimeUpdate | FSC_FreeCrawlerProviderNOD: OCLSpecialPower OCLSpecialPower; NODTiberiumLiquidationFacility: OCLSpecialPower OCLSpecialPower |
| FSC_Delivery_NODSupportCrawler | False | 1.7s | LifetimeUpdate | FSC_FreeCrawlerProviderNOD: OCLSpecialPower OCLSpecialPower; NODTiberiumLiquidationFacility: OCLSpecialPower OCLSpecialPower |
| FSC_EmergencyRequisitionsProviderAlien | False | replaced by FSC_FreeCrawlerSpent | AIUpdate | AlienDeploymentMeteorBeacon: CreateObjectDie CreateObjectDie; AlienDronePlatform: OCLUpdate once; AlienDronePlatformPVEGameMode: OCLUpdate once; AlienMCV: OCLUpdate once; AlienMCVPVEGameMode: OCLUpdate once |
| FSC_EmergencyRequisitionsProviderGDI | False | replaced by FSC_FreeCrawlerSpent | AIUpdate | GDIConstructionYard: OCLUpdate once; GDIConstructionYardPVEGameMode: OCLUpdate once; GDIDeploymentPodBeacon: CreateObjectDie CreateObjectDie; GDIMCV: OCLUpdate once; GDIMCVPVEGameMode: OCLUpdate once |
| FSC_EmergencyRequisitionsProviderNOD | False | replaced by FSC_FreeCrawlerSpent | AIUpdate | NODConstructionYard: OCLUpdate once; NODConstructionYardPVEGameMode: OCLUpdate once; NODDeploymentPodBeacon: CreateObjectDie CreateObjectDie; NODMCV: OCLUpdate once; NODMCVPVEGameMode: OCLUpdate once |
| FSC_FreeCrawlerChoiceToken | False | 2s | LifetimeUpdate, OCLUpdate | (no firer found):  ?; FR_AIControllerAlien: OCLSpecialPower OCLSpecialPower; FSC_FreeCrawlerProviderAlien: OCLSpecialPower OCLSpecialPower; FSC_FreeCrawlerProviderGDI: OCLSpecialPower OCLSpecialPower; FSC_FreeCrawlerProviderNOD: OCLSpecialPower OCLSpecialPower |
| FSC_FreeCrawlerProviderAlien | False | replaced by FSC_FreeCrawlerSpent | AIUpdate | AlienDronePlatform: OCLUpdate once; AlienDronePlatformPVEGameMode: OCLUpdate once; AlienMCV: OCLUpdate once; AlienMCVPVEGameMode: OCLUpdate once |
| FSC_FreeCrawlerProviderGDI | False | replaced by FSC_FreeCrawlerSpent | AIUpdate | GDIConstructionYard: OCLUpdate once; GDIMCV: OCLUpdate once |
| FSC_FreeCrawlerProviderNOD | False | replaced by FSC_FreeCrawlerSpent | AIUpdate | NODConstructionYard: OCLUpdate once; NODMCV: OCLUpdate once |
| FSC_FreeCrawlerRetireToken | False | 1s | LifetimeUpdate | FSC_FreeCrawlerChoiceToken: OCLUpdate once |
| FSC_FreeCrawlerSpent | False | 1s | LifetimeUpdate | FSC_EmergencyRequisitionsProviderAlien: ReplaceSelfUpgrade once; FSC_EmergencyRequisitionsProviderGDI: ReplaceSelfUpgrade once; FSC_EmergencyRequisitionsProviderNOD: ReplaceSelfUpgrade once; FSC_FreeCrawlerProviderAlien: ReplaceSelfUpgrade once; FSC_FreeCrawlerProviderGDI: ReplaceSelfUpgrade once; F |
| FSC_GDIArbiterEarthquakeRadiateProjectile | False | - |  |  |
| FSC_GDIArcusMissileProjectile | False | - |  |  |
| FSC_GDIArcusMissileProjectile_HEATFS | False | - |  |  |
| FSC_GDIArcusMissileProjectile_Veteran | False | - |  |  |
| FSC_GDIArcusMissileProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_GDIArcus_LoneHarbingerProjectile | False | - |  |  |
| FSC_GDIAvalancheGroundShakerProjectile | False | - |  |  |
| FSC_GDIBulldogImpactRipshotCannonProjectile | False | - |  |  |
| FSC_GDIBulldogImpactRipshotCannonProjectile_FragmentationRegulators | False | - |  |  |
| FSC_GDIBulldogImpactRipshotCannonProjectile_FragmentationRegulators_Veteran | False | - |  |  |
| FSC_GDIBulldogImpactRipshotCannonProjectile_Veteran | False | - |  |  |
| FSC_GDIDropPodBase_GDIColossus | False | 1.5s | FireWeaponUpdate, LifetimeUpdate | FSC_GDIDropPodBaseBeacon_GDIColossus: CreateObjectDie CreateObjectDie |
| FSC_GDIDropPodBase_GDIJuggernaught_EP1 | False | 1.5s | FireWeaponUpdate, LifetimeUpdate | FSC_GDIDropPodBaseBeacon_GDIJuggernaught_EP1: CreateObjectDie CreateObjectDie |
| FSC_GDIDropPodBase_GDIMammothTank_EP1 | False | 1.5s | FireWeaponUpdate, LifetimeUpdate | FSC_GDIDropPodBaseBeacon_GDIMammothTank_EP1: CreateObjectDie CreateObjectDie |
| FSC_GDIDropPodBase_GDIPaladinTank | False | 1.5s | FireWeaponUpdate, LifetimeUpdate | FSC_GDIDropPodBaseBeacon_GDIPaladinTank: CreateObjectDie CreateObjectDie |
| FSC_GDIHammerheadRocketProjectile | False | - |  |  |
| FSC_GDIHammerheadRocketProjectile_HEATFS | False | - |  |  |
| FSC_GDIHammerheadRocketProjectile_Veteran | False | - |  |  |
| FSC_GDIHammerheadRocketProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_GDIHammerhead_EP1_RocketProjectile | False | - |  |  |
| FSC_GDIHammerhead_EP1_RocketProjectile_HEATFS | False | - |  |  |
| FSC_GDIHammerhead_EP1_RocketProjectile_Veteran | False | - |  |  |
| FSC_GDIHammerhead_EP1_RocketProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_GDIHunterTankPenetratorCannonProjectile | False | - |  |  |
| FSC_GDIHunterTankPenetratorCannonProjectile_HEATFS | False | - |  |  |
| FSC_GDIHunterTankPenetratorCannonProjectile_HEATFS_Veteran | False | - |  |  |
| FSC_GDIHunterTankPenetratorCannonProjectile_Veteran | False | - |  |  |
| FSC_GDIJuggernaut_EP1_MineProjectile | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SonicArtilleryProjectileM | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SonicArtilleryProjectileM_HarmonicResonator | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SonicArtilleryProjectileM_Veteran | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SonicArtilleryProjectileM_Veteran_HarmonicResonator | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SuperHeavySonicArtillery_Projectile | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SuperHeavySonicArtillery_Projectile_HarmonicResonators | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SuperHeavySonicArtillery_Projectile_Veteran | False | - |  |  |
| FSC_GDIJuggernaut_EP1_SuperHeavySonicArtillery_Projectile_Veteran_HarmonicResonators | False | - |  |  |
| FSC_GDIMammothRocketPodMissileProjectile_HEATFS | False | - |  |  |
| FSC_GDIMammothRocketPodMissileProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_GDIMastdonMissilePodMissileProjectile | False | - |  |  |
| FSC_GDIMastdonMissilePodMissileProjectile_HEATFS | False | - |  |  |
| FSC_GDIMastdonMissilePodMissileProjectile_Veteran | False | - |  |  |
| FSC_GDIMastdonMissilePodMissileProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_GDIMastodonBlaster_Projectile | False | - |  |  |
| FSC_GDIMastodonBlaster_Projectile_HarmonicResonators | False | - |  |  |
| FSC_GDIMastodonBlaster_Projectile_Veteran | False | - |  |  |
| FSC_GDIMastodonBlaster_Projectile_Veteran_HarmonicResonators | False | - |  |  |
| FSC_GDIMissileSoldierMissileProjectile_HEATFS | False | - |  |  |
| FSC_GDIMissileSoldierMissileProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_GDIOrcaMKIVMissileProjectile_TR | False | - |  |  |
| FSC_GDIOrcaMKIVMissileProjectile_TR_HEATFS | False | - |  |  |
| FSC_GDIOrcaMKIVMissileProjectile_TR_Veteran | False | - |  |  |
| FSC_GDIOrcaMKIVMissileProjectile_TR_Veteran_HEATFS | False | - |  |  |
| FSC_GDIPaladinLaserRefractionObjectOne | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_GDIPaladinRefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_GDIPaladinLaserRefractionObjectThird | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_GDIPaladinRefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_GDIPaladinLaserRefractionObjectTwo | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_GDIPaladinRefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_GDIRhinoArtilleryProjectile | False | - |  |  |
| FSC_GDIRhinoArtilleryProjectile_SeismicMunition | False | - |  |  |
| FSC_GDIRhinoArtilleryProjectile_SeismicMunition_Veteran | False | - |  |  |
| FSC_GDIRhinoArtilleryProjectile_Veteran | False | - |  |  |
| FSC_GDITankShellProjectile | False | - |  |  |
| FSC_GDITankShellProjectile_SeismicMunition | False | - |  |  |
| FSC_GDITankShellProjectile_SeismicMunition_Crawler | False | - |  |  |
| FSC_GDITankShellProjectile_StructureSonic_CrawlerA | False | - |  |  |
| FSC_GDITankShellProjectile_Veteran | False | - |  |  |
| FSC_GDITankShellProjectile_Veteran_SeismicMunition | False | - |  |  |
| FSC_GDITankShellProjectile_Veteran_SeismicMunition_Crawler | False | - |  |  |
| FSC_GDIThunderheadMissileProjectile | False | - |  |  |
| FSC_GDIThunderheadMissileProjectile_HEATFS | False | - |  |  |
| FSC_GDIThunderheadMissileProjectile_Veteran | False | - |  |  |
| FSC_GDIThunderheadMissileProjectile_Veteran_HEATFS | False | - |  |  |
| FSC_NODCrawlerA_LaserRefractionObjectOne | False | 0.45s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerA_RefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_NODCrawlerA_LaserRefractionObjectThird | False | 0.45s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerA_RefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_NODCrawlerA_LaserRefractionObjectTwo | False | 0.45s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerA_RefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_NODCrawlerA_MillenniumLasersRefractionObjectOne | False | 0.45s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerA_MillenniumLasersRefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_NODCrawlerA_MillenniumLasersRefractionObjectThird | False | 0.45s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerA_MillenniumLasersRefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_NODCrawlerA_MillenniumLasersRefractionObjectTwo | False | 0.45s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerA_MillenniumLasersRefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_LaserRefractionObjectOne | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerB_RefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_LaserRefractionObjectThird | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerB_RefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_LaserRefractionObjectTwo | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerB_RefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_MillenniumLasersRefractionObjectOne | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerB_MillenniumLasersRefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_MillenniumLasersRefractionObjectThird | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerB_MillenniumLasersRefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_MillenniumLasersRefractionObjectTwo | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODCrawlerB_MillenniumLasersRefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_NODCrawlerB_Projectile | False | - |  |  |
| FSC_NODCrawlerB_Projectile_FirestormIgnition | False | - |  |  |
| FSC_NODDrillerPod_NODDevilsTongue | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODDevilsTongue: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_NODEiffel | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODEiffel: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_NODFlameTank | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODFlameTank: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_NODMantis | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODMantis: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_NODPurifier | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODPurifier: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_NODStealthTank_EP1 | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODStealthTank_EP1: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_SM_NODFaithfulLiberators | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_SM_NODFaithfulLiberators: CreateObjectDie CreateObjectDie |
| FSC_NODDrillerPod_ScorpionTank_EP1 | False | 0.75s | FireWeaponUpdate, LifetimeUpdate | FSC_NODDrillerPodBeacon_NODScorpionTank_IV: CreateObjectDie CreateObjectDie |
| FSC_NODEiffel_PlasmaBlasterProjectile | False | - |  |  |
| FSC_NODEiffel_PlasmaBlasterProjectile_BlueTiberiumReserves | False | - |  |  |
| FSC_NODEiffel_PlasmaBlasterProjectile_Veteran | False | - |  |  |
| FSC_NODEiffel_PlasmaBlasterProjectile_Veteran_BlueTiberiumReserves | False | - |  |  |
| FSC_NODFlameColumnFireball_Projectile | False | - |  |  |
| FSC_NODFlameColumnFireball_Projectile_FirestormIgnition | False | - |  |  |
| FSC_NODGenericFirestormDummyProjectile | False | - |  |  |
| FSC_NODGenericProjectileFirestormEffect_Artillery | False | 2s | FireWeaponUpdate, LifetimeUpdate | weapon FSC_NODGenericFirestormDummyWeaponWarhead_Artillery: WeaponOCLNugget per shot |
| FSC_NODGenericRocketProjectile | False | - |  |  |
| FSC_NODGenericRocketProjectile_BlueTibcore | False | - |  |  |
| FSC_NODGenericRocketProjectile_RedTibcore | False | - |  |  |
| FSC_NODGenericRocketProjectile_Tibcore | False | - |  |  |
| FSC_NODGenericRocketProjectile_Veteran | False | - |  |  |
| FSC_NODGenericRocketProjectile_Veteran_BlueTibcore | False | - |  |  |
| FSC_NODGenericRocketProjectile_Veteran_RedTibcore | False | - |  |  |
| FSC_NODGenericRocketProjectile_Veteran_Tibcore | False | - |  |  |
| FSC_NODIgnitorProjectile | False | - |  |  |
| FSC_NODIndraArtillery_ElectricalLasso_Projectile | False | - |  |  |
| FSC_NODIndraArtillery_ElectricalLasso_Projectile_FirestormIgnition | False | - |  |  |
| FSC_NODIndraArtillery_ElectricalLasso_Projectile_Veteran | False | - |  |  |
| FSC_NODIndraArtillery_ElectricalLasso_Projectile_Veteran_FirestormIgnition | False | - |  |  |
| FSC_NODObeliskOfRevelation_LaserRefractionObjectOne | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODObeliskOfRevelation_RefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_NODObeliskOfRevelation_LaserRefractionObjectThird | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODObeliskOfRevelation_RefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_NODObeliskOfRevelation_LaserRefractionObjectTwo | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODObeliskOfRevelation_RefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionObjectOne | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWarheadOne: WeaponOCLNugget per shot |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionObjectThird | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWarheadThree: WeaponOCLNugget per shot |
| FSC_NODObeliskOfRevelation_MillenniumLasersRefractionObjectTwo | False | 0.7s | AIUpdate, LifetimeUpdate, WeaponSetUpdate | weapon FSC_NODObeliskOfRevelation_MillenniumLasersRefractionWarheadTwo: WeaponOCLNugget per shot |
| FSC_NODStealthTank_VehE_RocketProjectile | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_BlueTibcore | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_RedTibcore | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_Tibcore | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran_BlueTibcore | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran_RedTibcore | False | - |  |  |
| FSC_NODStealthTank_VehE_RocketProjectile_Veteran_Tibcore | False | - |  |  |
| FSC_NODTankShellProjectile | False | - |  |  |
| FSC_NODTankShellProjectile_IgnitorRounds | False | - |  |  |
| FSC_NODTankShellProjectile_Veteran | False | - |  |  |
| FSC_NODTankShellProjectile_Veteran_IgnitorRounds | False | - |  |  |
| FSC_StartingFundsRetireToken | False | 1s | LifetimeUpdate | FSC_StartingFundsUseToken: OCLUpdate once |
| FSC_StartingFundsUseToken | False | 2s | LifetimeUpdate, OCLUpdate | FR_AIControllerAlien: OCLSpecialPower OCLSpecialPower; FR_AIControllerGDIDefensive: OCLSpecialPower OCLSpecialPower; FR_AIControllerGDIOffensive: OCLSpecialPower OCLSpecialPower; FR_AIControllerGDISupport: OCLSpecialPower OCLSpecialPower; FR_AIControllerNODDefensive: OCLSpecialPower OCLSpecialPower; |
| FSC_SupplyClickMoney | False | 1.5s | AutoDepositUpdate, LifetimeUpdate | FR_AIControllerAlien: OCLSpecialPower OCLSpecialPower; FR_AIControllerGDIDefensive: OCLSpecialPower OCLSpecialPower; FR_AIControllerGDIOffensive: OCLSpecialPower OCLSpecialPower; FR_AIControllerGDISupport: OCLSpecialPower OCLSpecialPower; FR_AIControllerNODDefensive: OCLSpecialPower OCLSpecialPower; |
| SteelTalonsOverloadBeamProjectile | False | - |  |  |
