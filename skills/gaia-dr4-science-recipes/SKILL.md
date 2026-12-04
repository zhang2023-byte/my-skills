---
name: gaia-dr4-science-recipes
description: Gaia DR4 science analysis recipes, calibration formulas, selection caveats, error propagation, official tools, and known release bugs from the 27 A&A DR4 special-issue papers, ESA Documentation release 1.0, and all 35 ESA Known Issues. Use when correcting DR4 parallaxes or spatial covariances, renormalizing epoch photometry or analyzing XP/GSPC spectra, filtering RVS/epoch radial velocities or binaries/exoplanet orbits, decoding GSP-Spec/Apsis or emission-line flags, analyzing variability/transits/flares, Solar System objects, crowded fields, extragalactic/AGN catalogues, clusters, or Local Group kinematics.
---

# Gaia DR4 Science Recipes

Practical analysis workflows, calibration formulas, selection boundaries, official tool pointers, and release caveats distilled from **Gaia DR4 Documentation release 1.0** (2026-11-30), all **35 official ESA Known Issues**, and the **27 A&A Gaia DR4 special-issue papers** (2026; full index in [resources.md](references/resources.md)).

## Boundaries

- Condensed guardrails and equations—not a substitute for full derivations, runnable pipelines, or non-Gaia astrophysics models (Galactic potentials, distance priors, external surveys).
- Does **not** bundle numeric lookup tables (parallax covariance/spline grids, `AdditionalFluxError` tables, passband curves, GSP-Spec calibration polynomials, QSOC bins) or ESA errata `source_id` lists. Frozen at **Documentation release 1.0 (2026-11-30)** and **35 ESA Known Issues (verified 2026-12-04)**; does not cover post-2026-12-04 literature or notices.
- Fetch official tables, errata ZIPs, and Python packages—or consult the original paper—via [resources.md](references/resources.md) when implementing full calibrations or vetting high-impact targets.

## Workflow & Completion Standard

1. **Route by domain**: Load the matching file(s) from the Domain Router below before writing queries, filters, or error-propagation code.
2. **Verify schema & errata**: Pair this skill with `gaia-dr4-data-model` (release 1.0 `query_schema.py` + `references/release_errata.md`) to confirm exact `table.column` spellings, units, TAP metadata, and bitmasks.
3. **Separate archive validity from paper cuts**: Report counts and denominators separately for (a) archive coverage/validity flags and (b) science-specific cuts; preserve thresholds with their stated applicability domain.

## Cross-Domain Guardrails

- **Per-source parallax bias & covariance**: Subtract per-source signed `tentative_parallax_bias` ($\varpi_{\rm corr} = \varpi - Z$) on core astrometric solutions only. Leave already-corrected specialty tables (`nearest_stars_dynamics`, `resolved_pair_orbit`) uncorrected a second time. When propagating the published residual spatial covariance model, omit the bias-fit covariance $V_Z$ to avoid double-counting.
- **Presence ≠ validity & consolidation gaps**: Check four distinct gates—row presence, non-null value, pipeline validity/invalid-reason flag, and `gaia_source` adoption (`*_origin`). `gaia_source` requires both eligible astrometry and photometry (~9M good-astrometry and ~41M good-photometry sources are excluded; check `all_source_*`). `all_source_flags.has_epoch_rv` is `True` for ~296.5M sources while only ~40.5M have valid epoch RVs.
- **Multi-row & supplementary tables**: Query `nss_*_supp` rerun tables alongside primary NSS tables (they lack `all_source_flags.non_single_star` bits and `nss_epoch_flags`). Select model/solution rows explicitly before joining on `source_id`. For external catalogues, bridge via `dr3_neighbourhood` to DR3 `*_best_neighbour` (DR4 ships no external cross-match tables).

## Domain Router

Load only the reference(s) matching the user's task:

| Science Task / Domain | Sources Covered | Reference |
|---|---|---|
| Core 6p astrometry, consolidation, DR3 cross-match, parallax bias & covariance, SEAPipe, crowded fields, NSD, bright-star VO sync | `#1, #3, #10, #11, #27`, §3/7–10/18–21 | [astrometry.md](references/astrometry.md) |
| Epoch photometry error renormalization, v3.5 passbands, mean/epoch XP spectra, GSPC synthetic photometry, `GaiaXPy` | §5, §18.4, §19.10, ESA portal | [photometry-and-xp.md](references/photometry-and-xp.md) |
| RVS pipeline, magnitude/Teff cliffs, mean RVS S/N, LSF convolution, epoch RVS/RV invalid bits, 47 time-series statistics | `#4, #5, #6`, §6, §18.4, ESA portal | [radial-velocities.md](references/radial-velocities.md) |
| Binary LIA, transit-bootstrap vetting, NSS caveats/bit 40/`*_supp`, exoplanet orbits, brown-dwarf desert, resolved binaries, `NSS tools`/`BINARYS` | `#9, #12, #21, #24, #25`, §11, §19.7 | [orbits-and-masses.md](references/orbits-and-masses.md) |
| GVD, scan-angle thresholds, Cepheids, transiting exoplanets, symbiotics, flares/rotation, YSOs, LPVs, science alerts, `gaia_gap` | `#7, #8, #16, #18–20`, §5.8, §15, §19.16/20 | [variability-and-transits.md](references/variability-and-transits.md) |
| Apsis overview & bugs, extinction law/`Dustapprox`, DIBs, GSP-Spec flags & 2D calibrations, emission-line stars, GBMS | `#15, #17, #22, #26`, §16, §19.19 | [stellar-parameters.md](references/stellar-parameters.md) |
| Extragalactic morphology, pure QSO/galaxy ADQL, QSOC redshift bias, gravitational lenses, variable AGN (GLEAN2) | `#2, #23`, §14, §17, §24.15 | [galaxies-and-agn.md](references/galaxies-and-agn.md) |
| Magellanic Clouds (`lmc_smc_members` defects), M31/M33 kinematics, open & globular star clusters | `#13, #14`, ESA Known Issues | [clusters-and-local-group.md](references/clusters-and-local-group.md) |
| Solar System astrometry/transit covariances, SSO photometry, 16-band reflectance & epoch XP, `pyGaiaEphemerisReader`/HATT | §12, §19.13, §24.9–10, ESA portal | [solar-system.md](references/solar-system.md) |
| Official ESA URLs, calibration tables, software tools, and `#1`–`#27` A&A paper DOI index | ESA Portal + 27 papers | [resources.md](references/resources.md) |
