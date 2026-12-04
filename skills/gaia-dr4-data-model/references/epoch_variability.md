# Photometry, variability and science alerts

Source: Gaia DR4 Documentation release 1.0 (§5 Photometry, §15 Variability, §25.12/25.14/25.19 Data Model). For exact field definitions and anchors, use `scripts/query_schema.py`. For archive transport, VOParquet bulk, and retrieval types, see [DataLink products](datalink.md).

## Select the product

| Need | Product and access | Grain and scope | Release 1.0 |
| --- | --- | --- | --- |
| G/BP/RP light curve for an ordinary DR4 source | `epoch_photometry` · DataLink | FoV transit. G is transit-averaged. BP and RP are integrated CCD measurements where available. | §25.12.1 |
| G light curve at CCD cadence | `epoch_photometry_ccd` · DataLink | Transit payload with Sky Mapper (SM) quantities and arrays ordered AF1 to AF9 for the nine astrometric-field CCD slots. | §25.12.2 |
| G light curve from special crowded-field processing | `crowded_field_epoch_photometry` · DataLink | G from SM only, using the crowded-field source identifiers (note: `has_epoch_photometry` flag is erroneously `false` for all sources). | §§25.8.3, 25.8.6 |
| Synthetic magnitudes or fluxes in selected photometric systems | `synthetic_photometry_gspc` · TAP | Source-level photometry synthesized from mean BP/RP spectra. Sources and individual band entries are subject to availability and selection. | §25.12.3 |
| Which variability tables contain a source, and how many observations were used? | `vari_summary` · TAP | Source-level membership flags and time-series statistics computed using transits that passed variability selection. Undefined or unavailable statistics are NULL. | §25.19.18 |
| Which observations contributed to variability processing? | `vari_epoch_flags` · DataLink | Transit-level flags and CCD-use arrays. Combine with the corresponding epoch measurements. | §25.19.7 |
| Statistical summary of radial-velocity variability | `vari_rad_vel_statistics` · TAP | Source-level statistics using transits selected by `vari_epoch_flags.rv_used`. Individual RVs are available through the applicable RVS epoch-parameter DataLink product. | §§25.19.14, 25.18.1–25.18.2 |

## Time, quality and joins

- Select source IDs in TAP. For ordinary FoV or CCD photometry, use `all_source_flags.has_epoch_photometry` as the Boolean availability selector (covers G plus BP and/or RP when available). Retrieve the requested payload through DataLink and preserve integral identifiers. Use `source_id` for same-release source associations and `(source_id, transit_id)` to align compatible transit products locally. Check multiplicity before joining and split arrays into CCD elements only after matching the transit. `solution_id` records DPAC processing provenance (§25.2.2; §§25.12.1–25.12.2; §25.19.7).
- For FoV photometry, `g_obs_time`, `bp_obs_time` and `rp_obs_time` are separate barycentric Julian dates in TCB, expressed in days after subtracting 2,455,197.5. The time fields for SM and AF CCD photometry use that same convention. G/BP/RP flux is in electrons per second and `g_mag`, `bp_mag`, `rp_mag` are Vega magnitudes. BP/RP values may be missing or rejected. `g_n_obs` is the count of AF CCD observations contributing to transit-averaged G, in the range 0–9 (§§25.12.1–25.12.2).
- Distinguish acquisition and processing bit fields, such as `transit_acq_flags` and `transit_proc_flags`, from VariPipe selection. `vari_epoch_flags.g_ccd_used` and `vari_epoch_flags.g_rfov_ccd_used` are separate Boolean[10] arrays for CCD photometry and reconstructed G FoV photometry. The CCD selection array identifies SM first and AF1–AF9 next. `bp_used`, `rp_used`, `grvs_used` and `rv_used` are Boolean use indicators. Apply VariPipe selections when reproducing its statistics and document independent quality cuts when fitting a new light curve (§25.12.1; §25.19.7).

## Choose a variability table

