# RVS & Epoch Radial Velocities

Covers RVS products overview (`#4`, 202662452), epoch RVS & RVs (`#5`, 202662554), and RVS time-series statistics (`#6`, 202662630).

## 1. Publication vs. Validity & Magnitude/Teff Cliffs (`#4`)

- **Four separate gates & consolidation precedence** (`#4` §§4.5, 9; §18.4.1 Fig. 18.6): Of ~312M sources entering RVS, ~250M have a published RV and ~84.7M pass pipeline validation. Check (1) table presence, (2) non-null RV, (3) `rv_invalid_reason == 0`, and (4) `gaia_source.radial_velocity_origin` (requires core RV valid or null before alternatives are considered: RR Lyrae/Cepheid → NSS systemic → LIA; `vbroad_origin` is chosen independently from valid core RVS then ESP-HS).
- **Mean RVS spectrum S/N & LSF convolution** (§6.5.2, ESA portal): Mean RVS spectra were **never invalidated** and ~40% have `all_source_rvs.rvs_spec_sig_to_noise < 1`—always cut on S/N for spectral analysis. For missing CCD spectra, check `rvs_transit_description` (CCDs invalidated during `FullExtraction` are excluded while their rejection reasons survive). Before comparing external high-res spectra to Gaia RVS, convolve with the DR4 along-scan LSF (combined-FoV for mean spectra, per-FoV for epochs; `dr4-radial-velocity-spectrometer-line-spread-functions`). Also note ~6,000 method-5 sources can have a valid RV with `vbroad_invalid_reason` bit 0 set (~600 bright sources mis-set bit 1).
- **`has_epoch_rv` trap** (`#4` §9 Table 9, App. G): `all_source_flags.has_epoch_rv` is `True` for 296,460,293 sources, yet only **40,528,415** sources have valid epoch RVs. Count actual valid transits (`rvs_epoch_parameters_single.rv_invalid_reason == 0` and non-null `radial_velocity`) directly from epoch files. Distinguish `has_epoch_rv` (boolean) from `has_epoch_rvs` (byte 0–3 spectrum availability/signal tier).
- **External $G_{\rm RVS}^{\rm ext}$ regime boundaries** (`#4` §4.3 Table 1, §6 Tables 3–4):
  - $G_{\rm RVS}^{\rm ext} \le 11$: source RV = median of valid transit RVs (`rv_single_method_used = 1`).
  - $11 < G_{\rm RVS}^{\rm ext} \le 14$: combined-CCF source RV (`rv_single_method_used = 2`); single-epoch RVs still produced.
  - $14 < G_{\rm RVS}^{\rm ext} \le 16$: combined-CCF source RV only; no single-epoch RVs produced.
  - $G_{\rm RVS}^{\rm ext} > 16$: source RV published but flagged invalid.
  - Scan-angle model (`rv_single_method_used = 5`, Eq. 7): adopted only when $|V_0| < 150\text{ km/s}$ to avoid overwriting genuine high-velocity stars with spurious scan-angle fits.
- **Hot-star Teff cliffs** (`#4` §6; `#5` §5): Hot-star invalid bit (bit 1) triggers strictly above template $T_{\rm eff} > 14\,500\text{ K}$ for $G_{\rm RVS}^{\rm ext} \le 12$, and $> 8\,500\text{ K}$ for fainter stars. At the faint end, stars outside the outlier-scorer training range ($T_{\rm eff} \notin [3700, 6500]\text{ K}$ for $G_{\rm RVS}^{\rm ext} > 11$; `rv_single_outlier_probability = 2` means unscored) are flagged invalid; residual faint-end contamination reaches ~5% around $G_{\rm RVS} \approx 15.35$ in validation samples.

## 2. Error Calibration & CTI Guardrails (`#4`, `#5`)

- **Source-level error calibration** (`#4` §6.2.1 Eqs. 8–9): Published `all_source_rvs.radial_velocity_single_error` is already calibrated from `raw_rad_vel_single_error` via
  $$\sigma_{V_R} = f_{\rm scale}\sqrt{(\sigma_{V_R}^{\rm raw})^2 + 0.112^2}\quad (\text{km/s}),$$
  with $f_{\rm scale} = 1$ ($x \le 11$), $1.3$ ($11 < x \le 14$), and $3.9478\times10^{-3}x^3 + 0.14786x^2 - 6.5161x + 52.7110$ ($x > 14$, $x = G_{\rm RVS}^{\rm ext}$). Apply this formula only if starting from raw errors.
- **Epoch-level calibration & CTI** (`#5` §4, App. B.3):
  - Single-lined epoch table (`rvs_epoch_parameters_single`) publishes both raw (`raw_radial_velocity_error`) and calibrated (`radial_velocity_error`) errors. Double-lined table (`rvs_epoch_parameters_double`) does **not** apply this error calibration.
  - Charge-transfer inefficiency (CTI) velocity shifts are already corrected by shifting CCD wavelengths before pipeline RV derivation. **Do not subtract `rv_systematic_corr` again** from published RVs.

## 3. Epoch Invalid Bits & Dual Outlier Thresholds (`#5`, `#6`)

