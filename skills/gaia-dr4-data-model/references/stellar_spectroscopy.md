# Non-Single Stars, Spectroscopy, and Astrophysical Parameters

Source: Gaia DR4 Documentation release 1.0 (§6 RVS, §11 NSS, §16 Apsis, §25.4/25.10/25.18 Data Model). Product access follows each subsection's TAP/DataLink marker. Use `scripts/query_schema.py` for exact field definitions, TAP metadata, and online anchors.

## Compact Companions and Black-Hole Candidates

1. Given a DR4 `source_id`, join `gaia_source` to `nss_two_body_orbit` (and `nss_two_body_orbit_supp` for rerun solutions). A single source can return separate astrometric, spectroscopic, or photometric orbits. Preserve `solution_type` per row and inspect `subtype`, `bit_index`, and `correlations` to see which parameters were fitted (`Orbital` = astrometric binary, `AstroSpectroSB1` = combined astrometric + SB1, `SB1` = single-lined spectroscopic). Compare `period` (days), `eccentricity`, `inclination` (deg), and applicable velocity or angular-scale fields. For astrometric orbits, `semi_major_axis` is the angular semi-major axis of the photocentre or moving component (mas) (§25.10.12–13).
2. Query `nss_masses` (and `nss_masses_supp`) by `source_id` and inspect `combination_method`, `m1_ref`, and `flag` to verify the method and inputs. `m2`, `m2_lower`, and `m2_upper` are in solar masses. `SB1_M1` provides only a lower secondary-mass limit (16th percentile) assuming $\sin i = 1$. `ORBITAL_M1` reports only bounds when the two tested flux-ratio limits differ. Preserve assumptions and flags alongside mass constraints (§25.10.4–5).
3. To vet an orbit, fetch `epoch_astrometry` (`EPOCH_ASTROMETRY`) and applicable RVS epoch velocities or photometry. Fetch `nss_epoch_flags` (`EPOCH_FLAGS_NSS`) to see which observations entered the NSS fit (note: `*_supp` tables and `DiverseAcceleration`/`DiverseJerk` lack `nss_epoch_flags`), aligning on `(source_id, transit_id)` while preserving `solution_type` and (for resolved binaries) `source_id_secondary`. Inspect `al_used`, `rv_used`, `g_used`, `bp_used`, and `rp_used` per model (§25.3.1; §25.10.3; §25.12.1).
4. For nonlinear motion or RV trends without a full orbit, inspect `nss_acceleration_astro` (`*_supp`) or `nss_non_linear_spectro`. For multiple systems, check `nss_multiple_orbits` (`*_supp`). For LIA spectroscopic solutions derived from preliminary astrometric orbits, query `rvs_two_body_orbit` and enforce final NSS consistency (§25.10.1, §25.10.6, §25.10.9, §25.18.6; use `--errata rvs_two_body_orbit`).

## XP, RVS, and Astrophysical Parameter Access

| Needed Data | Entry Point and Checks | Release 1.0 |
| --- | --- | --- |
| Mean BP/RP spectra | Inspect summary metrics in TAP `xp_summary`, check `all_source_flags.has_xp` by `source_id`, and download `xp_continuous_mean_spectrum` (`MEAN_SPECTRUM_XP`). Stored as basis-function coefficients (`bp_coefficients`, `rp_coefficients`). | §25.2.2; §25.18.7; §25.18.10 |
| Epoch BP/RP sampled spectra | Filter by `all_source_flags.has_epoch_xp` and download `xp_epoch_spectrum` (`EPOCH_SPECTRUM_XP`). Align non-SSO transits on `(source_id, transit_id)`. If bit 13 of the BP/RP CCD processing flag indicates crowding info, also fetch `xp_epoch_crowding` (`EPOCH_SPECTRUM_XP_CROWDING`). | §25.2.2; §§25.18.8–25.18.9 |
| Mean RVS spectra | Filter by `all_source_flags.has_rvs` byte code and download `rvs_mean_spectrum` (`MEAN_SPECTRUM_RVS`). 846–870 nm, 0.025 nm step, 961 points, normalized flux. Mostly rest-frame; certain emission-line sources are in the Solar System barycentric frame. Missing for assumed SB2, single-transit sources, and `fraction_emission_lines > 0.4`. | §25.2.2; §25.18.4 |
| Epoch RVS spectra | Filter by `all_source_flags.has_epoch_rvs` byte code and download `rvs_epoch_spectrum` (`EPOCH_SPECTRUM_RVS`). Transit-combined CCD spectra on the same fixed grid, barycentric frame, normalized flux. Inspect CCD processing, invalid reasons, and times in TAP `rvs_transit_description`, joining on `(source_id, transit_id)` while preserving CCD arrays. | §25.2.2; §25.18.3; §25.18.5 |
| Epoch RVS velocities | Single-lined: `rvs_epoch_parameters_single` (`EPOCH_PARAMETERS_RVS_SINGLE`), check `rv_validity_flag` and `rv_invalid_reason`. Double-lined: `rvs_epoch_parameters_double` (`EPOCH_PARAMETERS_RVS_DOUBLE`), check primary/secondary validity flags and `is_reordered`. `all_source_rvs.fraction_double_lined` indicates double-lined detections. Double-lined transits may suffer background contamination; single-lined sources can have epoch spectra without valid RVs. | §25.2.5; §§25.18.1–25.18.2 |
| Derived stellar parameters and abundances | Mean XP parameters in `ap_xp`, per-library GSP-Phot results in `ap_xp_supp` (winning library in `ap_xp.libname_gspphot`). Mean RVS parameters in `ap_rvs`, GSP-Spec abundances in `ap_chem`. Join source-level TAP tables on `source_id`. Hot-star parameters (XP + available RVS) in `ap_hot`. | §§25.4.1, 25.4.5–25.4.6, 25.4.8, 25.4.10 |
| Apsis epoch parameters and posteriors | `ap_xp_epoch` (UCD epoch RP parameters) and `ap_rvs_epoch` (RR Lyrae/Cepheid epoch RVS parameters and selected abundances) are TAP tables aligned on `(source_id, transit_id)`. GSP-Phot posteriors are in DataLink `mcmc_samples_gsp_phot` (`MCMC_GSP_PHOT`), selected via `all_source_flags.has_mcmc_gspphot`. | §§25.4.7, 25.4.9, 25.4.13 |

