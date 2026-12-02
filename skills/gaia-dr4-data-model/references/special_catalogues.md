# Crowded fields, extragalactic catalogues, simulations, and Solar System

References point to one-based physical pages of the Gaia DR4 prerelease draft PDF. The keys below describe how to relate products and identify their grain. TAP is the tabular access route; retrieve DataLink products separately with the stated retrieval type.

## Crowded fields

The dedicated pipeline processes Sky Mapper images in nine selected regions. Start from `crowded_field_source` for individual sources and `crowded_field_image_summary` for image footprints. To bridge to the main catalogue or SEAPipe, use the match tables and identifier mapping described in [Astrometry and source catalogues](astrometry_catalogues.md).

| Product | Access and grain or join | Draft |
| --- | --- | --- |
| `crowded_field_coverage_map` | TAP. HEALPix cell within a region; use `region_name`, `healpix_level`, and `healpix_id` to locate the cell. `n_scans` is based on image polygons at the cell centre. | §8.1, pp. 612–613 |
| `crowded_field_epoch_astrometry` | DataLink `EPOCH_ASTROMETRY_CROWDED_FIELD`. Select `crowded_field_source.has_epoch_astrometry` and fetch by crowded-field `source_id`. The source–`transit_id` pair occurs once; Sky Mapper samples replace the main product's multi-CCD layout. | §8.2, pp. 614–615 |
| `crowded_field_epoch_photometry` | DataLink `EPOCH_PHOTOMETRY_CROWDED_FIELD`. Select `crowded_field_source.has_epoch_photometry` and retrieve by crowded-field `source_id`. Sky Mapper G-band light-curve measurements have `transit_id`, measured time, flux, magnitude, and processing flags. | §8.3, pp. 630–633 |
| `crowded_field_image` | DataLink `CROWDED_FIELD_IMAGE`. A CCD image product keyed by `image_id`, including calibrated image data and background values. The archive FITS header contains WCS information. | §8.4, pp. 634–635 |
| `crowded_field_image_summary` | TAP. Metadata per `image_id`, including `region_name`, acquisition times and footprint polygon. Include `image_id` in the query to link to the image product. | §8.5, pp. 640–643 |
| `crowded_field_source` | TAP. Sources from the special pipeline with a crowded-field `source_id`, `region_name`, source parameters and epoch-availability flags. Use the origin-aware match tables when looking for a main-catalogue counterpart. | §8.6, pp. 644–646; §§2.3, 2.6, pp. 98, 173 |

## Extragalactic catalogues and gravitational lenses

`galaxy_candidates` and `qso_candidates` were assembled for completeness. Use evidence from the contributing classifiers and published selection guidance when purity matters. The latter includes sources used for Gaia-CRF4. For the defining reference-frame membership, consult `gaia_crf4` in [Astrometry and source catalogues](astrometry_catalogues.md).

| Product | Access and grain or join | Draft |
| --- | --- | --- |
| `galaxy_candidates` | TAP. Per Gaia `source_id`, with classification and characterization from several modules. | §9.1, pp. 663–664 |
| `galaxy_morphology_input_list` | TAP. Selection input by `source_id`, including `galaxy_probability`. The draft documents one input catalogue. | §9.2, p. 677 |
| `grav_lens_combination` | TAP. Multiplet-level information by `lens_source_id`; `components` gives the component indices for the displayed combination. | §9.3, pp. 678–679 |
| `grav_lens_component` | TAP. A component has its own `source_id` and a local `component_id` within its parent `lens_source_id`. `matched_source_id` carries the positional match to a Gaia source. | §9.4, pp. 681–683, 685 |
| `grav_lens_input_list` | TAP. Input catalogue entries linked by `source_id`; `catalogue_id` identifies a contributing input catalogue. | §9.5, pp. 687–688 |
| `grav_lens_observation` | TAP. Observations assigned to identified components. Join on component `source_id` or within a system by `lens_source_id` and `component_id`; `observation_id` is a within-component counter and `transit_id` supplies transit linkage. | §9.6, p. 689 |
| `grav_lens_outlier` | TAP. Discarded observations that could not be associated with a component. Group by `lens_source_id`; `transit_id` and `outlier_id` identify observation context. The draft refers to a component in the counter's description but supplies no component join column. | §9.7, p. 693 |
| `grav_lens_redshift` | TAP. Redshift estimates by `source_id`, which the draft explicitly relates to `grav_lens_component.matched_source_id`. | §9.8, p. 696 |
| `grav_lens_xp_mean_spectrum` | DataLink `MEAN_SPECTRUM_XP_GRAVLENS`. Internally calibrated continuous XP spectrum for a lens component, identified by component `source_id`. | §9.9, p. 702 |
| `qso_candidates` | TAP. Per Gaia `source_id`, with classifications and characterization from several modules and reference-frame inputs. | §9.10, p. 708 |
| `qso_morphology_input_list` | TAP. Morphological-analysis inputs by `source_id`, assigned to a specific input `catalogue_id` under a precedence order. Inclusion does not guarantee morphology parameters in the candidate table. | §9.11, pp. 723–724 |

