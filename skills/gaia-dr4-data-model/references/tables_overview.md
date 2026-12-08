# Gaia DR4 Release 1.0 Tables and Products Overview

Covers all 141 products in **Gaia DR4 Documentation release 1.0** (§25.1–25.19: 120 TAP tables with 5,459 fields verified against live `TAP_SCHEMA.columns`, plus 21 DataLink products with 494 fields verified against release 1.0 definitions = 5,953 fields total). Use `scripts/query_schema.py` for exact release 1.0 URLs, field anchors, TAP metadata.

`gaia_source.source_id` identifies a source within DR4 (§25.1.1). `solution_id` records processing provenance. See [datalink.md](datalink.md) for DataLink retrieval, VOParquet bulk download, and SFTP access, and [release_errata.md](release_errata.md) for all 35 ESA Known Issues.

## 1. Main Source Catalogue

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `gaia_source` | TAP | §25.1.1 | Source | `source_id` | Consolidated high-quality astrometry, photometry, and other source results |
| `spurious_signal` | TAP | §25.1.2 | Source | `source_id` | Scan-angle-dependent spurious signal statistics and models |

## 2. All-Source Catalogue

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `all_source_astrometry` | TAP | §25.2.1 | Source | `source_id` | Main astrometric pipeline parameters and fallback solutions |
| `all_source_flags` | TAP | §25.2.2 | Source | `source_id` | Source-level product availability and catalogue membership flags |
| `all_source_match` | TAP | §25.2.3 | Cross-pipeline candidate match | `source_id`, `sea_source_id`, `cf_source_id` | Matches between main sources and SEA or crowded-field sources |
| `all_source_photometry` | TAP | §25.2.4 | Source | `source_id` | PhotPipe G, BP, and RP photometry |
| `all_source_rvs` | TAP | §25.2.5 | Source | `source_id` | RVS radial velocity, line broadening, magnitude, and validity |
| `crowded_field_source_environment_match` | TAP | §25.2.6 | SEA/CF candidate match | `sea_source_id`, `cf_source_id` | Candidate matches between crowded-field and source-environment pipelines |

## 3. Epoch Astrometry

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `epoch_astrometry` | DataLink | §25.3.1 | Source × transit | `source_id`, `transit_id` | Main-pipeline epoch astrometry |
| `epoch_image` | DataLink | §25.3.2 | Source × transit | `source_id`, `transit_id` | Calibrated SM/AF image samples, projections, and flags |

## 4. Astrophysical Parameters

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `ap_chem` | TAP | §25.4.1 | Source | `source_id` | GSP-Spec chemical abundances from mean RVS spectra |
| `ap_class` | TAP | §25.4.2 | Source | `source_id` | DSC, OA, and UCA classification results |
| `ap_class_ir` | TAP | §25.4.3 | Source | `source_id` | DSC classification combining external IR photometry |
| `ap_emission` | TAP | §25.4.4 | Source | `source_id` | Emission-line, stellar activity, and accretion parameters |
| `ap_hot` | TAP | §25.4.5 | Source | `source_id` | ESP-HS hot-star parameters |
| `ap_rvs` | TAP | §25.4.6 | Source | `source_id` | GSP-Spec and FLAME parameters from mean RVS spectra |
| `ap_rvs_epoch` | TAP | §25.4.7 | Source × transit | `source_id`, `transit_id` | Epoch RVS parameters for RR Lyrae and Cepheids |
| `ap_xp` | TAP | §25.4.8 | Source | `source_id` | Stellar parameters derived from mean XP spectra |
| `ap_xp_epoch` | TAP | §25.4.9 | Source × transit | `source_id`, `transit_id` | Epoch RP parameters for ultracool dwarfs |
| `ap_xp_supp` | TAP | §25.4.10 | Source | `source_id` | Supplementary GSP-Phot results across stellar libraries |
| `interstellar_medium_params` | TAP | §25.4.11 | 3D spatial bin | `healpix`, `lc`, `bc`, `dc` | Diffuse interstellar band parameters from stacked RVS spectra |
| `interstellar_medium_spectra` | TAP | §25.4.12 | 3D spatial bin × wavelength | `healpix`, `lc`, `bc`, `dc`, `lambda` | Stacked ISM RVS spectra |
| `mcmc_samples_gsp_phot` | DataLink | §25.4.13 | Source (posterior sample arrays) | `source_id` | GSP-Phot posterior MCMC samples |
| `oa_neuron_information` | TAP | §25.4.14 | SOM neuron | `som_id`, `neuron_id` | OA outlier self-organizing map neuron metadata |
| `oa_neuron_xp_spectra` | TAP | §25.4.15 | Neuron × wavelength | `som_id`, `neuron_id` | OA neuron prototype and template XP spectra |
| `total_galactic_extinction_map` | TAP | §25.4.16 | HEALPix cell | `healpix_level`, `healpix_id` | Multi-level HEALPix total Galactic extinction map |
| `total_galactic_extinction_map_opt` | TAP | §25.4.17 | Optimized HEALPix cell | `optimum_hpx_level`, `healpix_id` | Optimally sampled total Galactic extinction map |
| `training_sources_dsc` | TAP | §25.4.18 | Source | `source_id` | DSC training sources and classes |
| `training_sources_uca_oa` | TAP | §25.4.19 | Source | `source_id` | UCA training and OA template reference sources |
| `uca_neuron_information` | TAP | §25.4.20 | SOM neuron | `som_id`, `neuron_id` | UCA self-organizing map neuron metadata |
| `uca_neuron_xp_spectra` | TAP | §25.4.21 | Neuron × wavelength | `som_id`, `neuron_id` | UCA neuron prototype XP spectra |

