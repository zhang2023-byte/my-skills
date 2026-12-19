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
| Astrometry | `dr4-parallax-bias-correction`, `dr4-survey-selection-function-toolkit`, `dr4-crowded-fields-multi-order-coverage-map`, `dr4-epochimage-formatting-and-visualisation` | Parallax bias model ([CU3 repo](https://github.com/esa/gaia-dr4-parallax-bias-correction/tree/ab787f24c2); reproduces unarchived `tentative_parallax_bias_used_in_processing` per `#1` App. G), selection function ([GaiaUnlimited](https://github.com/gaia-unlimited/gaiaunlimited/tree/bdea959a19) — verify release/target), crowded-field MOC (HEALPix order 12), epoch-image & [residual-image](https://github.com/dlh40/GaiaDR4ResidualImages/tree/30aa4759ed) notebooks; also `Gaia Source Update` |
| Photometry & XP | `dr4-passbands`, `dr4-coefficients-for-photometric-error-renormalization`, `gaiaxpy` | Final v3.5 vs v3.4 passbands, `AdditionalFluxError` tables, [GaiaXPy](https://github.com/gaia-dpci/GaiaXPy/tree/58f8da28fb) (supports DR3 & DR4 — record release) |
| RVS | `dr4-radial-velocity-spectrometer-line-spread-functions` | Along-scan RVS LSF (combined-FoV and per-FoV) |
| NSS & Orbits | `dr4-nss-tools`, `dr4-binarys`, `dr4-auxiliary-ground-based-radial-velocity-data-and-solutions-for-non-single-star-processing` | Covariance reconstruction & orbit fitting ([nsstools-dr4](https://gitlab.obspm.fr/gaia/nsstools-dr4/-/tree/4983d337)), joint astrometry+RV (`BINARYS`), 572-system external RV ECSV |
| Variability | `dr4-python-tool-for-vari-rotational-modulation-and-flaring-stars`, `dr4-papers-notebooks` | Reproduce Gold/Silver/Bronze rotation tiers and flare segments ([flare repo](https://github.com/elisadistefa/A-galactic-census-of-stellar-magnetic-activity/tree/18eda12e28) — verify `reference_model` 0/1 swap); [microlensing notebooks](https://github.com/wyrzykow/Gaia-DR4-microlensing-notebooks/tree/625803c556) |
| Apsis & Extinction | `dr4-extinction-law`, `dr4-dustapprox-photometric-extinction-conversion-tool`, `dr4-bolometric-correction-tool` | 10-term extinction polynomial, [Dustapprox](https://github.com/mfouesneau/dustapprox/tree/6aac0e4e4e) (record passband & extinction law), TGE HEALPix tools, [CU8 notebooks](https://github.com/gaia-dpac-cu8/gaia-dr4-notebooks/tree/2919f7c423/notebooks) (GSP-Spec flag decoder, CTTS, FLAME), [gaiadr4_bcg](https://gitlab.oca.eu/ordenovic/gaiadr4_bcg/-/blob/618ceff2/gdr4bcg/bcg.py) (pass all 4 inputs; defaults to passbands v3.5 and α-polynomial `calibration=True`—use `BolometryTable(mode='process')` for FLAME v3.4 passbands) |
| Extragalactic | `dr4-qsoc-redshift-bias-correction` | 0.01-bin QSOC redshift bias table; GravLens XP tool |
| Solar System | `dr4-gaia-ephemeris-tool`, `dr4-time-transformation-HATT`, `dr4-solar-analogue-spectrum-from-sso` | `pyGaiaEphemerisReader`, OBMT/$T_G$/TCB HATT transforms, mean solar analogue spectrum |

*Repository links point to inspected revisions; pin the package release used in analysis.*

## 3. Cited Gaia DR4 Papers (2026-12-19)

Unified index for all `#1`–`#27` and `E`-numbered citations used in this skill (DOI base `https://doi.org/10.1051/0004-6361/<id>`; `A&A PDF` denotes the initially audited copy; `E`-numbers use arXiv v1 except `E60`/`E87` v2 and `E13` v2).

| ID | Topic | DOI Suffix | arXiv / Source |
|---|---|---|---|
| `#1` / `E28` | Astrometric parallax bias & spatial covariance | `202661211` | A&A PDF |
| `#2` / `E26` | Extragalactic surface brightness profiles | `202661858` | `2612.16503` |
| `#3` / `E29` | Core astrometric solution | `202662345` | `2612.03167` |
| `#4` / `E40` | RVS products overview | `202662452` | `2612.05093` |
| `#5` / `E39` | Epoch RVS spectra & radial velocities | `202662554` | `2612.04042` |
| `#6` / `E42` | RVS time-series statistics | `202662630` | `2612.02866` |
| `#7` / `E62` | Cepheids | `202662721` | `2612.03559` |
| `#8` / `E50` | Transiting exoplanets | `202662746` | `2612.03385` |
| `#9` / `E36` | Binary line-integral analysis (LIA) | `202662769` | `2612.02782` |
| `#10` / `E13` | Nearest-star dynamics (NSD; v2 corrects 2 candidate orbits) | `202662807` | `2612.03619` |
| `#11` / `E56` | Very bright star VO sync astrometry | `202662818` | A&A PDF |
| `#12` / `E12` | Dormant black-hole binaries | `202662927` | `2612.04279` |
| `#13` / `E8` | Magellanic Clouds, M31 & M33 | `202662982` | `2612.04025` |
| `#14` / `E10` | Open & globular star clusters | `202663009` | `2612.03738` |
| `#15` / `E9` | Bottom of the main sequence (GBMS) | `202663115` | `2612.03434` |
| `#16` / `E73` | Symbiotic stars | `202663133` | `2612.03528` |
| `#17` / `E37` | Apsis astrophysical parameters overview | `202663161` | `2612.04802` |
| `#18` / `E80` | Stellar magnetic activity, rotation & flares | `202663209` | `2612.02744` |
| `#19` / `E46` | Young stellar object (YSO) variability | `202663227` | `2612.03491` |
| `#20` / `E43` | General variability detection (GVD) | `202663243` | `2612.05842` |
| `#21` / `E34` | Exoplanet astrometric orbits | `202663254` | `2612.02820` |
| `#22` / `E53` | GSP-Spec atmospheric parameters & abundances | `202663310` | `2612.03724` |
| `#23` / `E55` | Variable AGN (GLEAN2) | `202663405` | `2612.02681` |
| `#24` / `E15` | Brown-dwarf desert & multi-body degeneracies | `202663449` | `2612.06171` |
| `#25` / `E14` | Resolved binaries & mass–luminosity calibration | `202663542` | `2612.03650` |
| `#26` / `E38` | Emission-line stars | `202663558` | `2612.06096` |
| `#27` / `E25` | Crowded-field image analysis | `202663576` | `2612.03488` |
| `E2` | DR4 content and properties | `202663679` | `2612.06191` |
| `E11` | Time delays in lensed quasars | — | `2612.02659` |
| `E16` | Small-body dynamics & properties from epoch astrometry | — | `2612.04628` |
| `E17` | Asteroid families | — | `2612.04578` |
| `E18` | Classical pulsating stars | — | `2612.03531` |
| `E19` | Massive and intermediate-mass stars | — | `2612.04293` |
| `E20` / `DPACP-292` | Exoplanet Candidate Catalogue (IPAC 2026-11-30 = arXiv v1) | — | `2612.15775` |
| `E21` | LMC parallax and 3D geometry | — | `2612.14073` |
| `E22` | Global patterns in quasar proper motions | — | `2612.06165` |
| `E23` | Deblending RVS spectra (`DR3-DPACP-154`) | — | `2612.06128` |
| `E24` | Drift-scan effects in Gaia PSF | `202558618` | `2602.20906` |
| `E27` | Sources around quasars for strong lensing | — | `2612.05683` |
| `E32` | Catalogue validation | — | `2612.02792` |
| `E33` | Astrometric binaries | — | `2612.04623` |
| `E44` | Scientific validation of astrophysical parameters (`DPACP-245`) | — | `2612.04247` |
| `E47` | Microlensing events (photometry, astrometry, lens masses) | `202663049` | `2612.04044` |
| `E48` | Long Period Variables | — | `2612.06074` |
| `E51` | Supervised classification of variable sources | — | `2612.02893` |
| `E54` | Compact companions via large-amplitude ellipsoidal modulation | — | `2612.27483` |
| `E58` | Single-lined spectroscopic binaries & multiple systems | — | `2612.07386` |
| `E60` | Small Solar System body physical properties (G/BP/RP) | — | `2612.05482` |
| `E61` | All-sky RR Lyrae sample | — | `2612.03525` |
| `E63` | Pre-main-sequence oscillators | — | `2612.03994` |
| `E66` | BP/RP calibrations and catalogue | — | `2612.18888` |
| `E67` | Source environment analysis (SEAPipe) | — | `2612.03779` |
| `E68` | Diffuse light imaging | — | `2612.03891` |
| `E69` | Synthetic photometry from BP/RP spectra (GSPC) | — | `2612.05304` |
| `E70` | External calibration of BP/RP spectra | — | `2612.03817` |
| `E72` | Monitoring the Basic Angle | — | `2612.07907` |
| `E76` | Neural-network organization of 100M variable sources | — | `2612.03624` |
| `E77` | Astrometric processing of resolved pairs | — | `2612.05719` |
| `E79` | MACCHININOS cascade classification on variable stars | — | `2612.05281` |
| `E81` | AVU/BAM in first 66 months | — | `2612.03612` |
| `E85` | Stellar masses and ages from FLAME | `202661086` | `2607.00264` |
| `E87` | Performance analysis of extragalactic classifications (DSC) | `202658965` | `2605.23388` |
