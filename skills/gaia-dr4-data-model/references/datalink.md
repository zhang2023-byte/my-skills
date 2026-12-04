# TAP, DataLink, and Bulk Download Products

Source: Gaia DR4 Documentation release 1.0 (§23 Archive, §25 Data Model). Use `scripts/query_schema.py` for exact field definitions and anchors.

## Select, retrieve, then align

1. Select the science sample through TAP/ADQL (ADQL 2.1 supported, including `gaia_phot_bp_rp_excess_factor_corr`). Choose the DataLink linking key by product: `source_id` from TAP, `transit_id` from a transit-level TAP table (e.g., `ap_xp_epoch`), or `image_id` from `crowded_field_image_summary`. Above 5,000 sources, use the documented large-sample workflow (§23.1.2).
2. Download `[DataLink]` payloads via VO DataLink. Record whether the response uses `DATAMODEL_GAIA` (formerly `RAW`) or `DATAMODEL_STANDARD` (formerly `INDIVIDUAL`); **`COMBINED` is deprecated** (§23.2.1). Discover supported formats via service descriptors and retain rich metadata. For `crowded_field_image` and `residual_image`, `DATAMODEL_GAIA` is Parquet and `DATAMODEL_STANDARD` is FITS.
3. **Bulk downloads (§23.2.3)**: Public bulk files are **VOParquet** partitioned by `source_id` (use the official archive bulk-download script for the object store). Bulk copies of six heavy epoch products—`epoch_astrometry`, `epoch_image`, `epoch_photometry_ccd`, `xp_epoch_spectrum`, `xp_epoch_crowding`, and `rvs_epoch_spectrum`—require the **helpdesk SFTP route**; targeted selections use DataLink.
4. Join downloaded source-level payloads on compatible DR4 `source_id` values and align transit-level records on `(source_id, transit_id)` where both are supplied. SSO source IDs are negative; `solution_id` is provenance, not a join key.

## Retrieval types (Release 1.0)

| Product | Astroquery retrieval type | TAP selector or payload context | Release 1.0 |
| --- | --- | --- | --- |
| `epoch_astrometry` | `EPOCH_ASTROMETRY` | `all_source_flags.has_epoch_astrometry` | §25.3.1 |
| `epoch_image` | `EPOCH_IMAGE` | `all_source_flags.has_epoch_image`; main astrometric image windows | §25.3.2 |
| `mcmc_samples_gsp_phot` | `MCMC_GSP_PHOT` | `all_source_flags.has_mcmc_gspphot`; GSP-Phot posterior samples | §25.4.13 |
| `bright_source_epoch_astrometry` | `EPOCH_ASTROMETRY_BRIGHT` | Special sample in `bright_source_astrometry` | §25.6.2 |
| `crowded_field_epoch_astrometry` | `EPOCH_ASTROMETRY_CROWDED_FIELD` | `crowded_field_source.has_epoch_astrometry` | §25.8.2 |
| `crowded_field_epoch_photometry` | `EPOCH_PHOTOMETRY_CROWDED_FIELD` | Request directly by crowded-field `source_id` (`crowded_field_source.has_epoch_photometry` is erroneously `false` for all sources — see [release_errata.md](release_errata.md)); G from SM | §25.8.3 |
| `crowded_field_image` | `CROWDED_FIELD_IMAGE` | Include `crowded_field_image_summary.image_id` in the TAP result | §25.8.4 |
| `grav_lens_xp_mean_spectrum` | `MEAN_SPECTRUM_XP_GRAVLENS` | Continuous mean XP for a lens component; payload `source_id` identifies the component | §25.9.9 |
| `nss_epoch_flags` | `EPOCH_FLAGS_NSS` | Observation-use flags from non-single-star processing | §25.10.3 |
| `epoch_photometry` | `EPOCH_PHOTOMETRY` | `all_source_flags.has_epoch_photometry`; G/BP/RP at FoV level | §25.12.1 |
| `epoch_photometry_ccd` | `EPOCH_PHOTOMETRY_CCD` | Same availability flag; G at SM and AF CCD level | §25.12.2 |
| `sso_xp_epoch_spectrum` | `EPOCH_SPECTRUM_XP_SSO` | SSO BP/RP spectra per relevant transit; negative source ID | §25.16.4 |
| `residual_image` | `RESIDUAL_IMAGE` | `all_source_flags.has_residual_image`; reconstructed residual image and mask centred on the source | §25.17.2 |
| `rvs_epoch_parameters_double` | `EPOCH_PARAMETERS_RVS_DOUBLE` | `all_source_rvs.fraction_double_lined > 0` selects double-lined sources | §25.18.1 |
| `rvs_epoch_parameters_single` | `EPOCH_PARAMETERS_RVS_SINGLE` | Single-lined epoch RV and other parameters; see RVS caveat below | §25.18.2 |
| `rvs_epoch_spectrum` | `EPOCH_SPECTRUM_RVS` | Transit-combined RVS spectrum; see RVS caveat below | §25.18.3 |
| `rvs_mean_spectrum` | `MEAN_SPECTRUM_RVS` | `all_source_flags.has_rvs > 0` selects available spectra; the byte also encodes signal categories | §25.18.4 |
| `xp_continuous_mean_spectrum` | `MEAN_SPECTRUM_XP` | `all_source_flags.has_xp`; use TAP `xp_summary` to refine target selection | §25.18.7 |
| `xp_epoch_crowding` | `EPOCH_SPECTRUM_XP_CROWDING` | XP crowding information at transit level | §25.18.8 |
| `xp_epoch_spectrum` | `EPOCH_SPECTRUM_XP` | `all_source_flags.has_epoch_xp`; non-SSO BP/RP spectra per transit | §25.18.9 |
| `vari_epoch_flags` | `EPOCH_FLAGS_VARI` | Observation-use flags from variability processing | §25.19.7 |

The RVS availability columns need special care. Section 25.2.2 defines `all_source_flags.has_epoch_rv` as the Boolean for epoch radial velocities and `all_source_flags.has_epoch_rvs` as a byte for epoch **spectra** (0 unavailable, 1–3 available with different signal categories). **Release erratum**: `has_epoch_rv` is `True` for ~296M sources while only ~40.5M have valid epoch RVs—always verify per-transit `rv_invalid_reason == 0` ([release_errata.md](release_errata.md)). Some documentation examples in §§25.18.2–25.18.3 write `has_epoch_rvs = 'true'` or place it in `all_source_rvs`; follow the formal field definitions (`all_source_flags.has_epoch_rv` for epoch RVs, `all_source_flags.has_epoch_rvs > 0` for epoch spectra). Parameters extracted from single-line transits go to `rvs_epoch_parameters_single` and double-line transits to `rvs_epoch_parameters_double`; verify actual coverage and per-transit validity (§25.2.2, §25.2.5, §§25.18.1–25.18.3).
