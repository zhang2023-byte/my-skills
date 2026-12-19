---
name: gaia-dr4-science-recipes
description: Apply Gaia DR4 calibrations, selection cuts and uncertainty models to astrometry, photometry/XP, RVS, binaries, exoplanets, Apsis, variability, Solar System, galaxies and stellar populations.
---

# Gaia DR4 science recipes

Choose the reference for the analysis. For exact archive fields, units, bitmasks and table-specific errata, use the `gaia-dr4-data-model` schema CLI. For DR3/external joins or consolidation coverage, use that skill’s catalogue routing.

| Analysis question | Read |
|---|---|
| LMC parallax maps, core astrometry, parallax bias and spatial covariance, crowded fields, SEAPipe, nearest stars or bright-star VO sync | [Astrometry](references/astrometry.md) |
| Epoch flux errors, passbands, XP spectra or GSPC synthetic photometry | [Photometry and XP](references/photometry-and-xp.md) |
| RVS calibration, epoch masks, RV statistics or low-amplitude SB1 planet vetting | [Radial velocities](references/radial-velocities.md) |
| Ellipsoidal candidates, binary LIA, dormant black holes, NSS covariances and tools, brown-dwarf degeneracies or resolved-pair masses | [Binary orbits and masses](references/orbits-and-masses.md) |
| Astrometric planet cuts, candidate catalogue, RV-constrained/combined fits, host-star traps or occurrence rates | [Exoplanets](references/exoplanets.md) |
| Microlensing, LPVs, classifier scores, variability detection, scan-angle aliases, pulsators, planetary transits, symbiotics, flares, rotation, YSOs or alerts | [Variability and transits](references/variability-and-transits.md) |
| [M/H] vs [Fe/H], metal-poor tails, survey offsets, ESP-HS/ESP-CS, FLAME or UGC/TGE validation | [AP validation](references/ap-validation.md) |
| Apsis, extinction, DIBs, GSP-Spec flags/GS–MQ–HQ/calibrations, FLAME priors, emission-line flags or GBMS | [Stellar parameters](references/stellar-parameters.md) |
| Time delays, global proper motions, galaxies, QSO selection, redshifts, lenses or variable AGN | [Galaxies and AGN](references/galaxies-and-agn.md) |
| Star clusters, Magellanic Clouds or M31/M33 kinematics | [Clusters and Local Group](references/clusters-and-local-group.md) |
| SSO transit covariance, photometry, reflectance, epoch spectra or ephemerides | [Solar System](references/solar-system.md) |

Report archive coverage and validity separately from paper-specific cuts, with each denominator and applicability range. Check row presence, non-null value, pipeline validity and main-catalogue adoption. Select model rows before joining. For parallax-based inference check the origin, prior correction and covariance prescription in the astrometry reference.

For derivations, calibration grids, passbands, software, paper IDs or affected-source lists, use the [source and tool index](references/resources.md). Documentation 1.0 and 35 ESA issue anchors rechecked 2026-12-19.
