# Crowded fields, extragalactic catalogues, simulations, and Solar System

Source: Gaia DR4 Documentation release 1.0 (§9 Crowded Fields, §12 SSO, §13–14/17 Extragalactic, §25.8–25.9/25.11/25.15–25.16 Data Model). Use `scripts/query_schema.py` for exact field definitions and anchors. TAP is the tabular access route; retrieve DataLink products separately with the stated retrieval type.

## Crowded fields

The dedicated pipeline processes Sky Mapper images in nine selected regions. Start from `crowded_field_source` for individual sources and `crowded_field_image_summary` for image footprints. To bridge to the main catalogue or SEAPipe, use the match tables and identifier mapping described in [Astrometry and source catalogues](astrometry_catalogues.md).

| Product | Access and grain or join | Release 1.0 |
| --- | --- | --- |
| `crowded_field_coverage_map` | TAP. HEALPix cell within a region; use `region_name`, `healpix_level`, and `healpix_id` to locate the cell. `n_scans` is based on image polygons at the cell centre. | §25.8.1 |
| `crowded_field_epoch_astrometry` | DataLink `EPOCH_ASTROMETRY_CROWDED_FIELD`. Select `crowded_field_source.has_epoch_astrometry` and fetch by crowded-field `source_id`. The source–`transit_id` pair occurs once; Sky Mapper samples replace the main product's multi-CCD layout. | §25.8.2 |
| `crowded_field_epoch_photometry` | DataLink `EPOCH_PHOTOMETRY_CROWDED_FIELD`. Request directly by crowded-field `source_id` — do **not** filter on `crowded_field_source.has_epoch_photometry` (erroneously `false` for all sources; see [release_errata.md](release_errata.md)). Sky Mapper G-band light-curve measurements have `transit_id`, measured time, flux, magnitude, and processing flags. | §25.8.3 |
| `crowded_field_image` | DataLink `CROWDED_FIELD_IMAGE`. A CCD image product keyed by `image_id`, including calibrated image data and background values. The archive FITS header contains WCS information. | §25.8.4 |
| `crowded_field_image_summary` | TAP. Metadata per `image_id`, including `region_name`, acquisition times and footprint polygon. Include `image_id` in the query to link to the image product. | §25.8.5 |
| `crowded_field_source` | TAP. Sources from the special pipeline with a crowded-field `source_id`, `region_name`, source parameters and epoch-availability flags. Use the origin-aware match tables when looking for a main-catalogue counterpart. | §25.8.6; §§25.2.3, 25.2.6 |

## Extragalactic catalogues and gravitational lenses

`galaxy_candidates` and `qso_candidates` were assembled for completeness. Use evidence from the contributing classifiers and published selection guidance when purity matters. The latter includes sources used for Gaia-CRF4. For the defining reference-frame membership, consult `gaia_crf4` in [Astrometry and source catalogues](astrometry_catalogues.md).

| Product | Access and grain or join | Release 1.0 |
| --- | --- | --- |
| `galaxy_candidates` | TAP. Per Gaia `source_id`, with classification and characterization from several modules. | §25.9.1 |
| `galaxy_morphology_input_list` | TAP. Selection input by `source_id`, including `galaxy_probability`. | §25.9.2 |
| `grav_lens_combination` | TAP. Multiplet-level information by `lens_source_id`; `components` gives the component indices for the displayed combination. | §25.9.3 |
| `grav_lens_component` | TAP. A component has its own `source_id` and a local `component_id` within its parent `lens_source_id`. `matched_source_id` carries the positional match to a Gaia source. | §25.9.4 |
| `grav_lens_input_list` | TAP. Input catalogue entries linked by `source_id`; `catalogue_id` identifies a contributing input catalogue. | §25.9.5 |
| `grav_lens_observation` | TAP. Observations assigned to identified components. Join on component `source_id` or within a system by `lens_source_id` and `component_id`; `observation_id` is a within-component counter and `transit_id` supplies transit linkage. | §25.9.6 |
| `grav_lens_outlier` | TAP. Discarded observations that could not be associated with a component. Group by `lens_source_id`; `transit_id` and `outlier_id` identify observation context. | §25.9.7 |
| `grav_lens_redshift` | TAP. Redshift estimates by `source_id`, linked to `grav_lens_component.matched_source_id`. | §25.9.8 |
| `grav_lens_xp_mean_spectrum` | DataLink `MEAN_SPECTRUM_XP_GRAVLENS`. Internally calibrated continuous XP spectrum for a lens component, identified by component `source_id`. | §25.9.9 |
| `qso_candidates` | TAP. Per Gaia `source_id`, with classifications and characterization from several modules and reference-frame inputs. | §25.9.10 |
| `qso_morphology_input_list` | TAP. Morphological-analysis inputs by `source_id`, assigned to a specific input `catalogue_id` under a precedence order. Inclusion does not guarantee morphology parameters in the candidate table. | §25.9.11 |

**Use case — evaluate a candidate lens.** Start from the TAP multiplet and component tables by `lens_source_id`. Compare the assigned observations with the discarded observations, keeping the outlier records at system level. Join redshifts through `matched_source_id`. For continuous component spectra, pass the component `source_id` to the lens-specific DataLink product.

## Exoplanet Performance Verification Catalogues

Four TAP tables accompany the submitted Gaia DR4 Exoplanet Candidate Catalogue PV paper (`DR4-DPACP-292`). Filter candidates and models explicitly before joining on `source_id` to avoid multiplying distinct candidates, orbital models, or components of the same host.

