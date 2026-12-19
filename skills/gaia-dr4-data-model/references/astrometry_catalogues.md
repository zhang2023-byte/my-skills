# Astrometry, source catalogues, cross-matches, and observing context

Source: Gaia DR4 Documentation release 1.0 (§18 Consolidation, §20–21 Cross-Match, §25 Data Model). Browse the domain section of [the table overview](tables_overview.md) for unknown product names and [query_schema.py](../scripts/query_schema.py) for exact release 1.0 column metadata, TAP types, and online anchors. TAP tables support catalogue queries; retrieve DataLink products separately after selecting source IDs.

## Choose the catalogue and identifier

| Need | Start with | Provenance, grain, or join |
| --- | --- | --- |
| Consolidated, high-quality source measurements | `gaia_source` (TAP, §25.1.1) | One entry per selected Gaia source. The astrometry, G-band photometry, and RV can come from different DPAC modules. Inspect `astrometry_origin`, `g_photometry_origin`, and `radial_velocity_origin` to find the underlying table. |
| Astrometry beyond the consolidated selection | `all_source_astrometry` (TAP, §25.2.1) | Joins to `all_source_photometry`, `all_source_flags`, and `all_source_rvs` by `source_id`. Inspect `astro_pipeline` for AGIS/IDU processing cycle or IGSL fallback. The table excludes sources recognized only by the special crowded-field or source-environment processing. |
| Pipeline photometry and related statistics | `all_source_photometry` (TAP, §25.2.4) | Per-source PhotPipe G and available BP/RP; approximate onboard G may be available when calibrated G is absent. Use `source_id`. |
| Pipeline RV, line broadening, and RVS magnitudes | `all_source_rvs` (TAP, §25.2.5) | Per RVS-processed source, a smaller sample than the other all-source tables. Consult the quantity's validity flag. Use `source_id`. |
| DataLink availability and catalogue membership | `all_source_flags` (TAP, §25.2.2) | Per-source availability and membership flags. For RVs, `has_all_source_rvs_rv` reports availability regardless of validity. |
| Scan-angle systematics | `spurious_signal` (TAP, §25.1.2) | Source statistics for nearly all sources with published time series; join on `source_id`. Evolution of DR3's `vari_spurious_signals`. |
| Source-environment or crowded-field matches | `all_source_match` (TAP, §25.2.3) | Each match pairs `source_id` from `all_source_astrometry` with either `sea_source_id` from SEAPipe or `cf_source_id` from crowded-field processing. The unused ID is null. Keep the pipeline identifier namespace in the join. |
| Direct crowded-field/SEA match | `crowded_field_source_environment_match` (TAP, §25.2.6) | Match rows connect `sea_source_id` and `cf_source_id` for sources within 120 mas. `both_in_gaia_source` can flag possible duplicate catalogue entries. |

`gaia_source` requires both eligible astrometry and photometry (§18.5.2, excluding ~9M good-astrometry and ~41M good-photometry sources—check `all_source_*`). Consolidation selects eligible NSS models (excluding resolved pairs) before SEAPipe/crowded-field matches; fetch full higher-order covariances from the origin table (§18.4.1).

When the winning astrometry or G-band photometry comes from the source-environment or crowded-field module, join the table identified by the matching origin flag using `winning_source_id_astro` or `winning_source_id_phot`, respectively (§25.1.1). These IDs otherwise equal the main `source_id`. `solution_id` identifies processing provenance (§25.1.1). Use the release-specific source identity, match pair, or documented transit grain for joins. Check cardinality when joining catalogue records to match rows or time series.

## Single-source kinematic and RV follow-up