## 5. Auxiliary Observations and Telemetry

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `bam_observation` | TAP | §25.5.1 | BAM detection | `bam_id`, `acq_time` | Basic-Angle Monitor interference patterns and timing |
| `commanded_scan_law` | TAP | §25.5.2 | Commanded scan epoch | `jd_time`, `obmt_time` | Commanded scanning geometry for both fields of view |
| `gaia_gap` | TAP | §25.5.3 | Excluded time interval | `start_time`, `end_time`, `processing_module` | Observation intervals excluded by processing pipelines |
| `gbot_observation` | TAP | §25.5.4 | Ground observation | `obs_time_jd`, `observatory_code`, `instrument` | Ground-based observations for spacecraft orbit reconstruction |
| `onboard_detection_af_xp` | TAP | §25.5.5 | Onboard detection | `transit_id` | Onboard AF/XP detection log |
| `onboard_detection_rvs` | TAP | §25.5.6 | Onboard observation | `transit_id` | Onboard RVS observation log |

## 6. Bright Stars

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `bright_source_astrometry` | TAP | §25.6.1 | Bright source | `source_id`, `matched_source_id` | Dedicated special-mode astrometry for very bright stars |
| `bright_source_epoch_astrometry` | DataLink | §25.6.2 | Source × transit | `source_id`, `transit_id` | Epoch astrometry for very bright stars |

## 7. Cross-Matches (§25.7)

DR4 release 1.0 ships **only `dr3_neighbourhood`** (the 24 external-catalogue cross-match tables from Draft D/0 were dropped; bridge via `dr3_neighbourhood.probable_match` to DR3 `*_best_neighbour` per §20).

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `dr3_neighbourhood` | TAP | §25.7.1 | Cross-release candidate match | `source_id`, `dr3_source_id` | E/DR3 to DR4 candidate counterparts |

## 8. Crowded Fields

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `crowded_field_coverage_map` | TAP | §25.8.1 | Region × HEALPix cell | `region_name`, `healpix_level`, `healpix_id` | Crowded-field image coverage and scan counts |
| `crowded_field_epoch_astrometry` | DataLink | §25.8.2 | CF source × transit | `source_id`, `transit_id` | Crowded-field epoch astrometry |
| `crowded_field_epoch_photometry` | DataLink | §25.8.3 | CF source × transit | `source_id`, `transit_id` | Crowded-field SM G-band light curves |
| `crowded_field_image` | DataLink | §25.8.4 | Image | `image_id`, `region_name` | Calibrated crowded-field images |
| `crowded_field_image_summary` | TAP | §25.8.5 | Image | `image_id`, `region_name` | Crowded-field image metadata and footprints |
| `crowded_field_source` | TAP | §25.8.6 | CF source | `source_id`, `region_name` | Dedicated crowded-field image pipeline source catalogue |

