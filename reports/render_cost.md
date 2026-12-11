# Static render cost per unit model (addon-new vs native Firestorm)

Default-state model of each unit. Meshes ~ draw calls per instance; tris and bones per instance. Static, not measured.

| Kind | metric | native median | native p90 | native max | addon-new n | addon median | addon p90 | addon max |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| INFANTRY | meshes | 2.0 | 4 | 5 | 4 | 2.5 | 3 | 3 |
| INFANTRY | tris | 669.0 | 1883 | 2633 | 4 | 1420.0 | 1454 | 2168 |
| INFANTRY | bones | 24.0 | 33 | 41 | 4 | 31.5 | 33 | 34 |
| VEHICLE | meshes | 5 | 11 | 21 | 46 | 4.0 | 8 | 14 |
| VEHICLE | tris | 1778 | 3162 | 5971 | 46 | 2846.5 | 4672 | 6923 |
| VEHICLE | bones | 21 | 47 | 92 | 46 | 34.0 | 66 | 80 |
| AIRCRAFT | meshes | 1 | 3 | 28 | 13 | 2 | 3 | 5 |
| AIRCRAFT | tris | 760 | 1588 | 4708 | 13 | 1950 | 3256 | 7656 |
| AIRCRAFT | bones | 10 | 27 | 139 | 13 | 21 | 45 | 61 |
| STRUCTURE | meshes | 1 | 5 | 13 | 25 | 2 | 4 | 15 |
| STRUCTURE | tris | 1042 | 2376 | 4458 | 25 | 3047 | 5145 | 5227 |
| STRUCTURE | bones | 3 | 28 | 39 | 25 | 57 | 74 | 78 |

## Heaviest addon-new unit models (by triangles)

