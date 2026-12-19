# Gaia DR4 Release Errata, Known Issues & Conflicts

Synthesizes all **35 official ESA Gaia DR4 Known Issues** ([cosmos.esa.int/web/gaia/dr4-known-issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues), notice inventory rechecked 2026-12-19), the original **27 A&A DR4 special-issue papers** (DOI `10.1051/0004-6361/202661211`–`202663576`), and live `gaiadr4` TAP checks against Documentation release 1.0 (2026-11-30). Use alongside `query_schema.py`.

## 1. Official ESA DR4 Known Issues (All 35 Notices)

### Consolidation, Astrometry, SEAPipe & Imaging
- **Duplicate close pairs (`#DuplicateSources`)**: `gaia_source` retains 118,920 pairs within 120 mas (87,970 flagged by `crowded_field_source_environment_match.both_in_gaia_source = true`; ~8,000 have identical positions after astrometry replacement). Preserve both IDs until match/astrometry provenance is resolved.
- **Missing PM & parallax for NSS binaries (`#MissingPMParallax`)**: When `gaia_source.parallax IS NULL` with an NSS `astrometry_origin`, recover parallax/PM from `nss_acceleration_astro` (`JerkColour`: 2,995,624), `nss_two_body_orbit` (`OrbitalPoorlyConstrained`: 539,790; `AstroSpectroSB2`: 1,108) — keep these as published model counts, not deduplicated source counts. Missing motion also broke epoch propagation in <20 DR3 matches (incl. omi02 Eri B).
- **Large negative parallaxes for extended sources (`#LargeNegativeParallaxes`)**: Structure-selected QSO/galaxy subsets can retain ≥100 μas negative parallax bias after `gaia_source.tentative_parallax_bias` subtraction; report cuts on `astrometric_gof_al`, `(BP+RP)/G`, `sea_env_flag`, and host detection.
- **CRF4–DR3 cross-match errors (`#CRF4crossmatchwithDR3`)**: 10,119 erroneous DR3 IDs in `gaia_crf4.source_id_dr3` (§25.13.2 / live TAP spelling; ESA notice prose writes `source_in_dr3` and the ESA ZIP header writes `sourceIdDr3`; IDs are in the DR3 namespace).
- **Crowded-field epoch photometry flag (`#FlagHasEpochPhotometryFalse`)**: `crowded_field_source.has_epoch_photometry` is erroneously `false` for **all** sources; request `EPOCH_PHOTOMETRY_CROWDED_FIELD` directly.
- **Empty residual images (`#EmptyResidualImages`)**: 51 `residual_image` sources have an all-zero `flux_map` (check ESA ID list or array before inferring non-detection).
- **SEAPipe zero astrometry (`#SourceEnvZeroValues`)**: 21,584 `gaia_source_environment` rows (`astrometry_origin` 1 or 2) have erroneous exact `0` in `parallax`, `pmra`, or `pmdec`.
- **SEAPipe spurious sources (`#SourceEnvSpuriousSources`)**: Remove the 942 ESA-listed spurious `gaia_source_environment` detections within 75 mas of a neighbour (do not use a blind proximity cut).
- **SEAPipe secondary errors (`#SourceEnvUnderestimatedError2ndSources`)**: In `gaia_source_environment`, secondary formal parallax/PM errors are underestimated and correlated with the primary (`matched_to_parent` 1 or 2); do not precision-weight secondaries by formal errors alone.
- **SEAPipe `matched` flag (`#SourceEnvErrFlag`)**: `gaia_source_environment.matched` is erroneously `false` for 7,965,000 matched sources; join `all_source_match.sea_source_id = gaia_source_environment.source_id` instead.

