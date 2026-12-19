# Solar System Objects (SSO)

Covers official Gaia DR4 Documentation release 1.0 (§12 Solar System Objects, §19.13 SSO validation, §24.9–24.10 PV) and ESA portal ephemeris/time-transformation tools (`dr4-gaia-ephemeris-tool`, `dr4-time-transformation-HATT`, `dr4-known-issues`).

## 1. Astrometry, Covariances & Orbit Fitting

- **Gaia-centred geometry** (§12.3.3): Reported `sso_observation` coordinates are Gaia-centred, ICRS-oriented directions to the **photocentre** with stellar aberration removed. Orbit fits must still model finite-distance solar light deflection, object-to-Gaia light travel time, and photocentre–centre-of-mass offset using the archived Gaia state vector at each CCD epoch.
- **Transit-level covariance matrix** (§12.3.4 Eq. 12.15, §12.4.2): Fit CCD positions grouped by transit. Build each CCD's random $(\alpha^*, \delta)$ covariance from its random errors and correlation, then **add the transit's systematic covariance to every CCD block in that transit, including off-diagonal blocks**; treat distinct transits as independent. Diagonal weighting throws away along-scan precision, while treating systematic errors as independent per CCD overweights the transit. Use published astrometric outcome codes to trace missing CCDs.
- **Units, sentinels & duplicates** (`#PhaseAngleSSOradians`, `#Asteroid433Erosduplicated`, §25.16):
  - `sso_observation.phase_angle` is in **radians** despite `deg` in the heading and live TAP—multiply by $180/\pi$ for degrees.
  - `sso_source.n_observations_fit = -1` is a sentinel for no fitted orbit.
  - `(433) Eros` appears twice under `source_id = -4284962966`; keep `n_observations = 329`.
- **Orbit validation & external checks** (§12.4.6): DR4 orbits use TCB-compatible timescales/lengths. Convergence alone does not rule out short-arc false solutions (validation sample used $\sigma(a)/a < 10^{-7}$, ~215k orbits, vs. ~295k at $< 10^{-4}$). Note JPL solutions incorporating Gaia FPR astrometry share inputs with DR4 and are not independent validation.
- **PV tables** (§24.9–24.10): Use `asteroid_family_proper_elements` for dynamical families; for `astrometric_satellite_detections` / `astrometric_satellite_phys_model`, retain alternative equal-significance solutions per object; `onboard_sso_af_detection` uses a preliminary attitude that dominates positional uncertainty.

## 2. Photometry, Reflectance & Epoch XP Spectra

- **Do not re-apply stellar error renormalization** (§12.3.6, Tables 12.5–12.7): Released SSO $G$, BP, and RP transit-flux uncertainties already include their magnitude- and band-dependent extra variance—never apply the stellar epoch-photometry renormalization on top.
- **Mean reflectance spectra** (§12.3.8–12.3.9, §12.4.4–12.4.5): `sso_reflectance_spectrum` combines $\ge 3$ valid transits into 16 bands normalized at 550 nm. Check per-band `reflectance_spectrum_flag` (`0` = good, `1` = inspect, `2` = omit). Validation S/N omits 360, 400, 970, and 1010 nm—inspect edge-band errors before inferring UV slopes or band depths. Gaia taxonomic classes are unsupervised clusters with membership probabilities; consult overlap confusion matrices before mapping to Tholen/SMASS/DeMeo classes.
- **Epoch XP spectra** (§19.13.4): Join `sso_xp_epoch_spectrum` to `sso_source` on negative `source_id` to recover MPC numbers. Align exposures in pseudo-wavelength, preserve BP/RP nulls separately, and check masks per spectrum (10–15% of SSO samples are typically masked; most transits of the 102 comets lack spectra or pseudo-wavelengths).

## 3. Official Ephemeris & Time Tools

- **`pyGaiaEphemerisReader` & HATT** (`dr4-gaia-ephemeris-tool`, `dr4-time-transformation-HATT`): Load DR4 ORB2, HATT, INPOP19a, or natural-satellite ASCII ephemerides matching timescale and validity interval. HATT transforms between OBMT, $T_G$, and TCB; add source-dependent light travel time when a barycentric arrival time is needed.
- **Solar analogue spectrum** (`dr4-solar-analogue-spectrum-from-sso`): Use ESA's distributed mean solar analogue (retaining the BP–RP instrumental transition) to reproduce Gaia's asteroid reflectance normalization.

## 4. Checks from small-body papers

- **Orbit fitting** (E16 §2, Figs. 2–3 and E32 §11). Check residuals by magnitude after fitting with transit covariance. Bright-object random errors can be underestimated by up to roughly a factor two. Test sensitivity there rather than rescaling the entire covariance. Search both asteroid and comet categories for ambiguous objects.
- **Families** (E17 §3.3, App. B). `asteroid_family_proper_elements` retains solutions with proper eccentricity above unity. Exclude these from physical clustering. Inspect spectra individually before using taxonomic outliers to reject membership.
- **Colours** (E60 Table 4, Fig. 15). Linear phase slopes are in mag/radian. For simultaneous reduced magnitudes with slopes β, compare BP−RP at common phase by subtracting (β_BP − β_RP) × (phase − reference phase) in radians. This derived correction assumes the fitted linear regime and cancellation of rotational modulation.