## 9. Extragalactic and Gravitational Lenses

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `galaxy_candidates` | TAP | §25.9.1 | Source | `source_id` | Galaxy candidate classifications, morphology, and attributes |
| `galaxy_morphology_input_list` | TAP | §25.9.2 | Source | `source_id` | Input sources for galaxy morphology analysis |
| `grav_lens_combination` | TAP | §25.9.3 | Lens system × combination | `lens_source_id` | Candidate component combinations for lensed multiplets |
| `grav_lens_component` | TAP | §25.9.4 | Lens component | `lens_source_id`, `source_id`, `component_id` | Individual components of gravitational lens candidates |
| `grav_lens_input_list` | TAP | §25.9.5 | Source × input catalogue | `source_id`, `catalogue_id` | Input-catalogue links for gravitational lens selection |
| `grav_lens_observation` | TAP | §25.9.6 | Lens component observation | `lens_source_id`, `source_id`, `transit_id`, `component_id`, `observation_id` | Individual observations assigned to lens components |
| `grav_lens_outlier` | TAP | §25.9.7 | Unassigned lens observation | `lens_source_id`, `transit_id`, `outlier_id` | Observations excluded from lens component assignment |
| `grav_lens_redshift` | TAP | §25.9.8 | Input source or lens component | `source_id` | Redshifts for lens-related QSOs and galaxies |
| `grav_lens_xp_mean_spectrum` | DataLink | §25.9.9 | Lens component | `source_id` | Continuous mean XP spectra for lens components |
| `qso_candidates` | TAP | §25.9.10 | Source | `source_id` | QSO candidates and reference-frame inputs |
| `qso_morphology_input_list` | TAP | §25.9.11 | Source × input catalogue | `source_id`, `catalogue_id` | Input-catalogue links for QSO morphology analysis |

## 10. Non-Single Stars (§25.10)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `nss_acceleration_astro` | TAP | §25.10.1 | Source × solution type | `source_id`, `solution_type` | Astrometric acceleration models for nonlinear proper motion |
| `nss_acceleration_astro_supp` | TAP | §25.10.2 | Source × solution type | `source_id`, `solution_type` | Supplementary rerun of `nss_acceleration_astro` (same schema) |
| `nss_epoch_flags` | DataLink | §25.10.3 | Source × transit × solution type | `source_id`, `transit_id`, `solution_type`, `source_id_secondary` | Epoch observation-use flags from NSS processing |
| `nss_masses` | TAP | §25.10.4 | Source × mass estimate | `source_id`, `combination_method` | Masses and constraints derived from NSS orbits |
| `nss_masses_supp` | TAP | §25.10.5 | Source × mass estimate | `source_id`, `combination_method` | Supplementary rerun of `nss_masses` (same schema) |
| `nss_multiple_orbits` | TAP | §25.10.6 | Source × model solution | `source_id`, `solution_type`, `subtype` | Multi-body orbital models |
| `nss_multiple_orbits_supp` | TAP | §25.10.7 | Source × model solution | `source_id`, `solution_type`, `subtype` | Supplementary rerun of `nss_multiple_orbits` (same schema) |
| `nss_multiplicity` | TAP | §25.10.8 | Source (adjacency list) | `source_id` | Resolved binary pairs associated with a source |
| `nss_non_linear_spectro` | TAP | §25.10.9 | Source × model solution | `source_id`, `solution_type`, `subtype` | Spectroscopic binary models with velocity trends |
| `nss_resolved_pair` | TAP | §25.10.10 | Source pair × model solution | `source_id`, `source_id_secondary`, `solution_type` | Physically bound resolved-pair models |
| `nss_resolved_pair_supp` | TAP | §25.10.11 | Source pair × model solution | `source_id`, `source_id_secondary`, `solution_type` | Supplementary rerun of `nss_resolved_pair` (same schema) |
| `nss_two_body_orbit` | TAP | §25.10.12 | Source × model solution | `source_id`, `solution_type`, `subtype` | Astrometric, spectroscopic, eclipsing, and combined two-body orbits |
| `nss_two_body_orbit_supp` | TAP | §25.10.13 | Source × model solution | `source_id`, `solution_type`, `subtype` | Supplementary rerun of `nss_two_body_orbit` (same schema) |
| `nss_vim_fl` | TAP | §25.10.14 | Source × solution type | `source_id`, `solution_type` | Variability-induced mover models |
| `optical_pair` | TAP | §25.10.15 | Source pair | `source_id`, `source_id_secondary` | Resolved pairs best modeled as chance line-of-sight alignments |