### Photometry, XP & Synthetic Photometry (GSPC)
- **G-band unreliability mismatch (`#FlagUnreliableGPhotometry`)**: For `g_photometry_origin = 'all_source_photometry'`, check **both** `gaia_source.unreliable_g_photometry` (~9M main-table-only warnings from <10 G CCD obs) and `all_source_photometry.unreliable_g` (~33,000 PhotPipe-only warnings where intended fallback was `all_source_astrometry.raw_g_mean_mag`).
- **Epoch photometry error renormalization (`#ErrorsEpochPhotometry`)**: For `epoch_photometry`, add the band- and magnitude-dependent `AdditionalFluxError` in quadrature (`hypot(flux_error, AdditionalFluxError)`); CU7 variability tables already include this internally.
- **GSPC JKC B completeness (`#SynthPhotCompleteness`)**: In `synthetic_photometry_gspc`, archived JKC B used `BP−RP ∈ [0.5, 2.8]` instead of `[−0.5, 2.8]`; use the external complete JKC catalogue for blue standards.
- **GSPC missing systems (`#SynthPhotMissingPhotometricSystems`)**: Archive `synthetic_photometry_gspc` contains JKC, SDSS, and HST ACS/WFC only; Pan-STARRS1 `grizy` and DES `grizY` are distributed separately with the GSPC paper.
- **GSPC standards contamination (`#SynthPhotPossibleContamination`)**: The `synthetic_photometry_gspc` standards were selected using preliminary variability/multiplicity flags; recheck final DR4 variability and NSS tables for high-precision standards.

### RVS & Non-Single Stars (NSS)
- **`has_epoch_rv` over-flagging (`#SpectroscopyFieldHasEpochRV`)**: `all_source_flags.has_epoch_rv` is `True` for 296,460,293 sources including empty payloads (only **40,528,415** have valid epoch RVs). ESA recommends `all_source_rvs.external_apparent_grvs < 14`, and always check finite RV and per-transit `rv_invalid_reason == 0`.
- **`non_single_star` bit omissions (`#FlagNSSmissescertainBinarySolutionTypes`)**: `all_source_flags.non_single_star` can omit bit 1 (0-based) for `EclipsingSpectroSB1/SB2` and `PulsationScanAngleK1/K12`, and omits the astrometric bit for ~619 `OrbitalAlternativeMultiple` sources; query NSS tables directly by `solution_type`.
- **LIA vs. final NSS exclusions (`#NSSSpuriousSrcRVStwobodyorbit`)**: Match `rvs_two_body_orbit` to final `Orbital`/`AstroSpectroSB1` in `nss_two_body_orbit` requiring $|P_{\rm LIA}-P_{\rm NSS}| < 3\sigma_P$ and $|e_{\rm LIA}-e_{\rm NSS}| < 3\sigma_e$. ESA exclusion list flags 111,363 rows (51,717 missing + 59,646 discrepant); 527,603 of 638,966 pass.
- **Always-zero / always-null NSS columns (`#NullValuesNSS`)**: `nss_resolved_pair.astrometric_n_obs_al_secondary` and `astrometric_n_good_obs_al_secondary` are always `0` (live TAP also returns `0` for `flags`); `nss_two_body_orbit.{ref_flux_g,g_rank,rp_rank}` are always `NULL`.
- **Supplementary NSS coverage (`#MissingNSSBright`)**: The rerun tables (`nss_acceleration_astro_supp`, `nss_masses_supp`, `nss_multiple_orbits_supp`, `nss_resolved_pair_supp`, `nss_two_body_orbit_supp`) lack flags in `all_source_flags.non_single_star` and rows in `nss_epoch_flags`. `nss_resolved_pair_supp` misses 274 pairs with primary `G < 7` and contains 5,666 revised solutions at `10 <= G <= 13`.
- **Missing DA/DJ epoch flags (`#NSSMissingEpochFlags`)**: `nss_epoch_flags` omits observations for `DiverseAcceleration` (471,765 pairs) and `DiverseJerk` (473,758 pairs) in `nss_resolved_pair`.
- **EclipsingSpectroSBx exclusions & swaps (`#NSSEclipsingSpectroSBxExcludedSrcs`, `#NSSEclipsingSpectroSBxComponentSwap`)**: For `nss_two_body_orbit` EclipsingSpectroSBx solutions, exclude the 560 ESA-listed solutions (F2 used rescaled RV errors); swap component labels per the separate 686-ID ESA list when visualizing.