**Joins and provenance.** Align downloaded spectra, velocities, and CCD metadata on `(source_id, transit_id)` while preserving component, CCD-array, or model dimensions. `solution_id` records processing provenance; use it as a cross-product join key only when explicitly required (§25.10.3, §§25.18.1–25.18.5, §§25.18.8–25.18.9).

**Schema inconsistencies.** Examples in RVS epoch docs write `has_epoch_rvs = 'true'`, whereas `all_source_flags.has_epoch_rvs` is a coded byte (absent from `all_source_rvs`)—follow the field definition. In `rvs_transit_description`, `ccd_invalid_reason` is a 3-CCD array per transit—preserve the array shape and decode each slot. In `nss_two_body_orbit`, follow the formal `solution_type` list.

## Metallicity provenance

Keep `gaia_source.ap_origin` with `mh` (§25.1.1, including the RR Lyrae metallicity-only case and missing metallicity for ESP-UCD). Check `#IncorrectAPsinGS` before interpreting hot-star values. Diagnostic join preserving absent modules ([release_errata.md](release_errata.md) §2):

```sql
SELECT g.source_id, g.ap_origin, g.mh,
       x.libname_gspphot, x.mh_gspphot, x.feh_gspphot,
       r.mh_gspspec, r.mh_gspspec_calib, r.feh_gspspec, r.flags_gspspec,
       c.fem_gspspec, c.fem_gspspec_calib, h.feh_esphs, h.flags_esphs
FROM gaiadr4.gaia_source AS g
LEFT OUTER JOIN gaiadr4.ap_xp AS x ON x.source_id = g.source_id
LEFT OUTER JOIN gaiadr4.ap_rvs AS r ON r.source_id = g.source_id
LEFT OUTER JOIN gaiadr4.ap_chem AS c ON c.source_id = g.source_id
LEFT OUTER JOIN gaiadr4.ap_hot AS h ON h.source_id = g.source_id
WHERE g.source_id = <source_id>
```

Live TAP examples by `ap_origin` (2026-12-19). Verify the match for your sample and select the explicit module column for `[Fe/H]`:

- **XP (`ap_xp`)** — `mh` matched `mh_gspphot`, distinct from `feh_gspphot` (both best-library posterior medians, §25.4.8). In `ap_xp_supp` (§25.4.10), per-library `feh_gspphot_*` exists for MARCS, A and OB, while only MARCS has an explicit `mh_gspphot_marcs`.
- **RVS (`ap_rvs`)** — `mh` matched raw `mh_gspspec` (not `mh_gspspec_calib`); `feh_gspspec` is the global iron estimate (§25.4.6). Neutral-line `[Fe/M]` is separate (`ap_chem.fem_gspspec`, §25.4.1; `[Fe/H] = [Fe/M] + [M/H]`). Reject `fem_gspspec_calib` when raw `fem_gspspec` is `NULL` (`#APabundanceNoRaw`), and check 1-based merged flag chars 31–32 (Fe I) or 33–34 (Fe II).
- **ESP-HS (`ap_hot`)** — `mh` matched `feh_esphs`, which scales all metals in the A and OB synthetic libraries (§25.4.5).