1. **Establish the astrometric solution.** Start with `gaia_source`; for provenance or broader coverage also examine `all_source_astrometry` by `source_id`. Retrieve `ref_epoch` (Julian year in TCB), `parallax` and its error (mas), `pmra` and `pmdec` with errors (mas yr⁻¹), and the corresponding correlation fields. `pmra` includes the cos δ factor. Subtract `tentative_parallax_bias` from `parallax` for the corrected value on core solutions (§25.1.1; §25.2.1). Propagate uncertainties and correlations when estimating a velocity, and use a distance inference appropriate to the parallax precision.
2. **Check fit and source confusion.** Read `astrometric_params` in the relevant table, paying attention to which quantities were solved. Inspect `astrometry_origin`, `unreliable_astrometry`, `astrometric_gof_al`, `ruwe`, `visibility_periods_used`, and image-parameter diagnostics as applicable; check `quality_flag` and `spurious_class` in `all_source_astrometry`. A null `unreliable_astrometry` can mean that input quantities are unavailable. Because `astrometric_excess_noise` is rescaled, `ruwe` is revised, and `astrometric_gof_al` is Gaussianized in DR4 (§25.1.1), reassess DR3-era selections before applying them.
3. **Identify the RV quantity and validate it.** `gaia_source.radial_velocity` is in the Solar System barycentric frame in km s⁻¹; inspect `radial_velocity_origin`, `radial_velocity_error` and `rv_nb_transits` (§25.1.1). For the RVS pipeline single-star result, inspect `all_source_rvs.radial_velocity_single`, `radial_velocity_single_error`, `radial_velocity_single_is_valid`, and `rv_invalid_reason` (§25.2.5). If the pipeline reports `has_systemic_rv`, the documented systemic quantity is `radial_velocity_sys` with `radial_velocity_sys_error` and a solution in `rvs_two_body_orbit` (§25.2.5; §25.18.6). Distinguish that centre-of-mass RV from the single-star pipeline value.
4. **Escalate to transit data if warranted.** Use `all_source_flags.has_epoch_astrometry` for `epoch_astrometry`, `has_epoch_image` for `epoch_image`, and `has_epoch_rv` when examining availability of epoch RV (§25.2.2). Look up `rvs_epoch_parameters_single` or `rvs_epoch_parameters_double` for RVS epoch products (§§25.18.1–25.18.2). For possible scan-angle confounding, inspect `spurious_signal`; for potential close neighbors or blends, inspect the source-environment products. When comparing to E/DR3, use `dr3_neighbourhood` and assess alternate counterparts.

## Astrometric and source-environment products

| Product | Route and grain | Release 1.0 |
| --- | --- | --- |
| `epoch_astrometry` | DataLink `EPOCH_ASTROMETRY`. Select via `all_source_flags.has_epoch_astrometry`. One row per `(source_id, transit_id)`; local-plane astrometric measurements, with per-source fields repeated across transits. | §25.3.1 |
| `epoch_image` | DataLink `EPOCH_IMAGE`. Select via `has_epoch_image`. One row per `(source_id, transit_id)`; transit IDs can recur across sources of a multi-peak transit. Provides calibrated CCD sample data, sky projection, and image flags. | §25.3.2 |
| `bright_source_astrometry` | TAP. Dedicated per-source special-observation solutions (49 of the 51 brightest sources). Its own `source_id` connects to the bright epoch product. A non-null `matched_source_id` links to `all_source_astrometry.source_id` when a positional match was identified. | §25.6.1 |
| `bright_source_epoch_astrometry` | DataLink `EPOCH_ASTROMETRY_BRIGHT`. One row per bright `(source_id, transit_id)`; same local-plane presentation as the main epoch astrometry. | §25.6.2 |
| `gaia_source_environment` | TAP. Per component around a main source. Use `parent_source_id` to link to the analyzed `all_source_astrometry.source_id`; use the component `source_id` for component matching. Some detections have only position and flux estimates, as indicated by its own `astrometry_origin`. | §25.17.1 |
| `residual_image` | DataLink `RESIDUAL_IMAGE`. Select by `all_source_flags.has_residual_image`; keyed for retrieval by the central `source_id`. Reconstructed multi-transit image with the central source removed; it supplies flux, flux-error, and observation-count maps and a segregation mask (`DATAMODEL_GAIA` = Parquet, `DATAMODEL_STANDARD` = FITS). | §25.17.2 |