| Product | Grain and join / schema guardrails | Release 1.0 |
| --- | --- | --- |
| `gaia_exoplanet_candidates` | Source × candidate (`source_id`, `gaia_candidate_id`; 7 columns). Separates channels by `Gaia-ASOI-*` (astrometry), `Gaia-RVOI-*` (RVS), and `Gaia-TROI-*` (transits). `origin` (e.g., `ExoProba`, `LowmassProba`, `M2Upper`, `PDark`, `KnownOrbit`) and `solution_type` can be **semicolon-separated** multi-value strings. Retains multi-origin, historical DR3, and known-host entries plus identified false positives noted in `comments` (e.g., `SB2`, `EB`, `DIB`)—not every row is a confirmed planet. | §25.11.5 |
| `rv_constrained_single_systems` | Source × model (`source_id`, `solution_type`). Can publish both the best model and a simpler baseline per source—preserve `solution_type` and `fit_bic`. Fitted angles (`inclination`, `argument_periastron`, `longitude_node`) are in **`rad`** (vs. `deg` in `nss_two_body_orbit`); `m2_lower` is in **`Jupiter Mass`** (zero flux ratio), unlike `nss_masses.m2_lower` (`Solar Mass`, 16th percentile). | §25.11.19 |
| `rv_constrained_multiple_systems` | Source × model (`source_id`, `solution_type`). Retains the double-Keplerian model plus any distinct best model. Fitted Gaia orbit columns carry `1`/`2` suffixes (`rad` angles), whereas up to 4 literature RV parameter sets exist; check `m_plan_rv_prov*` for mass vs. $m\sin i$. `m2_lower`/`m3_lower` are in **`Jupiter Mass`** (note `m3_lower` label conflict in the `--table` output). | §25.11.18 |
| `rv_combined_orbital_solutions` | Source × solution (`source_id`, `solution_type`). Joint Gaia epoch astrometry + public RV fits (`1`/`2` suffixes, **`rad`** angles, no `m2_lower` column). | §25.11.17 |

**Use case — inspect an exoplanet candidate.** Start in `gaia_exoplanet_candidates`, filter on `gaia_candidate_id` prefix, `origin`, `gaia_confirmed_id`, and `comments` (excluding flagged FPs), then route by channel to `nss_two_body_orbit(_supp)` / `nss_multiple_orbits(_supp)` / `nss_masses(_supp)` (see [stellar_spectroscopy.md](stellar_spectroscopy.md)) or `vari_planetary_transit`. Use `--errata` on the selected RV table before comparing `t_periastron*` (relative to `gaia_source.ref_epoch` despite `Julian Date (day)` header) against `t0_rv*` or `nss_two_body_orbit`.

## Simulations

These TAP catalogues use simulation identifiers. Use the simulated `source_id` to relate the Gaia Object Generator observations to the corresponding truth population where a match exists. The long simulated ID encodes source type, sky region and a sequence, and the `gum_*` tables also expose `source_extended_id` (§§25.15.1–25.15.5).

| Product | Grain and role | Release 1.0 |
| --- | --- | --- |
| `gaia_source_simulation` | Per simulated source. Gaia Object Generator output with modeled observational uncertainties added to intrinsic quantities; provides realized values and uncertainties. | §25.15.1 |
| `gum_galaxy` | Per simulated unresolved galaxy. Intrinsic quantities from the Gaia Universal Model Simulation. | §25.15.2 |
| `gum_mw` | Per simulated Galactic star. Intrinsic quantities from the Gaia Universal Model Simulation. | §25.15.3 |
| `gum_qso` | Per simulated QSO. Intrinsic quantities from the Gaia Universal Model Simulation. | §25.15.4 |
| `gum_sn` | Per simulated supernova. Intrinsic quantities from the Gaia Universal Model Simulation. | §25.15.5 |

## Solar System

In `sso_source`, `n_observations_fit = -1` denotes no fitted orbit. SSO `source_id` values are negative by convention. Look up an object by its Minor Planet Center designation or number in `sso_source`, then use `source_id` for joins or product selection (§25.16.3).

| Product | Access and grain or join | Release 1.0 |
| --- | --- | --- |
| `sso_source` | TAP. One row per object, with derived orbital or physical quantities. Use `source_id`; `number_mp` is an identification aid. | §25.16.3 |
| `sso_observation` | TAP. One row per single CCD observation within a transit, globally identified by the documented `observation_id`. `source_id` links the object and `transit_id` groups samples; transit-invariant values repeat across CCDs. | §25.16.1 |
| `sso_reflectance_spectrum` | TAP. Mean asteroid BP/RP reflectance and quality by `source_id`. The wavelength, reflectance, error, and flag fields are arrays. | §25.16.2 |
| `sso_xp_epoch_spectrum` | DataLink `EPOCH_SPECTRUM_XP_SSO`. Transit-level sampled BP/RP flux on pseudo-wavelength grids. Retrieve by SSO `source_id` and compare using `transit_id`; multiple CCD observations can correspond to one spectral transit. | §25.16.4 |

**Use case — trace an asteroid from orbit to spectra.** Use TAP `sso_source` to identify the asteroid and retrieve its orbital information, then join `sso_observation` on `source_id`. Use `transit_id` to relate the CCD series to any downloaded epoch XP product. For mean reflectance, query `sso_reflectance_spectrum` and inspect `reflectance_spectrum_flag` for each wavelength channel (0 = good, 1 = potentially poor, 2 = compromised; §25.16.2).
