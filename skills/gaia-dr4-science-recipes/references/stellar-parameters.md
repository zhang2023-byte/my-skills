# Stellar Parameters, Chemistry, Emission-Line & Low-Mass Stars

Covers Apsis overview (`#17`, 202663161), GSP-Spec (`#22`, 202663310), emission-line stars (`#26`, 202663558), and bottom of the main sequence (`#15`, 202663115).

## 1. Apsis Overview & Four Release Bugs (`#17`)

- **Architecture**: 23 Apsis product tables (classifications for ~2B sources, atmospheric/evolutionary parameters for up to ~1B, abundances for millions). Always record which module and input spectrum (XP vs. RVS) produced each parameter; applicability boundaries depend strongly on spectral type (below ~3,000 K, RVS constrains `[M/H]` and $\log g$ poorly).
- **GSP-Phot high-extinction filter** (`#17` §5.2): For nearby stars with spuriously high extinction, filter on `ap_xp.logposterior_gspphot > -15000` (more conservatively `> -10000`). Note this also affects downstream FLAME parameters.
- **Confirmed release bugs & caveats** (`#17` §5.3; §16.4, §19.19.2, ESA Known Issues):
  1. **Epoch timestamps**: `ap_rvs_epoch.observation_time` and `ap_xp_epoch.observation_time` store **OBMT ns** (approximate TCB days since JD 2455197.5: $(2457023.75 - 2455197.5) + (\mathrm{OBMT}/2.16\times 10^{13} - 1717.6256)/4$, or match `(source_id, transit_id)` in XP/RVS DataLink spectra for barycentric times).
  2. **Zeroed UCD epoch Hα**: `ap_xp_epoch.ew_espucd_halpha*` are zeroed—restore from ESA's 355,690-row epoch supplement (also OBMT ns); validation also cautions on ESP-UCD Hα pEW fainter than $G_{\rm RP} > 15.5$.
  3. **Residual calibrated abundances**: In `ap_chem` and `ap_rvs`, require raw abundance `IS NOT NULL` before using `*_calib`.
  4. **Incomplete `ap_emission` & wrong `ap_hot` adoption**: Join ESA's 77,437-row ESP-ELS supplement on `source_id` (3,035 emission-line candidates, 28 carbon stars). For 71,213 sources with `gaia_source.ap_origin = 'ap_hot'` and `ap_hot.flags_esphs <> '0'`, recover parameters from `ap_xp.*_gspphot` (`#IncorrectAPsinGS`, replacing `user_dr4rc3` with `gaiadr4`).
  5. **Extinction law, DIBs & offline tools**: Evaluate ESA's 10-term polynomial (`dr4-extinction-law`) for $k = A_{\rm band}/A_0$ ($3500 < T_{\rm eff} < 10\,000\text{ K}$, $0.01 < A_0 < 20$, solar `[M/H]`; $k_{G_{\rm RVS}} = 0.5385$) or use `Dustapprox` (`dr4-dustapprox-photometric-extinction-conversion-tool`) outside that grid; use TGE tools for HEALPix levels 6–11. In `interstellar_medium_params`, stacked DIB spectra show a continuum-normalization offset, so quoted EW errors are likely underestimated (§19.19.2). For ESP-CS, compute the classical T Tauri probability offline with ESA's official estimator (`0.1` was a diagnostic threshold; probability is absent from the archive).
- **Column-name caution**: `#17` prose links contain 10 non-archive spellings (e.g., `ap_hot.processmode_espels` vs. `ap_hot.processmode_esphs`; `ap_xp.spectraltype_espels_flags` vs. `ap_xp.flags_espels_spectraltype`). Verify against `gaia-dr4-data-model` (`references/release_errata.md`) or live TAP headers.

## 2. GSP-Spec Atmospheric Parameters & Abundances (`#22`)