| Object | kind | model | meshes | tris | shadow meshes | bones |
|---|---|---|---:|---:|---:|---:|
| FSC_GDIArcus | AIRCRAFT | FSC_GUX_AIRCRAFTS_SKN | 1 | 7656 | 1 | 61 |
| FSC_NODOffensiveCrawler | VEHICLE | FSC_NUX_CRAWLERB_SKN | 2 | 6923 | 2 | 59 |
| FSC_NODSupportCrawler | AIRCRAFT | FSC_NUX_CRAWLERC_SKN | 1 | 5296 | 1 | 48 |
| FSC_NODSupportCrawler_VehicleToStructureAircraft | VEHICLE | FSC_NUX_CRAWLERC_SKN | 1 | 5296 | 1 | 48 |
| FSC_NODSupportCrawler_VehicleToStructureVehicle | VEHICLE | FSC_NUX_CRAWLERC_SKN | 1 | 5296 | 1 | 48 |
| FSC_NODEiffel | VEHICLE | FSC_NUL_VEHICLEAC_SKN | 2 | 5275 | 2 | 47 |
| FSC_NODIgnitor | STRUCTURE | FSC_NSL_STRUCTUREK_SKN | 6 | 5227 | 3 | 21 |
| FSC_NODSupportCrawler_StructureAircraft | STRUCTURE | FSC_NSX_CRAWLERC_SKN | 1 | 5145 | 1 | 57 |
| FSC_NODSupportCrawler_StructureVehicle | STRUCTURE | FSC_NSX_CRAWLERC_SKN | 1 | 5145 | 1 | 57 |
| FSC_NODSupportCrawler_TransformingToVehicle | VEHICLE | FSC_NSX_CRAWLERC_SKN | 1 | 5145 | 1 | 57 |
| FR_AI_FSC_NODSupportCrawler_StructureAircraft | STRUCTURE | FSC_NSX_CRAWLERC_SKN | 1 | 5145 | 1 | 57 |
| FSC_GDIMastodon | VEHICLE | FSC_GUVEHICLEL_SKN | 7 | 4672 | 2 | 80 |
| FSC_NODDefensiveCrawler | VEHICLE | FSC_NUX_CRAWLERA_SKN | 1 | 4372 | 1 | 52 |
| FSC_NODOffensiveCrawler_Deployed | STRUCTURE | FSC_NSX_CRAWLERB_SKN | 2 | 4344 | 2 | 66 |
| FSC_NODOffensiveCrawler_TransformingToVehicle | VEHICLE | FSC_NSX_CRAWLERB_SKN | 2 | 4344 | 2 | 66 |
| FR_AI_FSC_NODOffensiveCrawler_Deployed | STRUCTURE | FSC_NSX_CRAWLERB_SKN | 2 | 4344 | 2 | 66 |
| FSC_NODMontauk | VEHICLE | FSC_NUMONTAUK_SKN | 10 | 3972 | 0 | 40 |
| FSC_GDISupportCrawler_StructureAircraft | STRUCTURE | FSC_GSX_CRAWLERC_SKN | 1 | 3960 | 1 | 74 |
| FSC_GDISupportCrawler_StructureVehicle | STRUCTURE | FSC_GSX_CRAWLERC_SKN | 1 | 3960 | 1 | 74 |
| FSC_GDISupportCrawler_TransformingToVehicle | VEHICLE | FSC_GSX_CRAWLERC_SKN | 1 | 3960 | 1 | 74 |
| FR_AI_FSC_GDISupportCrawler_StructureAircraft | STRUCTURE | FSC_GSX_CRAWLERC_SKN | 1 | 3960 | 1 | 74 |
| FSC_GDIDefensiveCrawler | VEHICLE | FSC_GUX_CRAWLERA_SKN | 3 | 3845 | 1 | 50 |
| FSC_NODFlameTank_EP1 | VEHICLE | FSC_NUM_VEHICLEF_SKN | 5 | 3806 | 5 | 20 |
| FSC_NODDefensiveCrawler_Deployed | STRUCTURE | FSC_NSX_CRAWLERA_SKN | 2 | 3799 | 1 | 57 |
| FSC_NODDefensiveCrawler_TransformingToVehicle | VEHICLE | FSC_NSX_CRAWLERA_SKN | 2 | 3799 | 1 | 57 |
| FR_AI_FSC_NODDefensiveCrawler_Deployed | STRUCTURE | FSC_NSX_CRAWLERA_SKN | 2 | 3799 | 1 | 57 |
| FSC_GDIWolf | VEHICLE | FSC_GUM_VEHICLEAB_SKN | 8 | 3504 | 5 | 21 |
| FSC_GDISheppardTank | VEHICLE | FSC_GUVEHICLEAH_SKN | 6 | 3456 | 6 | 16 |
| FSC_GDIPaladin | AIRCRAFT | FSC_GUM_AIRCRAFTP_SKN | 3 | 3256 | 1 | 21 |
| FSC_GDISupportCrawler | AIRCRAFT | FSC_GUX_CRAWLERC_SKN | 1 | 3102 | 1 | 45 |

## Heaviest native unit models (by triangles), for reference

| Object | kind | meshes | tris | bones |
|---|---|---:|---:|---:|
| NODDarkTwilight | VEHICLE | 7 | 5971 | 54 |
| AlienEradicatorHexapod | VEHICLE | 15 | 5608 | 89 |
| NODAvatar | VEHICLE | 10 | 5428 | 54 |
| NODRedeemer | VEHICLE | 19 | 5197 | 82 |
| GDIMammothMK2 | VEHICLE | 12 | 4897 | 92 |
| GDIMARV | VEHICLE | 21 | 4724 | 54 |
| GDIKodiak | AIRCRAFT | 28 | 4708 | 74 |
| NODLeviathan | AIRCRAFT | 4 | 4505 | 33 |
| GDITiberiumProcessingPlant | STRUCTURE | 4 | 4458 | 4 |
| NODTechAssemblyPlant | STRUCTURE | 7 | 4377 | 8 |
| GDIAdvancedLab | STRUCTURE | 6 | 4370 | 5 |
| TiberiumFloater | AIRCRAFT | 3 | 4360 | 139 |