### Solar System & Variability
- **SSO phase angle unit (`#PhaseAngleSSOradians`)**: `sso_observation.phase_angle` is in **radians** (despite `deg` in heading and live TAP); multiply by $180/\pi$ for degrees.
- **(433) Eros duplicate (`#Asteroid433Erosduplicated`)**: Two `sso_source` rows under `source_id = -4284962966`; keep `n_observations = 329`.
- **Null/inconsistent variability fields (`#NullOrInconsistentValuesVariTables`)**: In `vari_cepheid` & `vari_rrlyrae`, BP/RP reference times and `fund_freq2*` are always `NULL`, and several GRVS/RV harmonic fields duplicate each other; `vari_long_period_variable.model_phot_multiband_info` is always `NULL`. Treat `0` uncertainties (microlensing, eclipse durations, pulsator means/epochs, rotation periods) and `NaN`/0/negative cycle-period errors as unavailable; check `0` `vari_summary` mean times and cross-band Stetson bias when bands end at different epochs.
- **Kepler footprint overdensity (`#OverdensityKeplerSurvey`)**: `vari_rotation_modulation` deliberately included known Kepler rotators; account for targeted selection in spatial statistics.
- **Scan-angle artefacts (`#VariabilityScanAngleDependencies`)**: Among 252.3M variable sources (≥10 FoV transits, GVD prob > 0.5), 16.2% show excess near scanning-law periods (30% for FAP < 1%); inspect `spurious_signal` diagnostics even for formally significant periods.