- **Coverage**: ~35M stars (95% in $2 < G < 15.25$), RVS resolution ~11,500, reference grid upper limit **$T_{\rm eff} = 14\,000\text{ K}$** (late B-type; hotter OB stars fall outside the grid and require external spectroscopy), 21 chemical species including Fe I and Fe II.
- **Published 0-indexed `flags_gspspec` layout** (`#22` §5, Tables F.4–F.5; §25.4.6): Applies to `ap_rvs.flags_gspspec` (note `ap_rvs_epoch.flags_gspspec` docs still list 1–39):
  - **0–11**: Broadening/RV biases (first 6; broadening flags apply at S/N $< 15$), noise, extrapolation, `negFlux`, NaN flux, emission lines, null flux error. Simple all-zero atmospheric prefix (`#22` §5.3, chars `0–11 == '000000000000'`, ~3.2M stars) is **not** identical to the `#22` App. D GS/MQ/HQ samples below (nor are DR3 recipes).
  - **12–15**: `validVbroad` (12 — **not** `KMgiantPar` as in epoch docs!), `variabilityFlag` (13), `Mflag` (14; `9` = max flux uncomputable), `loggCalibFlag` (15: `0` polynomial, `1` astrometric, `2–4` asteroseismic by Mahalanobis distance).
  - **16–41**: 13 element flag pairs (`UpLim`, `Uncer`) in order: N, Mg, Si, S, Ca, Ti, Cr, Fe, FeII, Ni, Zr, Ce, Nd.
  - **42–57**: 8 additional element flag pairs: Al, Cl, Hf, K, Na, P, Sr, Sm.
  - **Live TAP sampled string lengths (59 / 60 chars)**: Sampled live TAP rows return **59 chars** for `ap_rvs.flags_gspspec` and **60 chars** for `ap_rvs_epoch.flags_gspspec` (epoch doc still lists only 1–39). Decode merged and epoch strings separately and preserve the full raw string without truncating or assuming trailing-character meanings.
- **Official GS/MQ/HQ paper samples** (`#22` App. D, doc §16.3.4.7; note E44 §2.4.2 mispoints to App. C — paper samples, not mandatory archive cuts). Let $T, g$ be calibrated `teff_gspspec_calib`, `logg_gspspec_calib`:
  - **GS** (32,130,497): `mh_gspspec_calib <= 0.75 AND (logg_gspspec_calib >= 3.6 OR teff_gspspec_calib >= 4150 OR (logg_gspspec_calib <= 2.4 AND teff_gspspec_calib >= 3800))`. GS does not require non-null `feh_gspspec`—require a measured value in the chosen scale before cutting.
  - **MQ** (9,503,176): GS plus $T > 3500\text{ K}$, $0 < g < 5$, calibrated errors $< 375\text{ K}$ / $0.5\text{ dex}$ / $0.25\text{ dex}$ ($T, g, \text{[M/H]}$; archive exposes percentiles e.g. `mh_gspspec_{lower,upper}_calib`—verify error convention before replicating counts), $(T \ge 3800 \text{ or } g \le 3.5)$, $(T \ge 4150 \text{ or } g \le 2.4 \text{ or } g \ge 3.6)$, each `vradT/G/M < 2`, `fluxNoise < 4`, `extrapol < 3`, `Mflag < 3`, and at S/N $< 15$ each `vbroadT/G/M < 2`.
  - **HQ** (4,674,293): MQ plus zeros for `vradT/G/M`, `fluxNoise`, `NegFlux`, `nanFlux`, `emission`, `nullFluxErr`, and (at S/N $< 15$; missing S/N is not a pass) `vbroadT/G/M`.
  - **ANN** (`#22` App. E). GS requires non-null `teff_gspspec_ann`, `logg_gspspec_ann`, `mh_gspspec_ann` and `alphafe_gspspec_ann`. The authors describe ANN MQ as the App. D MQ condition excluding `Mflag`. Their $\ne 9$ shorthand refers to a 12-character flag string (§25.4.6). Comparing the whole field to a number fails in TAP. A string without 9 can still have `vradM = 2` (position 6), violating the MQ cut. Exact ANN MQ replication remains unverified. HQ further requires $v_{\rm broad}<15\,\mathrm{km\,s^{-1}}$. Above ~7000 K the training set can induce a spurious gravity trend.
- **Abundance screening & 2D calibration** (`#22` §§3.1, 5.3): Filter atmospheric parameters first, then require per-element `XUpLim <= 1` and `XUncer <= 1` as a starting gate. Calibration polynomial: $\Delta X = \sum_{n=0}^5 \sum_{m=0}^5 C_{n,m} t^n (\log g)^m$ with $t = T_{\rm eff}/(5750\text{ K})$ (`[M/H]` and `[\alpha/Fe]` depend on broadening bins; single elements set $m > 0$ terms to 0). Elements with $Z > 38$ have sparse literature validation.

## 3. Emission-Line Stars (`#26`)

- **Two complementary pipelines** (`#26` §§1–5): RVS detects Ca II triplet / Paschen emission per transit (846–870 nm, $G_{\rm RVS} \lesssim 13$); Apsis ESP-ELS detects Hα in mean BP/RP spectra ($G \lesssim 18.25\text{–}18.3$, ~343.8M pEW measurements). Overlap is small: 2,132 common, 10,033 RVS-only, 34,549 Apsis-only. ESP-ELS favors OBA stars; RVS has substantial carbon-star false positives from molecular bands and noise.
- **Three-step RVS emission / RV invalidation chain** (`#26` §§2.1–2.2, 5.5):
  1. Per transit: requires $\ge 2$ valid CCDs; if $\ge 2$ CCDs have `els_probability >= 0.5`, `emission_lines = True` and that transit's RV is nulled. (Single valid CCD leaves `emission_lines = False` by default.)
  2. Source level: if `all_source_rvs.fraction_emission_lines > 0.4`, all remaining epoch RVs and source RV are nulled, and the **mean RVS spectrum is published in the barycentric frame** (verify reference frame before stacking/measuring RV).
  3. Post-processing: relaxed criteria + visual inspection set RV invalid bit 3 on 9,561 sources (up from 2,607).
