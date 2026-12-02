# Photometry, variability and science alerts

Source: Gaia DR4 preliminary catalogue data model, chapters 11, 13 and 18. Page numbers are physical PDF pages. For exact field definitions, use the schema index or CLI. For archive transport and retrieval types, see [DataLink products](datalink.md).

## Select the product

| Need | Product and access | Grain and scope | Draft |
| --- | --- | --- | --- |
| G/BP/RP light curve for an ordinary DR4 source | `epoch_photometry` · DataLink | FoV transit. G is transit-averaged. BP and RP are integrated CCD measurements where available. | §11.1, pp. 853–857 |
| G light curve at CCD cadence | `epoch_photometry_ccd` · DataLink | Transit payload with Sky Mapper (SM) quantities and arrays ordered AF1 to AF9 for the nine astrometric-field CCD slots. | §11.2, pp. 863–866 |
| G light curve from special crowded-field processing | `crowded_field_epoch_photometry` · DataLink | G from SM only, using the crowded-field source identifiers and availability flag. | §§8.3, 8.6, pp. 630, 646 |
| Synthetic magnitudes or fluxes in selected photometric systems | `synthetic_photometry_gspc` · TAP | Source-level photometry synthesized from mean BP/RP spectra. Sources and individual band entries are subject to availability and selection. | §11.3, p. 876 |
| Which variability tables contain a source, and how many observations were used? | `vari_summary` · TAP | Source-level membership flags and time-series statistics computed using transits that passed variability selection. Undefined or unavailable statistics are NULL. | §18.18, pp. 1182, 1220–1222 |
| Which observations contributed to variability processing? | `vari_epoch_flags` · DataLink | Transit-level flags and CCD-use arrays. Combine with the corresponding epoch measurements. | §18.7, pp. 1098–1100 |
| Statistical summary of radial-velocity variability | `vari_rad_vel_statistics` · TAP | Source-level statistics using transits selected by `vari_epoch_flags.rv_used`. Individual RVs are available through the applicable RVS epoch-parameter DataLink product. | §§18.14, 17.1–17.2, pp. 1137, 961, 973 |

## Time, quality and joins

- Select source IDs in TAP. For ordinary FoV or CCD photometry, the draft gives `all_source_flags.has_epoch_photometry` as the Boolean availability selector. It covers G plus BP and/or RP when available. Retrieve the requested payload through DataLink and preserve integral identifiers. Use `source_id` for same-release source associations and `(source_id, transit_id)` to align compatible transit products locally. Check multiplicity before joining and split arrays into CCD elements only after matching the transit. `solution_id` records DPAC processing provenance. (§2.2, pp. 91, 95; §§11.1–11.2, pp. 853–865; §18.7, pp. 1098–1100.)
- For FoV photometry, `g_obs_time`, `bp_obs_time` and `rp_obs_time` are separate barycentric Julian dates in TCB, expressed in days after subtracting 2,455,197.5. The time fields for SM and AF CCD photometry use that same convention. G/BP/RP flux is in electrons per second and `g_mag`, `bp_mag`, `rp_mag` are Vega magnitudes. BP/RP values may be missing or rejected. `g_n_obs` is the count of AF CCD observations contributing to transit-averaged G, in the range 0–9. (§§11.1–11.2, pp. 854–857, 864–866.)
- Distinguish acquisition and processing bit fields, such as `transit_acq_flags` and `transit_proc_flags`, from VariPipe selection. `vari_epoch_flags.g_ccd_used` and `vari_epoch_flags.g_rfov_ccd_used` are separate Boolean[10] arrays for CCD photometry and reconstructed G FoV photometry. The CCD selection array identifies SM first and AF1–AF9 next. `bp_used`, `rp_used`, `grvs_used` and `rv_used` are Boolean use indicators. Apply VariPipe selections when reproducing its statistics and document independent quality cuts when fitting a new light curve. (§11.1, pp. 857–862; §18.7, pp. 1099–1100.)
- The draft says `g_n_obs` excludes SM while the neighboring `g_flux` definition refers to SM and AF CCD fluxes. Cite both definitions if SM contribution matters and leave the relationship unresolved from this draft. (§11.1, p. 855.)