All entries below are TAP tables. Associate source-level records with `source_id` within DR4 and check multiplicity independently. `vari_classifier_result` identifies classifiers by `classifier_name` and reports `classifier_best_class_name`, `classifier_best_class_prob` and `used_in_training`. Keep the classifier identity with the result. The training flag can affect score comparability (§25.19.4).

| Goal | Table | Release 1.0 |
| --- | --- | --- |
| Overall sample selection and variability statistics | `vari_summary` | §25.19.18 |
| Supervised classifications | `vari_classifier_result` | §25.19.4 |
| Environment and period-search features used by supervised classifiers | `vari_classifier_feature` | §25.19.3 |
| General Variability Detection features | `vari_gvd_classifier_feature` | §25.19.9 |
| Unsupervised classification and clustering features | `vari_unsupervised` | §25.19.19 |
| AGN variability | `vari_agn` | §25.19.1 |
| Cepheids and RR Lyrae | `vari_cepheid`, `vari_rrlyrae` | §§25.19.2, 25.19.16 |
| Compact companion candidates and eclipsing binaries | `vari_compact_companion`, `vari_eclipsing_binary` | §§25.19.5–25.19.6 |
| Flares and rotational modulation | `vari_flaring_star`, `vari_rotation_modulation` | §§25.19.8, 25.19.15 |
| Long-period variables and short-timescale sources | `vari_long_period_variable`, `vari_short_timescale` | §§25.19.10, 25.19.17 |
| Microlensing and planetary transit candidates | `vari_microlensing`, `vari_planetary_transit` | §§25.19.11–25.19.12 |
| Pre-main-sequence oscillators and young stellar objects | `vari_pms_oscillator`, `vari_yso` | §§25.19.13, 25.19.20 |
| Radial-velocity time-series statistics | `vari_rad_vel_statistics` | §25.19.14 |

For a source whose pulsation classification and light curve are in question, start with `vari_summary` to see membership and retained sampling, then use the applicable subtype table. For example, `vari_cepheid.pf` and `vari_rrlyrae.pf` describe a fundamental G-band pulsation period in days. Fetch G/BP/RP epochs to phase-fold with band-specific times and use `vari_epoch_flags` if reproducing VariPipe's selection. For a short-timescale signal, begin with `vari_short_timescale` and fetch `epoch_photometry_ccd`; its `amplitude_estimate` is the per-CCD G magnitude 95th percentile minus 5th percentile (§§25.12.1–25.12.2, 25.19.2, 25.19.7, 25.19.16–25.19.18).

## Science alerts

| Product | Use and association | Release 1.0 |
| --- | --- | --- |
| `science_alerts` · TAP | Photometric alerts triggered during the DR4 observing span. `name` identifies the published alert, `source_id` the associated DR4 source and `transit_id` the alerting transit. | §25.14.2 |
| `alerts_mixedin_sourceids` · TAP | Find additional source IDs whose transits were mixed into the alert; `alert_source_id` refers to `science_alerts.source_id`, and `mixed_in_source_id` is the additional identifier. Account for every reported source ID before reconstructing the alert light curve and inspect transit membership. | §§25.14.1–25.14.2 |
| `sso_alerts` · TAP | Alert-associated asteroid observations. Group by the string `alert_id` to find linked transits. Use `transit_id` as an observation association and preserve the grouping under the published alert code. | §25.14.3 |

**Consolidation & Release 1.0 errata**: Track `gaia_source.g_photometry_origin` and `colour_origin` separately (variable-star modules can replace G independently of colour; BP/RP are replaced together; RR Lyrae takes precedence over Cepheid; `all_source_astrometry` as G origin denotes IDU uncalibrated fallback; §18.4.1). `science_alerts` omits 130 early events (§5.8.1). Check [release_errata.md](release_errata.md) for `unreliable_g_photometry` vs `all_source_photometry.unreliable_g` mismatch, epoch flux error renormalization, GSPC JKC B/missing systems/contamination, `vari_flaring_star.reference_model` (0/1 conflict), `vari_agn.pair_slope_trend` (sign conflict), null/zero variability fields, scan-angle artefacts, and `crowded_field_source.has_epoch_photometry` (all `false`).
