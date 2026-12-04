# Astrometry, Parallax Bias & Special Regimes

Covers core astrometry (`#3`, 202662345), parallax bias (`#1`, 202661211), nearest-star dynamics (`#10`, 202662807), bright-star VO sync (`#11`, 202662818), and crowded fields (`#27`, 202663576).

## 1. Core Astrometric Solution (`#3`)

- **Reference epoch & coverage**: J2017.5 (TCB), 66 months, $G \approx 1.2\text{–}21$. Median formal parallax uncertainty is ~0.01 mas at $G=9\text{–}14$ and ~0.4 mas at $G=20$.
- **High-confidence core 6p gate** (`#3` §7.6): Require `all_source_astrometry.astro_pipeline = 3`, `quality_flag = 0`, and `astrometric_params = 95` (~1.835B of ~1.855B core 6p solutions). Always record `gaia_source.astrometry_origin`—~95% of main-catalogue parallaxes/proper motions come from the core pipeline; trace non-core origins separately.
- **Goodness of fit, consolidation & epoch caveats** (`#3` §§5.1, 7.6; §3.5.5, §18.4–18.5): Prefer along-scan `astrometric_gof_al` (values >3 or >5 are author mismatch examples; interpret alongside excess noise). `gaia_source` requires both eligible astrometry and photometry (~9M good-astrometry and ~41M good-photometry sources are excluded—check `all_source_*`), and `unreliable_astrometry` differs from `all_source_astrometry` on 92,554 sources due to adopted $G$. Beware the ~3,000-source opposite-sign-parallax split artefact (equal $|\varpi|>90\text{ mas}$ of opposite sign, shared transits, `duplicated_source = true`, `blended = 0`, $|\beta|<15^\circ$; §3.5.5). SM epoch uncertainties can be severely underestimated. `epoch_astrometry.calculated_pos_ac` (written `calc_pos_ac` in `#3` §5.1) is a predicted AC position—use AF along-scan measurements for orbit refits, not predicted AC.
- **DR3 & external-catalogue bridging** (§20, §21.2–21.3): DR4 ships no external cross-match tables—bridge via `dr3_neighbourhood` (2″ search radius after linear PM propagation; `probable_match` requires $<60\text{ mas}$ and $-0.25 \le G_{\rm DR4}-G_{\rm DR3} \le +0.35\text{ mag}$, which variability/nonlinear motion can break; chance matches outnumber real ones around ~120 mas).
- **SEAPipe, residual images & official tools** (§7.1, §8.1, §19.8.2, ESA portal): SEAPipe jointly fits a point-like primary and companions from primary windows (secondaries can be chance projections; see `release_errata.md` for zero/spurious/matched-flag bugs). Diffuse-light `residual_image` (102×102) selects isolated point sources with 2D AF windows—inspect flux, error, coverage, and S/N > 5 segmentation mask together (51 images are all-zero). Official tools: `Gaia Source Update` (reproduce single-star solutions from epoch astrometry), `dr4-parallax-bias-correction` (published vs earlier bias model), `dr4-survey-selection-function-toolkit`, and the epoch-image notebook (`dr4-epochimage-formatting-and-visualisation`).

## 2. Parallax Bias Correction & Error Propagation (`#1`)

- **Per-source correction** (`#1` §1 Eq. 1): Apply $\varpi_i^{\rm corr} = \varpi_i - Z(\xi_i)$ using the signed `tentative_parallax_bias` (`gaia_source` or `all_source_astrometry`) for **core astrometric solutions only**. Example: $\varpi = 0.100\text{ mas}$, $Z = -0.055\text{ mas} \Rightarrow \varpi^{\rm corr} = 0.155\text{ mas}$. DR4 mean bias is ~25–30 µas more negative than DR3 (representative $G^* \le 20$ mean is −55 µas; all-sky mid-colour mean ranges from −62 to −40 µas).
- **CY31 applicability boundaries** (`#1` §§2.1–6.1):
  - Magnitude knots at $G^* = 11, 12.4, 13, 14, 16, 18, 20, 21$ (constant extrapolation outside; $G<8$ binaries hint at an extra ~−5 µas shift; $G>21$ lacks calibration; formal error rises steeply beyond $G=20$).
  - Colour input is `nu_eff_used_in_astrometry` clamped to $1.08\text{–}1.90\ \mu\text{m}^{-1}$ (midpoint $1.49\ \mu\text{m}^{-1}$); substituting astrometrically fitted pseudocolour degrades faint-end predictions. Large-amplitude variables may have mean $G$/colour unrepresentative of astrometric transits.
  - Neighbours bias parallaxes (training pairs restricted to $>4''$; use as a neighbour-risk flag, not a blanket cut).