## 11. Performance Verification Catalogues (§25.11)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `asteroid_family_proper_elements` | TAP | §25.11.1 | SSO | `source_id`, `number_mp` | Proper orbital elements for asteroid dynamical families |
| `astrometric_satellite_detections` | TAP | §25.11.2 | SSO × candidate | `source_id`, `number_mp` | Astrometric binary asteroid satellite detections |
| `astrometric_satellite_phys_model` | TAP | §25.11.3 | SSO × model | `source_id`, `number_mp` | Physical models for astrometric asteroid satellites |
| `bh_two_body_orbit` | TAP | §25.11.4 | Source × orbit | `source_id` | Dormant black-hole and compact-companion binary orbits |
| `gaia_exoplanet_candidates` | TAP | §25.11.5 | Source × candidate | `source_id`, `gaia_candidate_id` | Multi-channel Gaia DR4 exoplanet candidates (retains historical/multi-origin entries and flagged FPs in `comments`) |
| `gbms` | TAP | §25.11.6 | Source | `source_id` | Gaia Bottom of the Main Sequence catalogue |
| `gbms_multiples` | TAP | §25.11.7 | Pair / system | `source_id1`, `source_id2`, `group_id` | Multiplicity links for GBMS stars |
| `gbms_selection_function` | TAP | §25.11.8 | Selection bin | bin keys | Selection function for the GBMS sample |
| `lmc_smc_members` | TAP | §25.11.9 | Source | `source_id` | Magellanic Clouds member catalogue |
| `m31_m33_members` | TAP | §25.11.10 | Source | `source_id` | M31 and M33 member catalogue |
| `nearest_stars_dynamics` | TAP | §25.11.11 | Source × `model_type` | `source_id`, `model_type` | Nearest-star 3-model (`lin`/`acc`/`jrk`) dynamics (pre-corrected parallax) |
| `nss_orbital_alternative_validation_criteria_k1_a0` | TAP | §25.11.12 | Source × solution | `solution_origin`, `source_id`, `solution_type` | Alternative validation criteria (k1, a0) for NSS orbits |
| `nss_orbital_alternative_validation_criteria_k1_a23` | TAP | §25.11.13 | Source × solution | `solution_origin`, `source_id`, `solution_type` | Alternative validation criteria (k1, a23) for NSS orbits |
| `nss_orbital_alternative_validation_criteria_k2_a0` | TAP | §25.11.14 | Source × solution | `solution_origin`, `source_id`, `solution_type` | Alternative validation criteria (k2, a0) for NSS orbits |
| `onboard_sso_af_detection` | TAP | §25.11.15 | SSO detection | `transit_id` | Onboard SSO AF detections (preliminary attitude) |
| `resolved_pair_orbit` | TAP | §25.11.16 | Resolved pair | `source_id`, `source_id_secondary` | Resolved-pair orbital solutions (pre-corrected parallax) |
| `rv_combined_orbital_solutions` | TAP | §25.11.17 | Source × solution | `source_id`, `solution_type` | Combined Gaia epoch astrometry + external RV orbital solutions (`rad` angles, relative `t_periastron*`) |
| `rv_constrained_multiple_systems` | TAP | §25.11.18 | Source × model | `source_id`, `solution_type` | External-RV-constrained multi-planet models (retains double-Keplerian plus distinct best model; `rad` angles) |
| `rv_constrained_single_systems` | TAP | §25.11.19 | Source × model | `source_id`, `solution_type` | External-RV-constrained single-companion models (may include best model + simpler baseline; `rad` angles) |

