# Gaia DR4 Science Recipes — External Resources, Tools & Paper Index

Use this directory when you need full numeric lookup tables, ESA errata `source_id` attachments, official Python packages, or complete derivations beyond the condensed guardrails in this skill.

## 1. Official ESA Portal & Documentation

- **DR4 Release Portal**: https://www.cosmos.esa.int/web/gaia/data-release-4
- **DR4 Content Overview**: https://www.cosmos.esa.int/web/gaia/dr4
- **Documentation Release 1.0 (HTML)**: https://gea.esac.esa.int/archive/documentation/GDR4/
- **Documentation Release 1.0 (PDF)**: https://gea.esac.esa.int/archive/documentation/GDR4/pdf/GaiaDR4_documentation_1.0.pdf
- **Known Issues & 8 Errata ZIP Attachments**: https://www.cosmos.esa.int/web/gaia/dr4-known-issues
- **Auxiliary Data (Calibration Tables & Models)**: https://www.cosmos.esa.int/web/gaia/dr4-auxiliary-data
- **Official Software Tools**: https://www.cosmos.esa.int/web/gaia/dr4-software-tools
- **Archive TAP Service**: https://gea.esac.esa.int/tap-server/tap

## 2. Key Official Calibration Products & Software Tools

Fetch full numeric coefficient tables and code from the ESA Auxiliary Data and Software Tools pages above (slugs under `https://www.cosmos.esa.int/web/gaia/<slug>`):

| Domain | Official Resource / Tool Slug | Purpose |
|---|---|---|
| Astrometry | `dr4-parallax-bias-correction`, `dr4-survey-selection-function-toolkit`, `dr4-crowded-fields-multi-order-coverage-map`, `dr4-epochimage-formatting-and-visualisation` | Parallax bias model, selection function, crowded-field MOC (HEALPix order 12), epoch-image notebook; also `Gaia Source Update` |
| Photometry & XP | `dr4-passbands`, `dr4-coefficients-for-photometric-error-renormalization`, `gaiaxpy` | Final v3.5 vs v3.4 passbands, `AdditionalFluxError` tables, `GaiaXPy` external calibration / synthetic photometry / epoch pseudo-wavelength alignment |
| RVS | `dr4-radial-velocity-spectrometer-line-spread-functions` | Along-scan RVS LSF (combined-FoV and per-FoV) |
| NSS & Orbits | `dr4-nss-tools`, `dr4-binarys`, `dr4-auxiliary-ground-based-radial-velocity-data-and-solutions-for-non-single-star-processing` | Covariance reconstruction & orbit fitting (`NSS tools`), joint astrometry+RV (`BINARYS`), 572-system external RV ECSV |
| Variability | `dr4-python-tool-for-vari-rotational-modulation-and-flaring-stars` | Reproduce Gold/Silver/Bronze rotation tiers and flare segments |
| Apsis & Extinction | `dr4-extinction-law`, `dr4-dustapprox-photometric-extinction-conversion-tool` | 10-term extinction polynomial, `Dustapprox` outside polynomial grid, TGE HEALPix tools |
| Extragalactic | `dr4-qsoc-redshift-bias-correction` | 0.01-bin QSOC redshift bias table; GravLens XP tool |
| Solar System | `dr4-gaia-ephemeris-tool`, `dr4-time-transformation-HATT`, `dr4-solar-analogue-spectrum-from-sso` | `pyGaiaEphemerisReader`, OBMT/$T_G$/TCB HATT transforms, mean solar analogue spectrum |

## 3. The 27 A&A Gaia DR4 Special-Issue Papers (2026)

All `#1`–`#27` citations in this skill refer to these papers (DOI base `https://doi.org/10.1051/0004-6361/<id>`; `A&A PDF` denotes the audited copy, not absence from arXiv):

| # | Topic | DOI Suffix | Audited Source / arXiv |
|---:|---|---|---|
| 1 | Astrometric parallax bias & spatial covariance | `202661211` | A&A PDF |
| 2 | Extragalactic surface brightness profiles | `202661858` | A&A PDF |
| 3 | Core astrometric solution | `202662345` | `2612.03167` |
| 4 | RVS products overview | `202662452` | `2612.05093` |
| 5 | Epoch RVS spectra & radial velocities | `202662554` | `2612.04042` |
| 6 | RVS time-series statistics | `202662630` | `2612.02866` |
| 7 | Cepheids | `202662721` | `2612.03559` |
| 8 | Transiting exoplanets | `202662746` | `2612.03385` |
| 9 | Binary line-integral analysis (LIA) | `202662769` | `2612.02782` |
| 10 | Nearest-star dynamics (NSD) | `202662807` | `2612.03619` |
| 11 | Very bright star VO sync astrometry | `202662818` | A&A PDF |
| 12 | Dormant black-hole binaries | `202662927` | `2612.04279` |
| 13 | Magellanic Clouds, M31 & M33 | `202662982` | `2612.04025` |
| 14 | Open & globular star clusters | `202663009` | `2612.03738` |
| 15 | Bottom of the main sequence (GBMS) | `202663115` | `2612.03434` |
| 16 | Symbiotic stars | `202663133` | `2612.03528` |
| 17 | Apsis astrophysical parameters overview | `202663161` | `2612.04802` |
| 18 | Stellar magnetic activity, rotation & flares | `202663209` | `2612.02744` |
| 19 | Young stellar object (YSO) variability | `202663227` | `2612.03491` |
| 20 | General variability detection (GVD) | `202663243` | A&A PDF |
| 21 | Exoplanet astrometric orbits | `202663254` | `2612.02820` |
| 22 | GSP-Spec atmospheric parameters & abundances | `202663310` | `2612.03724` |
| 23 | Variable AGN (GLEAN2) | `202663405` | `2612.02681` |
| 24 | Brown-dwarf desert & multi-body degeneracies | `202663449` | A&A PDF |
| 25 | Resolved binaries & mass–luminosity calibration | `202663542` | `2612.03650` |
| 26 | Emission-line stars | `202663558` | A&A PDF |
| 27 | Crowded-field image analysis | `202663576` | `2612.03488` |

## 4. Submitted Performance Verification Supplements (Awaiting A&A DOI)

| ID | Topic | Status / Manuscript Date | Mirror / Source |
|---|---|---|---|
| `DPACP-292` | Exoplanet Candidate Catalogue (Sozzetti et al.) | Submitted to A&A (2026-11-30) | [IPAC Exoplanet Archive PDF](https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf) |