**Use case — evaluate a candidate lens.** Start from the TAP multiplet and component tables by `lens_source_id`. Compare the assigned observations with the discarded observations, keeping the outlier records at system level. Join redshifts through `matched_source_id`. For continuous component spectra, pass the component `source_id` to the lens-specific DataLink product.

## Simulations

These TAP catalogues use simulation identifiers. Use the simulated `source_id` to relate the Gaia Object Generator observations to the corresponding truth population where a match exists. The long simulated ID encodes source type, sky region and a sequence, and the `gum_*` tables also expose `source_extended_id` (§14.1, p. 896; §§14.2–14.5 below).

| Product | Grain and role | Draft |
| --- | --- | --- |
| `gaia_source_simulation` | Per simulated source. Gaia Object Generator output with modeled observational uncertainties added to intrinsic quantities; provides realized values and uncertainties. | §14.1, p. 896 |
| `gum_galaxy` | Per simulated unresolved galaxy. Intrinsic quantities from the Gaia Universal Model Simulation. | §14.2, p. 902 |
| `gum_mw` | Per simulated Galactic star. Intrinsic quantities from the Gaia Universal Model Simulation. | §14.3, p. 906 |
| `gum_qso` | Per simulated QSO. Intrinsic quantities from the Gaia Universal Model Simulation. | §14.4, p. 913 |
| `gum_sn` | Per simulated supernova. Intrinsic quantities from the Gaia Universal Model Simulation. | §14.5, p. 917 |

## Solar System

SSO `source_id` values are negative by convention. Look up an object by its Minor Planet Center designation or number in `sso_source`, then use `source_id` for joins or product selection (§15.3, p. 935).

| Product | Access and grain or join | Draft |
| --- | --- | --- |
| `sso_source` | TAP. One row per object, with derived orbital or physical quantities. Use `source_id`; `number_mp` is an identification aid. | §15.3, pp. 935–942 |
| `sso_observation` | TAP. One row per single CCD observation within a transit, globally identified by the documented `observation_id`. `source_id` links the object and `transit_id` groups samples; transit-invariant values repeat across CCDs. | §15.1, pp. 921–922 |
| `sso_reflectance_spectrum` | TAP. Mean asteroid BP/RP reflectance and quality by `source_id`. The prose describes per-wavelength rows, while the declared wavelength, reflectance, error, and flag fields are arrays. Confirm the delivered row layout before expanding channels. | §15.2, pp. 933–934 |
| `sso_xp_epoch_spectrum` | DataLink `EPOCH_SPECTRUM_XP_SSO`. Transit-level sampled BP/RP flux on pseudo-wavelength grids. Retrieve by SSO `source_id` and compare using `transit_id`; multiple CCD observations can correspond to one spectral transit. | §15.4, pp. 943–944 |

**Use case — trace an asteroid from orbit to spectra.** Use TAP `sso_source` to identify the asteroid and retrieve its orbital information, then join `sso_observation` on `source_id`. Use `transit_id` to relate the CCD series to any downloaded epoch XP product. For mean reflectance, query `sso_reflectance_spectrum` and inspect `reflectance_spectrum_flag` for each wavelength channel; the draft gives 0 for good, 1 for potentially poor and 2 for compromised data (§15.2, p. 934).