## 12. Photometry (§25.12)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `epoch_photometry` | DataLink | §25.12.1 | Source × transit | `source_id`, `transit_id` | Epoch FoV photometry in G, BP, and RP |
| `epoch_photometry_ccd` | DataLink | §25.12.2 | Source × transit (CCD arrays) | `source_id`, `transit_id` | Per-CCD G-band photometry in SM and AF |
| `synthetic_photometry_gspc` | TAP | §25.12.3 | Source | `source_id` | Synthetic photometry derived from mean BP/RP spectra |

## 13. Reference Frame (§25.13)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `frame_rotator_source` | TAP | §25.13.1 | Source | `source_id` | Sources used to fix reference-frame orientation and spin |
| `gaia_crf4` | TAP | §25.13.2 | Candidate source | `source_id`, `source_id_dr3` | Gaia-CRF4 membership and classes |
| `gaia_crf4_external_names` | TAP | §25.13.3 | Source × external catalogue | `source_id`, `catalogue_id`, `source_name_in_catalogue` | External catalogue names for Gaia-CRF4 sources |

## 14. Science Alerts (§25.14)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `alerts_mixedin_sourceids` | TAP | §25.14.1 | Alert source × mixed-in source | `alert_source_id`, `mixed_in_source_id` | Additional source IDs whose transits were mixed into a photometric alert |
| `science_alerts` | TAP | §25.14.2 | Photometric alert | `source_id`, `transit_id`, `name` | Photometric science alerts during the DR4 span |
| `sso_alerts` | TAP | §25.14.3 | SSO alert × transit | `alert_id`, `transit_id` | Transits linked to published Solar System object alerts |

## 15. Simulations (§25.15)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `gaia_source_simulation` | TAP | §25.15.1 | GOG simulated source | `source_id` | GOG simulated observations and uncertainties |
| `gum_galaxy` | TAP | §25.15.2 | GUMS simulated source | `source_id`, `source_extended_id` | GUMS simulated truth for unresolved galaxies |
| `gum_mw` | TAP | §25.15.3 | GUMS simulated source | `source_id`, `source_extended_id` | GUMS simulated truth for Milky Way stars |
| `gum_qso` | TAP | §25.15.4 | GUMS simulated source | `source_id`, `source_extended_id` | GUMS simulated truth for QSOs |
| `gum_sn` | TAP | §25.15.5 | GUMS simulated source | `source_id`, `source_extended_id` | GUMS simulated truth for supernovae |

## 16. Solar System (§25.16)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `sso_observation` | TAP | §25.16.1 | SSO × transit × CCD obs | `source_id`, `transit_id`, `observation_id` | Per-CCD Solar System object observations |
| `sso_reflectance_spectrum` | TAP | §25.16.2 | SSO spectrum (see §15.2) | `source_id`, `wavelength` | Mean asteroid BP/RP reflectance spectra |
| `sso_source` | TAP | §25.16.3 | Solar System object | `source_id`, `number_mp` | SSO identifiers, orbits, and physical properties |
| `sso_xp_epoch_spectrum` | DataLink | §25.16.4 | SSO × transit | `source_id`, `transit_id` | Epoch BP/RP spectra for Solar System objects |

## 17. Source Environment (§25.17)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `gaia_source_environment` | TAP | §25.17.1 | Environment component | `source_id`, `parent_source_id` | SEAPipe detections and measurements around central sources |
| `residual_image` | DataLink | §25.17.2 | Central-source residual image | `source_id` | Reconstructed image and mask with central source subtracted |

