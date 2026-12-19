# Apsis scientific validation and selection effects

[Heiter et al., DR4-DPACP-245, arXiv:2612.04247v1](https://arxiv.org/pdf/2612.04247v1) (submitted, checked 2026-12-19). Section and figure numbers below refer to this version unless marked [#22, Palicio et al.](stellar-parameters.md). Appendix A defines acronyms. Use the data-model skill for release corrections and iron-field provenance. Validation residuals include reference errors and sample selection.

## Which metallicity?

- GSP-Phot fits XP for global `mh_gspphot` [M/H]. GSP-Spec provides a synthetic-grid RVS solution, its calibrated version and a separate observed-spectrum ANN estimate. **Authors recommend calibrated main parameters and abundances**, including `mh_gspspec_calib`. Reject calibrated α/Fe or individual abundances with missing raw counterparts even if calibrated values look plausible (§§2.4.2, 3.4, ESA #APabundanceNoRaw).
- [M/H] describes the model's overall metal scale. [Fe/H] measures log₁₀(Fe/H) relative to solar. Preserve the distinction between global `feh_gspspec`, iron lines and hot-star `feh_esphs`. For matching scales [Fe/H] = [Fe/M] + [M/H] (archive §§25.4.1, 25.4.6, #22 §2.3). Apply element flags and distinguish limits from detections. **Propagation advice** for a derived sum: add both variances and twice the covariance. Shared spectra and fitted atmospheres make independence uncertain. If covariance is unavailable, report sensitivity to assumed correlation. Avoid combining mixed calibration scales.
- **Benchmark caveat** (§2.4.2, Figs. 15–16). Among 150 FGK benchmark matches (140 HQ), calibrated Spec minus reference median and median absolute deviation are −0.03 and 0.11 dex for [M/H], about 0 and 0.13 dex for [Fe/H] where measured, −0.16 and 0.06 dex for [Mg/Fe]. **Fig. 15 compares [M/H] to benchmark [Fe/H] on its plotted axis**, despite global-metallicity language in the text. It cannot establish equality of the scales. Above 6000 K Spec temperatures are ~500 K low against these benchmarks, below 6000 K bias is small with ~100 K dispersion. §3.3 also warns of low hot-star [M/H] despite §2.4.2's overall assessment.

## External comparisons and sample definitions

**GSP-Phot minus survey**, §2.4.1, Fig. 14 (G < 18 as plotted). Each pair is median / plotted scatter, in K or dex.

| Reference | Teff | log g | [M/H] |
|---|---:|---:|---:|
| MWM DR19 | +127 / 466 | +0.12 / 0.22 | +0.17 / 0.27 |
| GALAH DR4 | +101 / 289 | +0.01 / 0.13 | +0.11 / 0.23 |

The DR4 BP instrument model improved metallicities relative to DR3. Below ~5500 K median metallicity differences reach ~0.2–0.4 dex across gravities. Against seismology (Fig. 12), log g discrepancies are below 0.1 dex on the main sequence (log g ≳ 3.5), generally below 0.3 dex for giants, with temperature/extinction errors affecting gravity. For pairs within 1.5 arcsec the authors advise screening corrected flux excess.

**GSP-Spec** (#22 §3.1, Appendix B, Figs. B.1–2). APOGEE DR17 and GALAH DR4 dominate the 39-catalogue calibration compilation (907,158 overlaps). Do not assume independent validation. For HQ with S/N > 100, calibrated metallicity offsets against MWM DR19 and GALAH are only ~0.02–0.04 dex. Raw MWM temperatures and GALAH give different assessments of calibration. Against APOKASC-3, gravity offset improves from −0.22 to −0.03 dex. For 5000–6000 K the temperature bias stabilizes near S/N 50, metallicity nearer 100. These comparisons provide no universal APOGEE-only or LAMOST metallicity correction. LAMOST in §2.4.5, Fig. 23 tests **Ca II activity** (correlations ~0.4, resolution-dependent), not iron.

## Metal-poor populations

For the `#22` App. D GS/MQ/HQ and App. E ANN selection definitions (and why `flags_gspspec` all-zero prefixes or DR3 cuts do not reproduce them), see [stellar-parameters.md](stellar-parameters.md) §2. Always require a measured value in the chosen metallicity scale before cutting (GS does not guarantee non-null `feh_gspspec`).

**Validation subsets in E44**

- **§3.3, footnote 13, Figs. 28–30**. Start with GS and require RVS S/N > 15, RUWE < 1.4, parallax/error > 5 and MARCS for XP. The 9,414,913 matches have G < 15.45. Calibrated Spec minus Phot gives the following differences. Gravity dispersion falls from 0.7 to 0.2 dex with calibration, while temperature and metallicity mean offsets become more negative.

| Statistic | Teff (K) | log g (dex) | [M/H] (dex) |
|---|---:|---:|---:|
| Mean / standard deviation | −66 / 401 | −0.05 / 0.20 | −0.18 / 0.51 |
| Median / robust standard deviation | −51 / 153 | −0.04 / 0.10 | −0.10 / 0.17 |

- **§3.4, Figs. 31–33**. For 100,000 random MQ stars, **Phot minus calibrated Spec** median is +0.1 dex with median absolute deviation 0.14 dex. Discrepancies increase toward low metallicity. The [M/H] < −1.2 map recovers a central concentration more clearly at G < 17 than G < 20 in XP and in MQ versus full RVS. With orbital circularity taken from Chandra et al., Phot biases the old radial population high and some circular orbits low. These tests establish population structure without measuring individual very-metal-poor purity or completeness.
- **Analysis advice**. Avoid a global −0.1 dex shift or a direct [Fe/H] threshold on [M/H]. Vary sample quality and threshold, compare within temperature, gravity, colour, extinction, magnitude and sky bins, and validate tail objects with independent spectroscopy. Report counts before and after matching. Near the plane beyond ~1.5–2 kpc luminous metal-poor giants may preferentially enter GS, then drop out of MQ/HQ at low S/N. Scanning-law arcs can mimic chemical structure (#22 §4.1).

## Hot, accreting and evolved stars

- **ESP-HS** (§§2.4.4, 3.2, 3.7, Figs. 26, 38–40). XP-only uses parallaxes and tracks, XP+RVS benefits from Paschen profiles and G < 14. The [Fe/H] fit starts solar with restricted exploration and weakens above 9000 K. Above 30,000 K Teff runs low and the gravity bias changes sign between external spectroscopy and cluster tests. With flags 0 or 1 (validation only, separate from the ESA adoption fix), ESP-HS minus Phot metallicity histograms shift by ~+0.3/+0.8/+1.1 dex for A/B/O. Fig. 40 labels the comparison [Fe/H] although Phot supplies [M/H]. Avoid treating these shifts as iron calibrations. Overestimated A0 can move variable F/A stars into B classifications with Teff too high by 3000–5000 K.
- **ESP-CS** (§3.2, Fig. 27). Accretion continuum violates the single photosphere assumption. ESP-CS minus Phot A0 mean / standard deviation changes from +0.06 / 0.17 mag below the paper's CTTS probability split of 0.1 to −2.14 / 1.76 mag above or at it.
- **FLAME** (§2.4.3, Figs. 17–19). DR4 removed the narrow solar metallicity prior. Wide pairs with both masses 0.8–1.5 solar, G < 15 and age uncertainty < 4 Gyr show only 87% (XP) and 89% (RVS) within three σ of the median age difference using half-interval uncertainties. Allow heavy tails or missing systematics. Against StarHorse, XP/RVS median age differences are −0.3/−0.6 Gyr with quoted spreads 1.0/1.3 Gyr. Similar inputs limit independence. RVS match counts disagree between text (631,871) and Fig. 19 (631,844).
- **Shared inputs** (§§3.5–3.6, Figs. 34–37, Table 3). More than 80% of 100,000 XP pairs of FLAME and Phot radii agree within 2%. Comparing FLAME from RVS to Phot in a different MQ sample gives median absolute deviations 5.7% in radius and 10.7% in mass, with more giants. Avoid independent inverse-variance averaging. In NGC 188 blue stragglers appear younger and binary-sequence objects older. Table 3 defines MAD as **mean** absolute deviation, unlike §3.4.

## Other Apsis validation checks

- **UGC** (§2.2.3, Figs. 4–5). Against ~530,000 SDSS DR17 galaxies, redshift differences have mean 0.002 and standard deviation 0.033, best below z = 0.35. Training required SDSS extinction < 0.5. High extinction can spuriously inflate redshift near mask edges. Crowded fields can suffer stellar contamination even outside masks.
- **TGE** (§2.3.1, Figs. 6–9). The level-9 optimal map uses adaptive pixels with at least four tracers. Cloud members can contaminate LMC/SMC sightlines. At high extinction magnitude-limited sampling can depress A0 relative to Planck AV, particularly at coarse resolution.