Keep FLAME outputs and flags paired by branch, e.g. `ap_xp.mass_flame` with `flags_flame`, `ap_rvs.mass_flame_spec` with `flags_flame_spec` (§§25.4.6, 25.4.8). Preserve leading zeros and distinguish fitted evolutionary model fields (`mh_flame_model`, `mh_flame_model_spec`) from atmospheric estimates.

## Additional Non-Single-Star Tables

For the four Exoplanet PV tables (`gaia_exoplanet_candidates`, `rv_constrained_single_systems`, `rv_constrained_multiple_systems`, `rv_combined_orbital_solutions`), see [special_catalogues.md](special_catalogues.md). **Cross-table homonym & unit warning**: `nss_masses(_supp).m2_lower` and `m2_upper` are in **`Solar Mass`** (16th/84th percentiles; $30\,M_J \approx 0.02865\,M_\odot$), whereas `rv_constrained_*.m2_lower` (and `m3_lower`) are in **`Jupiter Mass`** assuming zero flux ratio, and `rv_combined_orbital_solutions` has no `m2_lower` column. `nss_masses(_supp)` also lacks `solution_type`—trace back via `combination_method`, `m1_ref`, and `flag` (`A` = alternative solution). For `rad` vs. `deg` angles and `t_periastron*` epoch zero-point conflicts across NSS vs. RV PV tables, use `--errata` on the selected RV table.

| TAP Table | Grain and Purpose | Release 1.0 |
| --- | --- | --- |
| `nss_acceleration_astro`, `*_supp` | Astrometric acceleration models per source; interpret parameters by `solution_type`. | §§25.10.1–25.10.2 |
| `nss_multiple_orbits`, `*_supp` | Multi-body orbital models per source; retain `solution_type` and fit bitmasks. | §§25.10.6–25.10.7 |
| `nss_multiplicity` | Resolved pairs per source; `related_sources` lists associated source IDs. | §25.10.8 |
| `nss_non_linear_spectro` | Spectroscopic velocity-trend models; distinguish models via `solution_type`. | §25.10.9 |
| `nss_resolved_pair`, `*_supp` | Physically bound resolved pairs (`source_id`, `source_id_secondary`). | §§25.10.10–25.10.11 |
| `nss_vim_fl` | Variability-induced mover (VIM) solutions, including fixed configuration `VIMF`. | §25.10.14 |
| `optical_pair` | Chance line-of-sight alignments; look up each component in `gaia_source`. | §25.10.15 |

## Additional Apsis Tables

Interpret C/D codes separately for `ap_class.flags_oa` and `ap_class.flags_uca` using their module definitions.

All tables below are TAP; join at each table's native grain (source, neuron, voxel, or HEALPix cell).

| Table | Grain and Purpose | Release 1.0 |
| --- | --- | --- |
| `ap_class`, `ap_class_ir` | Source classification probabilities and parameters (`ap_class_ir` adds external IR photometry to DSC). | §§25.4.2–25.4.3 |
| `ap_emission` | Source emission-line, chromospheric activity, and accreting PMS classifications and measurements. | §25.4.4 |
| `interstellar_medium_params`, `interstellar_medium_spectra` | DIB parameters and stacked RVS spectra per 3D voxel (level-6 `healpix` and heliocentric distance `dc`). | §§25.4.11–25.4.12 |
| `oa_neuron_information`, `oa_neuron_xp_spectra` | OA self-organizing map neurons and prototype XP spectra aligned on `(som_id, neuron_id)`. | §§25.4.14–25.4.15 |
| `total_galactic_extinction_map`, `total_galactic_extinction_map_opt` | Total Galactic extinction for extragalactic sources (hierarchical `healpix_level`/`healpix_id`; optimized map at level 9). | §§25.4.16–25.4.17 |
| `training_sources_dsc`, `training_sources_uca_oa` | Supervised DSC training sources and UCA/OA reference sources by `source_id`. | §§25.4.18–25.4.19 |
| `uca_neuron_information`, `uca_neuron_xp_spectra` | UCA pre-trained SOM neurons and prototype XP spectra aligned on `(som_id, neuron_id)`. | §§25.4.20–25.4.21 |

For XP atmospheric-parameter coverage, `all_source_flags.in_ap_xp` is the documented indicator for `ap_xp` (§25.2.2). For mean RVS atmospheric parameters, check for a source row and a usable value in `ap_rvs` (§25.4.6). Verify `arg_periastron2` / `arg_periastron2_error` units in `nss_multiple_orbits` with `query_schema.py` before use (§25.10.6).
