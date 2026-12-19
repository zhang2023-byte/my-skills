# Photometry, XP Spectra & Synthetic Photometry (GSPC)

Covers official Gaia DR4 Documentation release 1.0 (§5 Photometry & XP, §18.4 Consolidation, §19.10 XP validation) and ESA portal calibration products (`dr4-passbands`, `dr4-coefficients-for-photometric-error-renormalization`, `GaiaXPy`, `dr4-known-issues`).

## 1. Photometry Consolidation, Passbands & Epoch Error Renormalization

- **Separate G vs. colour origins** (§18.4.1): Track `gaia_source.g_photometry_origin` and `gaia_source.colour_origin` independently—variable-star modules can replace $G$ without replacing colour, while BP and RP are replaced together (RR Lyrae takes precedence over Cepheid; `all_source_astrometry` as G origin denotes IDU uncalibrated fallback).
- **Two-way `unreliable_g` check** (`#FlagUnreliableGPhotometry`): When `g_photometry_origin = 'all_source_photometry'`, check **both** `gaia_source.unreliable_g_photometry` (~9M main-table-only warnings from $<10$ G CCD obs) and `all_source_photometry.unreliable_g` (~33k PhotPipe-only warnings where intended fallback was `all_source_astrometry.raw_g_mean_mag`).
- **Epoch flux error renormalization** (`dr4-coefficients-for-photometric-error-renormalization`): For DR4 stellar epoch photometry, look up `AdditionalFluxError` by band (`BP`, `RP`, `G-CCD`, or `G-FoV`) and magnitude (interpolating between tabulated centres and clamping outside the grid), then combine in flux space via `hypot(flux_error, AdditionalFluxError)`. **Do not re-apply** to CU7 variability tables (already applied internally) or to SSO photometry (`solar-system.md` §2).
- **Final v3.5 vs. intermediate v3.4 passbands** (`dr4-passbands`): When comparing archived DR4 magnitudes against synthetic magnitudes on the final v3.5 passband system, add **+0.0036 mag** to archived $G$, **+0.0060 mag** to $G_{\rm BP}$, and **0 mag** to $G_{\rm RP}$ (leave integrated photoelectron fluxes unchanged). Use intermediate v3.4 passbands only to reproduce CU8 bolometric corrections or pipeline simulations.

## 2. Mean & Epoch BP/RP (XP) Continuous Spectra

- **Mean XP spectra & covariance conditioning** (§19.10.1, §19.10.4): Preselect targets with `xp_summary` and retrieve `xp_continuous_mean_spectrum` (51 BP + 55 RP basis coefficients). Reconstruct coefficient covariance matrices from published errors and correlations, and **check matrix conditioning before inversion**—~1% of sources have severely ill-conditioned or numerically singular covariances (magnitude-dependent). Sharp spectral features near band edges can be smoothed.
- **Epoch XP spectra & crowding** (§5.3.1, §5.3.4, §19.10.3):
  - Distinguish window **blending** (neighbour inside the window, which DR4 attempts to deblend) from **contamination** (external flux leaking in, left untreated); inspect `xp_epoch_crowding` per transit, noting neighbours absent from the input scene evade both diagnostics.
  - Epoch XP spectra are only partially calibrated and retain transit-to-transit response and LSF variations; restrict direct physical SED fits to externally calibrated products.
  - Inspect four-sample **charge-injection features** that `xp_epoch_spectrum.{bp,rp}_masked_samples` can miss.
- **Official tool — `GaiaXPy`** (`cosmos.esa.int/web/gaia/gaiaxpy`): Evaluates internal BP/RP coefficients in pseudo-wavelength, externally calibrates onto wavelength grids, generates synthetic photometry, and applies the **CCD row/gate pseudo-wavelength alignment correction** when comparing epoch and mean XP spectra. Always select DR4 calibration for DR4 coefficients.

## 3. Synthetic Photometry (GSPC)

- **Standardization & S/N cuts** (§5.7): Use standardized `synthetic_photometry_gspc` bands strictly within their colour/magnitude calibration domains. A `NULL` magnitude with band flag `1` lies inside the domain but failed S/N (standard bands require $\mathrm{flux}/\sigma > 30$; Johnson $U$ and SDSS $u$ require $> 20$; inclusion requires $\ge 30$ BP and $\ge 30$ RP observations).
- **Release caveats** (`#SynthPhotCompleteness`, `#SynthPhotMissingPhotometricSystems`, `#SynthPhotPossibleContamination`):
  - Archived JKC $B$ erroneously restricted to $\mathrm{BP}-\mathrm{RP} \in [0.5, 2.8]$ instead of $[-0.5, 2.8]$—use the external complete JKC catalogue for blue standards.
  - Archive GSPC includes only JKC, SDSS, and HST ACS/WFC; Pan-STARRS1 `grizy` and DES `grizY` are distributed separately with the GSPC paper.
  - Standards used preliminary variability/multiplicity flags; recheck final DR4 variability and NSS tables before using as high-precision photometric standards.

## 4. Choosing an XP representation

- **Fitting** (E2 §7.3, E70 §5, E66 §3.3 and App. D). Forward-model the SED through the instrument into coefficient space with its covariance. A densely sampled inverse spectrum has insufficient independent modes for ordinary pixel χ². Each epoch has its own pseudo-wavelength sampling and flux scale.
- **Reconstruction** (E2 §7.3, E69 §§2.2, 4 and App. D). Use optimal regularisation for science and hard singular-value truncation to reproduce DPAC/Apsis. For narrow features prefer VA inverse bases. For custom synthetic photometry the authors recommend both `bp_n_transits >= 30` and `rp_n_transits >= 30`. Use mean XP of constant point sources. Extended morphology or variability above photometric noise can invalidate the calibration. Do not synthesize standard XPSP from individual epochs.
