# TAP and DataLink products

Source: Gaia DR4 preliminary catalogue data model. Citations use physical PDF pages. Product labels and retrieval types below report the draft. Endpoints, live availability and accepted client arguments require verification against the archive in use.

## Select, retrieve, then align

1. Select the science sample through TAP/ADQL where the draft marks a subsection `[TAP]`. Include the same-release identifiers and documented availability filters. `all_source_flags` contains flags for many source-based DataLink products; the relevant TAP selector varies by product. (§§1.1, 2.2, pp. 11–12, 91–97.)
2. Download the separate payload for `[DataLink]` products through the Massive Data service indexed by VO DataLink. The product subsection identifies the corresponding Astroquery Gaia retrieval type. The field layouts in the draft describe `DATAMODEL_GAIA`, the Gaia DPAC representation. Confirm field mapping when using `DATAMODEL_STANDARD`. For `crowded_field_image` and `residual_image`, the draft specifically distinguishes the Gaia-model Parquet representation from the standard-model archive FITS representation. (§§3.1, 8.4, 16.2, pp. 176–177, 634, 958.)
3. Join downloaded source-level payloads on compatible `source_id` values within DR4 and align transit-level records on `source_id` and `transit_id` where both are supplied. Check observed multiplicity and product-specific granularity. The draft explicitly gives one row per pair for `epoch_astrometry`, `bright_source_epoch_astrometry` and `crowded_field_epoch_astrometry`. The image link for `crowded_field_image` uses `image_id`. SSO source IDs are negative by convention. `solution_id` is provenance and does not identify a source or transit. (§§2.2, 3.1, 6.2, 8.2, 8.4, 15.4, pp. 91, 176–177, 542, 614, 634, 943–944.)

## Retrieval types in the draft

| Product | Astroquery retrieval type | TAP selector or payload context | Draft |
| --- | --- | --- | --- |
| `epoch_astrometry` | `EPOCH_ASTROMETRY` | `all_source_flags.has_epoch_astrometry` | §3.1, p. 176 |
| `epoch_image` | `EPOCH_IMAGE` | `all_source_flags.has_epoch_image`; main astrometric image windows | §3.2, p. 197 |
| `mcmc_samples_gsp_phot` | `MCMC_GSP_PHOT` | `all_source_flags.has_mcmc_gspphot`; GSP-Phot posterior samples | §4.13, pp. 460–461 |
| `bright_source_epoch_astrometry` | `EPOCH_ASTROMETRY_BRIGHT` | Special sample in `bright_source_astrometry` | §6.2, p. 542 |
| `crowded_field_epoch_astrometry` | `EPOCH_ASTROMETRY_CROWDED_FIELD` | `crowded_field_source.has_epoch_astrometry` | §8.2, p. 614 |
| `crowded_field_epoch_photometry` | `EPOCH_PHOTOMETRY_CROWDED_FIELD` | `crowded_field_source.has_epoch_photometry`; G from SM | §8.3, p. 630 |
| `crowded_field_image` | `CROWDED_FIELD_IMAGE` | Include `crowded_field_image_summary.image_id` in the TAP result | §8.4, p. 634 |
| `grav_lens_xp_mean_spectrum` | `MEAN_SPECTRUM_XP_GRAVLENS` | Continuous mean XP for a lens component; payload `source_id` identifies the component | §9.9, p. 702 |
| `nss_epoch_flags` | `EPOCH_FLAGS_NSS` | Observation-use flags from non-single-star processing | §10.2, pp. 741–742 |
| `epoch_photometry` | `EPOCH_PHOTOMETRY` | `all_source_flags.has_epoch_photometry`; G/BP/RP at FoV level | §11.1, p. 853 |
| `epoch_photometry_ccd` | `EPOCH_PHOTOMETRY_CCD` | Same availability flag; G at SM and AF CCD level | §11.2, p. 863 |
| `sso_xp_epoch_spectrum` | `EPOCH_SPECTRUM_XP_SSO` | SSO BP/RP spectra per relevant transit; negative source ID | §15.4, pp. 943–944 |
| `residual_image` | `RESIDUAL_IMAGE` | `all_source_flags.has_residual_image`; reconstructed residual image and mask centred on the source | §16.2, pp. 958–959 |
| `rvs_epoch_parameters_double` | `EPOCH_PARAMETERS_RVS_DOUBLE` | `all_source_rvs.fraction_double_lined > 0` is the draft's sample filter | §17.1, p. 961 |
| `rvs_epoch_parameters_single` | `EPOCH_PARAMETERS_RVS_SINGLE` | Single-lined epoch RV and other parameters; see RVS caveat below | §17.2, p. 973 |
| `rvs_epoch_spectrum` | `EPOCH_SPECTRUM_RVS` | Transit-combined RVS spectrum; see RVS caveat below | §17.3, p. 992 |
| `rvs_mean_spectrum` | `MEAN_SPECTRUM_RVS` | `all_source_flags.has_rvs > 0` selects available spectra; the byte also encodes signal categories | §§2.2, 17.4, pp. 94–95, 998 |
| `xp_continuous_mean_spectrum` | `MEAN_SPECTRUM_XP` | `all_source_flags.has_xp`; use TAP `xp_summary` to refine target selection | §§17.7, 17.10, pp. 1016, 1036 |
| `xp_epoch_crowding` | `EPOCH_SPECTRUM_XP_CROWDING` | XP crowding information at transit level | §17.8, p. 1022 |
| `xp_epoch_spectrum` | `EPOCH_SPECTRUM_XP` | `all_source_flags.has_epoch_xp`; non-SSO BP/RP spectra per transit | §17.9, p. 1027 |
| `vari_epoch_flags` | `EPOCH_FLAGS_VARI` | Observation-use flags from variability processing | §18.7, pp. 1098–1100 |

The RVS availability columns need special care. Section 2.2 defines `all_source_flags.has_epoch_rv` as the Boolean for epoch radial velocities and `all_source_flags.has_epoch_rvs` as a byte for epoch **spectra** (0 unavailable, 1–3 available with different signal categories). The draft's examples in §§17.2–17.3 use `has_epoch_rvs = 'true'`, and §17.2 places it in `all_source_rvs`. Treat those predicates as draft inconsistencies. For target selection, the schema implies `all_source_flags.has_epoch_rv` for sources with epoch RV, or `all_source_flags.has_epoch_rvs > 0` for spectra. The single-lined example also specifies that `fraction_double_lined` is zero or NULL; use that only when selecting the example's source population and verify actual coverage and per-transit validity. The draft separately says parameters extracted from single-line transits go to the single product and parameters from double-line transits go to the double product. (§§2.2, 2.5, 17.1–17.3, pp. 95–96, 134, 961, 973, 992.)