- **Bitmask decoding** (`#5` §5, Table 2): `rvs_epoch_parameters_single.rv_invalid_reason` is a bitwise mask (`0` = valid). Key subtle behaviors:
  - **Emission lines (bit 3 vs. bit 11)**: When a single transit detects emission (`emission_lines = True`), that transit's RV is nulled. Bit 3 can also be set by source-level `fraction_emission_lines > 0.4` or post-processing lists, so bit 3 alone does not prove that specific transit's RV is null. Bit 11 (pipeline produced no RV) is also set when source-level emission fraction $\ge 0.4$.
  - **Mixed SB1/SB2 blind spot (bits 1 & 62)**: For mixed single/double-lined sources (`0 < all_source_rvs.fraction_double_lined < 1`), hot-star (bit 1) and assumed-SB2 (bit 62) flags can be missed at one level—inspect source-level and epoch-level `rv_invalid_reason` side by side.
  - **Boundary differences vs. release 1.0 docs**: Bit 6 uses $\ge 1000\text{ km/s}$ in `#5` §5 (`> 1000` in §25.18.2); bit 9 uses probability above threshold in `#5` (`>=` in §25.18.2).
- **Two distinct outlier thresholds** (`#5` §5; `#6` §3.1.2):
  - `rv_outlier_condition`: `0` = no outlier; `0.7–1.0` encodes deterministic outlier rules used to build **robust time-series statistics** (`#6`).
  - `rv_outlier_condition >= 0.76` (plus magnitude-dependent `rv_outlier_probability`) is the threshold used to flag a **published epoch RV as invalid** (`#5`). Document which cut is used if dropping epochs in `[0.7, 0.76)`.
  - `outlier_status` is an **enum** (`-1` unused, `0` clean across all 4 channels, `1–15` channel combinations; e.g., `13` = RV + $G_{\rm RVS}$ + CCF peak)—decode as enum, unlike bitwise `rv_invalid_reason`.

## 4. RVS Time-Series Statistics & Variability Screening (`#6`)

- **Applicability** (`#6` §§2.4, 3.1.2): 47 source-level statistics in `all_source_rvs` cover bright RVS stars ($G_{\rm RVS}^{\rm ext} \le 14$) using eligible transits. At $G_{\rm RVS}^{\rm ext} > 12$, unclipped peak-to-peak `rv_amplitude` can exceed $1000\text{ km/s}$ from single bad transits.
- **Recommended screening workflow**:
  1. Compare raw vs. robust statistics side by side: `rv_amplitude` vs. `rv_amplitude_robust`, `rv_nb_stat_transits` vs. `rv_nb_stat_transits_robust`, and `rv_chisq_pvalue`.
  2. Large drop from `rv_amplitude` to `rv_amplitude_robust` indicates single-transit outliers—inspect individual epochs (`outlier_status`, `rv_invalid_reason`, z-score $(\mathrm{RV}_i - \mathrm{median})/\sigma_i$).
  3. Watch edge cases: if outlier removal leaves only **1 transit**, `rv_mean_robust` is still published (equal to that single RV); ignore `grvs_mag_amplitude_robust` and `grvs_mag_mad` (note: unscaled by 1.4826) when `grvs_mag_nb_transits == 0`.
  4. Treat `all_source_rvs.rv_uwe_robust` as a **dimensionless** standardized scatter statistic (release 1.0 §25.2.5 and live TAP label it `km/s` despite dividing residuals by velocity errors in the same equation). Note also that `rv_time_duration` spans all valid RVs in `#6` Table 1 vs. combined transits in §25.2.5—verify against epoch timestamps when recomputing baselines.

## 5. Low-Amplitude SB1 Exoplanet Vetting (`DPACP-292`, E20)

For cross-channel catalogue membership and mass selection, see [Exoplanets](exoplanets.md).

- **Archived NSS SB1 used earlier epoch RVs**: DR4 NSS SB1 processing ran on an earlier epoch-RV snapshot before final epoch-RV invalidation, so SQL cuts on archived `nss_two_body_orbit` alone cannot reproduce the vetted `Gaia-RVOI` sample.
- **Required re-vetting workflow**: Fetch published DataLink `rvs_epoch_parameters_single` (`rv_validity_flag`, `rv_invalid_reason`, `radial_velocity`, `radial_velocity_error`) and refit with stricter periodogram FAP (`0.27%` vs. pipeline `5%`), `bootstrap_probability == 1`, `significance > 8`, and (`period > 2 d` or `N_obs >= 50`). Exclude the 12 variability classes (`vari_eclipsing_binary`, `vari_agn`, `vari_cepheid`, `vari_rrlyrae`, `vari_yso`, `vari_flaring_star`, `vari_long_period_variable`, `vari_rotation_modulation`, `vari_microlensing`, `vari_pms_oscillator`, `vari_short_timescale`, `vari_compact_companion`), high `ruwe` (including `ruwe > 2`), and `all_source_rvs.astrometric_motion_corrected = True` (this wavelength-scale correction introduces outlier artefacts specifically in the low-$K$ planetary regime; apply this exclusion to low-$K$ planet vetting only). Visually inspect external light curves (e.g., TESS) and check for unresolved SB2s, shallow eclipses, blends, and period aliases.

## 6. Overlapping windows

E23 §§2.1–2.5 derives the SVD deblending model shared with DR3. Even a well-conditioned blend can raise flux standard deviation by about √2. Closely spaced across-scan peaks make inversion ill-conditioned. Compare residuals by overlap and crowding before pooling epochs. The DR3 throughput, thresholds and Appendix A mean-spectrum selection do not transfer automatically to DR4. Do not multiply published RV errors by √2.