- **Apsis Hα & class flags** (`#26` §§3.1–3.3, 5.3.2): DR4 publishes `ap_xp.ew_espels_halpha` and `ew_espels_halpha_model` separately (residual $R_\alpha = \mathrm{pEW} - \mathrm{pEW}_{\rm model} < 0$ indicates emission; unreliable below ~5,000 K). `ap_xp.flags_espels_halpha` is **identically `'0'`** in DR4—cannot be used for quality filtering. For `ap_emission.classlabel_espels`, use `flags_espels_classlabel <= 2` for Be/T Tauri; Herbig candidates already suffer significant LPV contamination at flag $\ge 2$.

## 4. Bottom of the Main Sequence (GBMS, `#15`)

- **PV tables** (`#15` §§2–3, App. A; §§25.11.6–8): `gbms`, `gbms_multiples`, `gbms_selection_function` (and `nss_resolved_pair_supp`). Pre-selected via $Q_G \equiv M_G + A_G \approx G - 5\log_{10}(r_{\rm med}/\mathrm{pc}) + 5 > 9.5$ (includes brown dwarfs; extinction moves stars across the boundary). Paper analyzes 89,284,316 full / 37,866,930 abridged sources (`gbms.abridged`, `gbms.clean`, `gbms.from_nss`).
- **Release quirks & selection function** (`#15` §§2.1, 3, App. A):
  - Some NSS parallaxes were missing from `gaia_source`; the released `gbms` catalogue restores **89,872** sources (`from_nss = True`) that are excluded from `#15`'s published statistics.
  - Missing DR3 cross-matches in `gbms` use sentinel `gbms.dr3_source_id = -9223372036854775808`—map to `NULL` before cross-release joins (`#PVPgbms_negativevalues`).
  - Combine total completeness via $\mathcal{S}_{\rm tot}(\ell,b,G) = \mathcal{S}_{\rm Gaia}(\ell,b,G)\,\mathcal{S}_{\rm sample}(\ell,b,G)$, and recompute completeness if applying extra quality cuts.
  - Note spelling discrepancy: `#15` §5.3 writes `vari_flaring_star.flare_g_amplitude` (singular) vs. release 1.0 `flares_g_amplitude` (plural array).

## 5. FLAME inference and massive stars

For survey offsets, metallicity tails, extinction degeneracy and FLAME validation read [Heiter et al. (E44)](ap-validation.md). Check the data-model errata before interpreting consolidated `mh`.

- **FLAME** (E85 §§2.1–2.2, 7.1). Separate bolometric luminosity from model-dependent mass and age. DR4 Algo2 uses SPInS-style Bayesian inference on solar-scaled BaSTI tracks with luminosity, [M/H], temperature and gravity, a Salpeter IMF and uniform age prior over 0–13.8 Gyr. Inspect edge accumulation before interpreting a population age distribution. Do not reuse DR3 solar-prior mass corrections.
- **Mixture & bolometric corrections** (E85 §2.2.2, Eqs. 5–6). For non-zero $a = [\alpha/\mathrm{Fe}]$, FLAME approximates the equivalent track metallicity as $[\mathrm{M/H}]_\alpha \approx [\mathrm{Fe/H}] + 0.208\,a^2 + 0.655\,a$ for the adopted Caffau mixture (the linear $0.76\,a$ term is an alternative approximation). This is a track conversion, not a universal inverse calibration of XP metallicity—avoid applying it twice. In `gaiadr4_bcg` (see [resources.md](resources.md) §2), `calibration=True` applies an α-dependent polynomial and defaults to public v3.5 passbands; use `BolometryTable(mode='process')` for FLAME v3.4 production passbands.
- **Input uncertainty** (E85 §7.1). Before bolometric correction the Spec branch adds 60 K, 0.1 dex and 0.1 dex in quadrature to temperature, gravity and metallicity uncertainties respectively. Phot stretches correlated MCMC samples about their means. These are internal treatments, not extra floors to add to published mass errors.
- **Massive stars** (E19 §§3.1–3.2). Half the robust RV amplitude is a variability diagnostic. It need not equal orbital K. RV availability and validity condition the spectroscopic binary fraction. Model that selection before comparing spectral classes.