## Choose a variability table

All entries below are TAP tables. Associate source-level records with `source_id` within DR4 and check multiplicity independently. `vari_classifier_result` identifies classifiers by `classifier_name` and reports `classifier_best_class_name`, `classifier_best_class_prob` and `used_in_training`. Keep the classifier identity with the result. The training flag can affect score comparability. (§18.4, pp. 1074–1075.)

| Goal | Table | Draft |
| --- | --- | --- |
| Overall sample selection and variability statistics | `vari_summary` | §18.18, p. 1182 |
| Supervised classifications | `vari_classifier_result` | §18.4, p. 1074 |
| Environment and period-search features used by supervised classifiers | `vari_classifier_feature` | §18.3, p. 1069 |
| General Variability Detection features | `vari_gvd_classifier_feature` | §18.9, p. 1109 |
| Unsupervised classification and clustering features | `vari_unsupervised` | §18.19, p. 1223 |
| AGN variability | `vari_agn` | §18.1, p. 1041 |
| Cepheids and RR Lyrae | `vari_cepheid`, `vari_rrlyrae` | §§18.2, 18.16, pp. 1046, 1159 |
| Compact companion candidates and eclipsing binaries | `vari_compact_companion`, `vari_eclipsing_binary` | §§18.5–18.6, pp. 1080, 1086 |
| Flares and rotational modulation | `vari_flaring_star`, `vari_rotation_modulation` | §§18.8, 18.15, pp. 1101, 1144 |
| Long-period variables and short-timescale sources | `vari_long_period_variable`, `vari_short_timescale` | §§18.10, 18.17, pp. 1114, 1180 |
| Microlensing and planetary transit candidates | `vari_microlensing`, `vari_planetary_transit` | §§18.11–18.12, pp. 1122, 1132 |
| Pre-main-sequence oscillators and young stellar objects | `vari_pms_oscillator`, `vari_yso` | §§18.13, 18.20, pp. 1134, 1225 |
| Radial-velocity time-series statistics | `vari_rad_vel_statistics` | §18.14, p. 1137 |

For a source whose pulsation classification and light curve are in question, start with `vari_summary` to see membership and retained sampling, then use the applicable subtype table. For example, `vari_cepheid.pf` and `vari_rrlyrae.pf` describe a fundamental G-band pulsation period in days. Fetch G/BP/RP epochs to phase-fold with band-specific times and use `vari_epoch_flags` if reproducing VariPipe's selection. For a short-timescale signal, begin with `vari_short_timescale` and fetch `epoch_photometry_ccd`; its `amplitude_estimate` is the per-CCD G magnitude 95th percentile minus 5th percentile. (§§11.1–11.2, 18.2, 18.7, 18.16–18.18, pp. 853, 863, 1046, 1098, 1159, 1180–1182.)

## Science alerts

| Product | Use and association | Draft |
| --- | --- | --- |
| `science_alerts` · TAP | Photometric alerts triggered during the DR4 observing span cited in the draft. `name` identifies the published alert, `source_id` the associated DR4 source and `transit_id` the alerting transit. | §13.2, pp. 892–893 |
| `alerts_mixedin_sourceids` · TAP | Find additional source IDs whose transits were mixed into the alert; `alert_source_id` refers to `science_alerts.source_id`, and `mixed_in_source_id` is the additional identifier. Account for every reported source ID before reconstructing the alert light curve and inspect transit membership. | §§13.1–13.2, pp. 891–892 |
| `sso_alerts` · TAP | Alert-associated asteroid observations. Group by the string `alert_id` to find linked transits. Use `transit_id` as an observation association and preserve the grouping under the published alert code. | §13.3, pp. 894–895 |