### Apsis & Performance Verification (PV) Catalogues
- **Wrong `ap_hot` adoption in `gaia_source` (`#IncorrectAPsinGS`)**: 71,213 sources with `gaia_source.ap_origin = 'ap_hot'` and `ap_hot.flags_esphs <> '0'` wrongly adopted ESP-HS; recover `gaia_source.{teff,logg,mh,ag,ebpminrp}` from `ap_xp.*_gspphot` (replace ESA's `user_dr4rc3` prefix in the notice query with `gaiadr4`).
- **Missing ESP-ELS targets (`#APMissingESPELS`)**: For `ap_emission`, join ESA's 77,437-row supplement on `source_id` (includes 3,035 emission-line candidates and 28 high-confidence carbon stars).
- **Zeroed UCD Hα epoch EW (`#APValuesHalpha`)**: `ap_xp_epoch.ew_espucd_halpha*` are zeroed in archive; restore from ESA's 355,690-row epoch supplement (timestamps also in OBMT ns).
- **Orphan calibrated abundances (`#APabundanceNoRaw`)**: `ap_chem.*_calib` / `ap_rvs.*_calib` can stay populated when raw abundances are `NULL`; require raw column `IS NOT NULL`.
- **Apsis epoch timestamps (`#APIncorrectTimeStamps`)**: `ap_xp_epoch.observation_time` and `ap_rvs_epoch.observation_time` store **OBMT ns** (despite `d` in heading/TAP). Approximate TCB days since JD 2455197.5 via $(2457023.75 - 2455197.5) + (\mathrm{OBMT}/2.16\times 10^{13} - 1717.6256)/4$ (few-minute accuracy), or match `(source_id, transit_id)` in XP/RVS DataLink spectra for barycentric times.
- **GBMS missing DR3 sentinel (`#PVPgbms_negativevalues`)**: Map `gbms.dr3_source_id = -9223372036854775808` to `NULL` before cross-release joins.
- **LMC/SMC velocity & abundance defects (`#PVPlmc_smc_incorrect_missing_values`)**: In `lmc_smc_members`, `vx_prime_vlos` is wrong, `vz_prime_vlos` is absent, and `h_alpha`/`alphafe`/`cafe`/`mgfe`/`nafe` (plus bounds) are unavailable; recompute velocity components.

## 2. Published Doc vs. Live TAP, Paper & Code Conflicts

| Table / Column | Release 1.0 Doc / TAP | Live Data / Paper / Code Discrepancy | Source |
|---|---|---|---|
| `gaia_source.tentative_parallax_bias` | §25.1.1 defines subtraction in mas. | When `astrometry_origin = 'gaia_source_environment'`, the bias may be NULL even with a finite parallax (e.g. `source_id = 2206783578561749888`). Never coalesce to zero. See the science skill's astrometry §2 for the SEAPipe recommendation. | TAP 2026-12-19, [Catalogue validation](https://arxiv.org/abs/2612.02792) §6.1 Fig. 24 |
| `gaia_source.mh`, `gaia_source.ap_origin` | §25.1.1 prose describes iron/H, TAP UCD is `phys.abund.Z`. Both `ap_xp.mh_gspphot` and `ap_xp.feh_gspphot` have UCD `phys.abund.Fe` despite distinct definitions. | TAP examples match XP [M/H], raw RVS [M/H] and ESP-HS synthetic scaling respectively. Select the explicit module field for [Fe/H]. | §§25.4.5–6, 25.4.8, [tested query](stellar_spectroscopy.md#metallicity-provenance) |
| `ap_rvs.flags_gspspec_ann` | Paper MQ shorthand $\ne 9$ vs TAP `char(*)` with 12 positions in the release definition. | Decode the ANN chain separately. A numeric comparison fails and comparing to the single string `'9'` admits multi-character flags containing 9. | §25.4.6, `#22` App. E, live TAP |
| `ap_rvs.flags_gspspec`, `ap_rvs_epoch.flags_gspspec` | Merged doc lists 1–58 (`13`=`validVbroad`); epoch doc still lists 1–39 (`13`=`KMgiantPar`) | Live TAP samples return **59** chars (merged) and **60** chars (epoch; trailing char `0,1,3,4`). Preserve raw strings. [CU8 decoder](https://github.com/gaia-dpac-cu8/gaia-dr4-notebooks/blob/2919f7c423/notebooks/CU8-Notebooks-GSPSpec.ipynb) names merged positions 13/15/16 `validVsini/Kflag/calibFlag` vs §25.4.6 `validVbroad/Mflag/loggCalibFlag`. Follow §25 for meanings. Output names correctly order upper-limit then uncertainty despite reversed comments. The decoder treats extra positions as unused and does not decode epoch flags. | §25.4.6–7, `#22`, live TAP |
| `ap_xp.flags_espels_halpha` | §25.4.8 | Identically `'0'` in DR4; unusable for filtering. | `#26` §3.1 |
| `vari_flaring_star.reference_model` | §25.19.8 (`0`=segmented mean, `1`=sinusoidal) | **Opposite** in `#18` §3.6 and authors' GitHub plotting code (`0`=sinusoidal, `1`=segmented mean; RC3 example). Verify on epoch light curves. | §25.19.8, `#18`, author repo |
| `vari_agn.pair_slope_trend` | §25.19.1 (`increasing − decreasing` mag slopes) | **Opposite sign** in `#23` App. B.10. Live DataLink test returned HTTP 500; preserve provenance and test on monotonic epoch curve. | §25.19.1, `#23` |
| `vari_agn.{beyond1std,linear_trend,max_slope}` | §25.19.1 (`percentage`; `mag`) | `#23` App. B defines `beyond1std` in `0–1` and slopes per unit time; verify scaling/units on epochs. | §25.19.1, `#23` |
| `vari_summary.abbe_mag_g_fov` | §25.19.18 Eq. (25.61) | `#23` §2.4 v1 omits the square in $2\sum(G_i-\bar{G})^2$; use official Eq. (25.61). | `#23` §2.4 |
| `all_source_rvs.rv_uwe_robust` | Heading & TAP unit `km/s` | Formula divides velocity residuals by velocity errors → **dimensionless**. | §25.2.5, `#6` |
| `rvs_two_body_orbit.semi_amplitude_primary` | Heading still mentions centre-of-mass | Prose and paper confirm primary RV semi-amplitude $K_1$. | §25.18.6, `#9` |
| `all_source_rvs.rv_invalid_reason` | §25.2.5: excessive uncertainty = **bit 8**; ~6,000 method-5 sources have valid RV with `vbroad` bit 0 set (~600 bright mis-set bit 1) | Mixed SB1/SB2 (`0 < fraction_double_lined < 1`) can miss bits 1/62; inspect source & epoch masks together. | §25.2.5, `#5` |
| `rvs_epoch_parameters_single.rv_invalid_reason` | §25.18.2: excessive uncertainty = **bit 6** (`>1000` km/s in doc vs `>=1000` in `#5`) | Mixed SB1/SB2 can miss bits 1/62; inspect alongside `all_source_rvs.rv_invalid_reason`. | §25.18.2, `#5` |
| `nss_two_body_orbit.flags`, `nss_multiple_orbits.flags` | Bit 40 `INFINITE_VARIANCE_REPLACEMENT` | Replaces $\pm\infty$ variances with $\pm 10^{20}$ on `OrbitalAlternative` models → errors $\sim 10^{10}$ (19 sources propagate to `gaia_source`). | §25.10.6/12, §19.7.1 |
| `gaia_source.unreliable_astrometry` | §25.1.1 vs `all_source_astrometry` | Differs on 92,554 sources (88,239 main-only, 4,315 core-only) due to adopted G-mag differences. | §18.4.2 |
| `all_source_match` (crowded fields) | §25.2.3 | Nominal–CF bug caused 1,270 wrong matches (>120 mas) and 2,388 missed pairs. | §18.3.3, `#27` |
| `bright_source_epoch_astrometry` (α Crucis) | §25.6.2 | VO sync epochs under α Cru **B**'s dedicated `source_id` belong to component **A**. | `#11` §7.1 |
| `qso_candidates.host_galaxy_flag` | Release 1.0 enum **`0–4`** (`4` = no AF/SM extension, unanalyzed; `2` and `3` are distinct non-detection outcomes) | D/0 listed `0–3`; `#2` App. A.1 queries use DR3 enums (`5`, `<6`) and call `qso_morphology_input_list.catalogue_id=2` ICRF2 (actually Assef R90). | §25.9.10–11, `#2` |
| `galaxy_candidates.intensity_sersic` | `e-/(pix*s)` (pixel 14.733 mas) | `#2` Table 1 abbreviates unit as `e-/s`; keep pixel normalization. | §25.9.1, `#2` |
| `vari_classifier_result` (SYST) & `vari_cepheid` | §25.19.4, §25.19.2 | Symbiotic star WRAY 15-1180 (`5852529218799852288`) omitted from SYST; `#7` flags 854 `UNCERTAIN` and 30 `REJECTED` Cepheids. | `#16` §3.1, `#7` §4.3 |
| `rvs_epoch_parameters_double.is_reordered` | §25.18.1 | Relative to pure SB2; `EclipsingSpectroSB2` (primary = brighter) may still need a global swap. | `#25` §2.2 |
| `rv_constrained_single_systems.t_periastron*`, `rv_constrained_multiple_systems.t_periastron*`, `rv_combined_orbital_solutions.t_periastron*` | Header `Julian Date (day)` / TAP unit `d`; fitted angles in `rad` | Prose defines `t_periastron*` as days **relative to `gaia_source.ref_epoch`** in `[-P/2, +P/2]` (unlike `t0_rv*`, which are literature RV epochs); compare against `nss_two_body_orbit` (`deg` angles, relative `t_periastron`) with explicit unit/zero-point conversion. | §25.11.17–19, `DPACP-292` |
| `rv_constrained_multiple_systems.m3_lower` | Short label `"Mass of first companion assuming zero flux"` | Full description defines `m3_lower` as the **third component (second companion)** in `Jupiter Mass`. Also distinguish `rv_constrained_single_systems.m2_lower` / `rv_constrained_multiple_systems.m2_lower` (`Jupiter Mass`, zero flux) from `nss_masses.m2_lower` / `nss_masses_supp.m2_lower` (`Solar Mass`, 16th percentile). | §25.11.18, §25.10.4–5 |
| `gaia_exoplanet_candidates.origin` | Release 1.0 prose prints `p_dark > 0.f` for `PDark` | Malformed threshold string in doc text; filter on the published `PDark` tag rather than parsing a numeric cutoff from prose. | §25.11.5 |

## 3. Release 1.0 vs. Draft D/0 Structural Changes

- **24 Draft D/0 tables removed** (all external cross-match tables): `catwise2020`, `hipparcos2`, `tycho2tdsc_merge` (`_best_neighbour`, `_neighbourhood`); `gaia_eso_survey`, `panstarrs1`, `ravedr6`, `sdssdr13`, `skymapperdr2`, `tmass_psc_xsc` (`_best_neighbour`, `_join`, `_neighbourhood`). Bridge via `dr3_neighbourhood` (`probable_match`) to DR3 `*_best_neighbour` per §20.
- **24 tables added and now indexed in `schema_index.json`**:
  - **5 NSS rerun tables (§25.10)**: `nss_acceleration_astro_supp`, `nss_masses_supp`, `nss_multiple_orbits_supp`, `nss_resolved_pair_supp`, `nss_two_body_orbit_supp`.
  - **19 Performance Verification tables (§25.11)**: `asteroid_family_proper_elements`, `astrometric_satellite_detections`, `astrometric_satellite_phys_model`, `bh_two_body_orbit`, `gaia_exoplanet_candidates`, `gbms`, `gbms_multiples`, `gbms_selection_function`, `lmc_smc_members`, `m31_m33_members`, `nearest_stars_dynamics`, `nss_orbital_alternative_validation_criteria_k1_a0`, `nss_orbital_alternative_validation_criteria_k1_a23`, `nss_orbital_alternative_validation_criteria_k2_a0`, `onboard_sso_af_detection`, `resolved_pair_orbit`, `rv_combined_orbital_solutions`, `rv_constrained_multiple_systems`, `rv_constrained_single_systems`.
  - **Pre-corrected parallax PV tables** (do **not** subtract `tentative_parallax_bias` again): `nearest_stars_dynamics` (3 rows/source: `lin`, `acc`, `jrk`) and `resolved_pair_orbit`.

## 4. Known Paper Prose Typos vs. Verified Release 1.0 Names

| Paper Spelling (not in archive) | Verified Release 1.0 Name | Source |
|---|---|---|
| `onboard_detections_af_xp`, `epoch_astrometry.calc_pos_ac` | `onboard_detection_af_xp`, `epoch_astrometry.calculated_pos_ac` | `#3` |
| `all_source_photometry.raw_g_mean_mag_all` | `all_source_photometry.raw_g_mean_mag` (cf. `all_source_astrometry.raw_g_mean_mag`) | `#1, #3` |
| `all_source_rvs.rv_nb_combined_transits` | `all_source_rvs.rv_nb_transits` (`rv_nb_combined_transits` is in `rvs_two_body_orbit`) | `#4` |
| `gaia_source_rvs.rv_stat_nb_transits_robust`, `grvs_amplitude_robust` | `all_source_rvs.rv_nb_stat_transits_robust`, `all_source_rvs.grvs_mag_amplitude_robust` | `#6` |
| `acceleration_astro` | `nss_acceleration_astro` | `#10` |
| `ap_emission.classlabel_espels_flag`, `ap_xp.ew_espels_halpha_flag` | `ap_emission.flags_espels_classlabel`, `ap_xp.flags_espels_halpha` | `#17, #26` |
| `ap_hot.processmode_espels`, `ap_xp.spectraltype_espels_{flags,processingmode}` | `ap_hot.processmode_esphs`, `ap_xp.flags_espels_spectraltype`, `ap_xp.spectraltype_espels_processmode` | `#17` |
| `ap_xp_epoch.{ew_halpha,teff}[_uncertainty]` | `ap_xp_epoch.{ew_espucd_halpha,teff_espucd}[_uncertainty]` | `#17` |
| `galaxy_candidates.flag_sersic` | `galaxy_candidates.flags_sersic` | `#2` |
| `vari_cepheid.{p_f,uniformity_index_rvs,orbital_period,orbital_eccentricity,type2_best_classification}` (`W_WVIR`) | `vari_cepheid.{pf,uniformity_index_rv,source_orbital_period,orbit_eccentricity,type2_best_sub_classification}` (`W_VIR`) | `#7` |
| `spurious_signals`, `vari_flaring_stars`, `flare_g_amplitude`, `segments_color_mag_*` | `spurious_signal`, `vari_flaring_star.flares_g_amplitude`, `segments_colour_mag_*` | `#15, #18` |
| `spurious_signal.phot_g_nobs_common_xp`, `vari_gvd_classifier_feature.spearman_ipd_g` | `spurious_signal.phot_g_n_obs_common_xp`, `vari_gvd_classifier_feature.spearman_g_ipd` | `#19, #20` |
| `multiple_orbits_supp`, `nss_resolved_pairs`, `resolved_pair[_supp]` | `nss_multiple_orbits_supp`, `nss_resolved_pair`, `nss_resolved_pair_supp` | `DPACP-292` (IPAC manuscript) |
| `flux_ratio_upper`, `Gaia_source` | `nss_masses.fluxratio_upper`, `gaia_source` | `DPACP-292` (IPAC manuscript) |