`epoch_astrometry.colour_factor_al` is the positive derivative of AL position w.r.t. effective wavenumber (Draft D/0 said negative); if `used_by_agis_al` is true with null `centroid_pos_al`, check the companion CCD record at the same OBMT.

The astrometric epoch descriptions use the `DATAMODEL_GAIA` layout (§25.3.1; §25.3.2; §25.6.2). For transit joins across DataLink downloads, verify both source and transit identifiers in the selected serialization. For epoch astrometry, `obs_time_tcb` is an array in nanoseconds and `obs_time_bary_corr` is documented separately (§25.3.1).

## Cross-matches and celestial reference frame

- **E/DR3 to DR4.** TAP `dr3_neighbourhood` pairs DR4 `source_id` with E/DR3 `dr3_source_id`. A DR4 source may have zero, one, or multiple counterparts. Compare `angular_distance` (mas), `magnitude_difference` (DR4 minus E/DR3, mag), `proper_motion_propagation`, and `probable_match` (<60 mas and −0.25 to +0.35 mag inclusive after PM propagation when available). IDs can split, merge, or change across releases (§21, §25.7.1).
- **External catalogues.** DR4 release 1.0 does **not** ship external-catalogue cross-match tables (the 24 tables in Draft D/0 were dropped). Per §20, bridge DR4 sources to external catalogues via `gaiadr4.dr3_neighbourhood` (`probable_match = true`) joined to DR3 `*_best_neighbour` tables, noting this misses DR4 sources without a DR3 counterpart and can expand rows when multiple probable matches exist.
- **ADQL positional cross-matches** (`DR4-DPACP-209`, [arXiv:2612.02808](https://arxiv.org/abs/2612.02808) App. F). Put the smaller catalogue's coordinates first in an explicit `JOIN ... ON`, retain a non-positional column from the second table if needed for query optimisation, use floating-point degree conversion (e.g. `1.0/3600.0` for 1 arcsec), and size the match radius from positional uncertainties and epoch differences.
- **Reference frame.** Use TAP `gaia_crf4` to identify the defining population via `in_crf4`; use `frame_rotator_source` to distinguish sources considered or used to fix orientation or spin. Join `gaia_crf4_external_names` by `source_id` for separate external catalogue records, identified by `catalogue_id` (§§25.13.1–25.13.3).

## Observing and telemetry context

| TAP table | When to use it | Grain or linkage |
| --- | --- | --- |
| `bam_observation` | Inspect Basic-Angle Monitor interference patterns and timing (§25.5.1). | BAM observation/window fields including `bam_id`; instrument telemetry rather than a source catalogue. |
| `commanded_scan_law` | Model commanded coverage and scan geometry over the DR4 span (§25.5.2). | Samples every 10 s, including times of actual interruptions; nominal rather than measured pointing. Check `jd_time` versus the FoV-specific barycentric times before comparing epochs. |
| `gaia_gap` | Check intervals excluded from astrometric, photometric, or spectroscopic processing (§25.5.3). | Inclusive `start_time` to `end_time` in OBMT, with affected instrument selectors and `processing_module`. |
| `gbot_observation` | Retrieve ground-based positions used for spacecraft orbit reconstruction (§25.5.4). | Observing time, observatory, and instrument context; positions refer to Gaia itself. |
| `onboard_detection_af_xp`, `onboard_detection_rvs` | Check AF/XP detections or RVS observing logs including unused or lost observations (§§25.5.5–25.5.6). | Use `transit_id` at detection level and inspect `virtual_object_flag` when interpreting calibration or special bright-star observations. A telemetry record does not establish availability of a science product. |

Check `gaia_source.astrometric_params` with `query_schema.py` when decoding bit codes (§25.1.1).