## 18. Spectroscopy (§25.18)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `rvs_epoch_parameters_double` | DataLink | §25.18.1 | Source × double-lined transit | `source_id`, `transit_id` | Double-lined transit RV, broadening, and RVS magnitude |
| `rvs_epoch_parameters_single` | DataLink | §25.18.2 | Source × single-lined transit | `source_id`, `transit_id` | Single-lined transit RV, broadening, and RVS magnitude |
| `rvs_epoch_spectrum` | DataLink | §25.18.3 | Source × transit | `source_id`, `transit_id` | Transit-combined RVS spectra |
| `rvs_mean_spectrum` | DataLink | §25.18.4 | Source | `source_id` | Mean sampled RVS spectra |
| `rvs_transit_description` | TAP | §25.18.5 | Source × transit (CCD arrays) | `source_id`, `transit_id` | Per-CCD RVS processing status and timing |
| `rvs_two_body_orbit` | TAP | §25.18.6 | Source × orbit solution | `source_id` | RVS line-integral analysis (LIA) binary orbit solutions |
| `xp_continuous_mean_spectrum` | DataLink | §25.18.7 | Source | `source_id` | Mean BP/RP spectra in basis-function representation |
| `xp_epoch_crowding` | DataLink | §25.18.8 | Source × transit | `source_id`, `transit_id` | Per-transit XP crowding and blending diagnostics |
| `xp_epoch_spectrum` | DataLink | §25.18.9 | Source × transit | `source_id`, `transit_id` | Epoch BP/RP spectra for non-SSO sources |
| `xp_summary` | TAP | §25.18.10 | Source | `source_id` | Sample selection and summary metrics for mean BP/RP spectra |

## 19. Variability (§25.19)

| Table or Product | Access | Section | Grain | Join / Locator Keys | Purpose |
|---|---|---|---|---|---|
| `vari_agn` | TAP | §25.19.1 | Source | `source_id` | AGN variability properties |
| `vari_cepheid` | TAP | §25.19.2 | Source | `source_id` | Cepheid periods and light-curve properties |
| `vari_classifier_feature` | TAP | §25.19.3 | Source | `source_id` | Environment and period-search features for supervised classifiers |
| `vari_classifier_result` | TAP | §25.19.4 | Variable × classifier | `source_id`, `classifier_name` | Supervised classification labels and probabilities |
| `vari_compact_companion` | TAP | §25.19.5 | Source | `source_id` | Photometric compact-companion candidates |
| `vari_eclipsing_binary` | TAP | §25.19.6 | Source | `source_id` | Eclipsing binary light-curve models |
| `vari_epoch_flags` | DataLink | §25.19.7 | Source × transit | `source_id`, `transit_id` | Observation-use flags from variability processing |
| `vari_flaring_star` | TAP | §25.19.8 | Source | `source_id` | Flaring star parameters and light-curve segments |
| `vari_gvd_classifier_feature` | TAP | §25.19.9 | Source | `source_id` | General Variability Detection classifier features |
| `vari_long_period_variable` | TAP | §25.19.10 | Source | `source_id` | Long-period variable properties |
| `vari_microlensing` | TAP | §25.19.11 | Source or microlensing event | `source_id` | Microlensing events and light-curve models |
| `vari_planetary_transit` | TAP | §25.19.12 | Candidate event | `source_id` | Planetary transit candidate events |
| `vari_pms_oscillator` | TAP | §25.19.13 | Source | `source_id` | Pre-main-sequence oscillator frequencies, amplitudes, and phases |
| `vari_rad_vel_statistics` | TAP | §25.19.14 | Source | `source_id` | Radial-velocity time-series statistics |
| `vari_rotation_modulation` | TAP | §25.19.15 | Source | `source_id` | Solar-like star rotational modulation |
| `vari_rrlyrae` | TAP | §25.19.16 | Source | `source_id` | RR Lyrae periods and light-curve properties |
| `vari_short_timescale` | TAP | §25.19.17 | Source | `source_id` | Short-timescale variability amplitudes and variograms |
| `vari_summary` | TAP | §25.19.18 | Source | `source_id` | Variability epoch statistics and subtype-table membership |
| `vari_unsupervised` | TAP | §25.19.19 | Variable × model | `source_id`, `model_name` | Unsupervised variability classification and clustering outputs |
| `vari_yso` | TAP | §25.19.20 | Source | `source_id` | Young stellar object variability properties |