- **Single-star & ensemble covariance** (`#1` §6.3 Eq. 26, App. E Eqs. E.13–E.14):
  - Single star residual systematic error: $\sigma_{\rm sys} = (S_A^2 + S_B^2)^{1/2}$. At $G^* = 19, 20, 21$, residual systematic RMS is 2.8–5.8, 5.7–10.7, and 12.7–23.6 µas (lower at $|\beta| \gtrsim 45^\circ$, higher at low ecliptic latitude).
  - Multi-source / cluster / regional mean variance: $\sigma_{{\rm tot},N}^2 = w^{\mathsf T}(V_{\rm ran} + V_{\rm sys})w$, with random diagonal $\eta^2\sigma_{\varpi,i}^2$ (quasar default $\eta \approx 1.07$) and $V^{\rm sys}_{ij} = S_{A,i}S_{A,j}A(\theta_{ij}) + S_{B,i}S_{B,j}B(\theta_{ij})$.
  - **Guardrail**: Because $V_{\rm sys}$ is built empirically from post-correction residuals, it already absorbs bias-fit uncertainty—**omit $V_Z$** when using $V_{\rm sys}$, and convert App. E µas² to mas² consistently.

## 3. Crowded Fields (`#27`)

- **Footprint & product**: Nine dense regions imaged with Sky Mapper 2D windows (`crowded_field_source`, ~19.72M sources, ~6.99M absent from the nominal catalogue; ~3 mag deeper at cores; no meaningful colour). Always check footprint coverage first.
- **Aligning CF to nominal astrometry** (`#27` App. C Table C.1): Apply the region-specific linear transformation $V_{\rm nominal} = V_{\rm CF} + a\,G + b$ (mas for position/parallax, mas/yr for proper motion) **before** applying nominal parallax bias corrections; never apply the nominal AF parallax recipe directly to raw SM CF parallaxes. Residual spatial variations up to ~0.2 mas remain in some regions.
- **Footprint, quality & release bugs** (`#27` App. B.2–B.5; §9.5.2, §19.6.1):
  - Use the official crowded-field MOC (`dr4-crowded-fields-multi-order-coverage-map`, HEALPix order 12, ≥10 images) for exact footprint checks. Note a validation-doc vs. schema conflict: §19.6.1 cites `all_source_photometry.quality_flag = 0` when comparing CF photometry, but that column does **not** exist in §25.2.4 or live TAP (`all_source_photometry` exposes `unreliable_g` and `phot_proc_flag` with distinct definitions—do not treat either as a proven drop-in equivalent). In poorly scanned CF regions, remove adopted CF sources with longest 5D error-ellipsoid semiaxis >100 mas to suppress unmatched duplicates (§9.5.2).
  - `crowded_field_source.has_epoch_photometry` is erroneously `false` for **all** sources—query `crowded_field_epoch_photometry` directly.
  - `all_source_match` (120 mas radius) suffers 1,270 wrong matches (>120 mas) and 2,388 missed pairs in crowded fields because parallax was added to nominal positions (§18.3.3).

## 4. Nearest-Star Dynamics (NSD, `#10`)

- **Multi-row table & pre-corrected parallax** (`#10` §§2.1, 3.6, App. A): Covers 358 nearby stars (351 within 10 pc) with **3 rows per source** (`model_type` = `lin`, `acc`, `jrk`; 1,074 rows total). Select one model per source before joining. Parallaxes in NSD are **already bias-corrected** at epoch level ($w_{\rm corr}(t_i) = w(t_i) - f_w(t_i)\Delta\varpi$)—do not subtract `tentative_parallax_bias` again.
- **3D propagation & aliases** (`#10` §§2.3, 3.1, 5.1): For high-proper-motion nearby stars, convert spectroscopic RV to kinematic RV ($v_{\rm kin} = v_{\rm obs} - v_{\rm grav} - v_{\rm conv}$) and propagate 3D Cartesian motion with light-travel time $\delta t = (v_{{\rm rad},0}/c)(t - t_0)$ before projecting onto scan angles. When searching epoch residuals for companions, inspect the window function and treat periods near 1 yr (empirically 310–410 d) as suspect due to parallax-ellipse coupling; acceleration/jerk terms can absorb long-period companions.

## 5. Bright-Star VO Sync Astrometry (`#11`)

- **Targeted sample & gates** (`#11` §§5, 6.3, 8): 49 published entries ($G \le 1.75$; α Cen A/B failed quality cuts): 20 six-parameter solutions (requiring `visibility_periods_used >= 8` and `astrometric_sigma5d_max < 50` mas) and 29 position-only (2p) solutions.
- **ID namespace & epoch comparison** (`#11` §§6.4, 7.2, 8): `bright_source_astrometry.source_id` is a dedicated VO sync ID (use `matched_source_id` for core matches, verifying separation and $\Delta G$). Propagate external catalogues (e.g., Hipparcos J1991.25 → J2017.5) with full proper-motion and covariance propagation before comparing positions.
- **Known release bug — α Crucis** (`#11` §7.1, Table A.1): VO sync transits filed under component B's dedicated `source_id` actually belong to component A. Exclude those records from independent B fits; combine with A only after aligning reference positions.
