# Binary Orbits and Dynamical Masses

## 1. Binary Line-Integral Analysis (LIA, `#9`)

- **What it provides**: `rvs_two_body_orbit` publishes 638,966 spectroscopic orbital fits ($G_{\rm RVS} \lesssim 14$) derived by integrating epoch RVS CCFs along **preliminary** astrometric orbits, yielding systemic velocity `center_of_mass_velocity` ($\gamma$) and primary RV semi-amplitude `semi_amplitude_primary` ($K_1$—note the §25.18.6 heading still mentions centre-of-mass).
- **Mandatory consistency gate** (`#9` §5 Eq. 10): Join `rvs_two_body_orbit` to the **final** `nss_two_body_orbit` (`solution_type` in `Orbital`, `AstroSpectroSB1`) and require:
  $$\frac{|P_{\rm LIA} - P_{\rm NSS}|}{\sigma_{P,\rm NSS}} < 3 \quad \text{and} \quad \frac{|e_{\rm LIA} - e_{\rm NSS}|}{\sigma_{e,\rm NSS}} < 3.$$
  Only 527,603 of 638,966 entries pass (51,717 lack an accepted final NSS solution; 59,646 fail period/eccentricity consistency).
- **Error floor** (`#9` §2.3 Eqs. 4–5): Published $\sigma_{K_{\rm LIA}}$ already includes the CCF precision floor $F(G_{\rm RVS}) = [0.13 + 9.0\exp(0.85(G_{\rm RVS}-14))]/\sqrt{66/34}$ km/s in quadrature—do not add it again.

## 2. Orbit Verification & Spurious-Period Checks (`#12`)

- **Transit-level bootstrap** (`#12` App. A): Even high-significance astrometric orbits can suffer severe period aliases (e.g., published ~107 d vs. true ~900 d). For high-impact orbits, resample $N$ transits with replacement 500 times and refit; require the 16th and 84th percentiles of $P$ and $a_0$ to stay within $3.5\sigma$ of the published values, and cross-check against independent ground-based RVs (`#12` App. B).
- **Scan-angle & BH tables** (`#12` §2.3, App. C; `E33` §2.6, Fig. 1, App. B): Check `spurious_signal.astro_scanangle_ampl35_over_error` and note `nss_two_body_orbit_supp`. For astrometric `Orbital` solutions, exclude the intersection of $P < 1\text{ yr}$ **and** `spurious_signal.astro_scanangle_ampl35_over_error > 5` (notably the 92-day feature; preserve missing diagnostics as unknown; VIM uses a separate flux-error cut in `E33` App. B). The PV table `bh_two_body_orbit` (§25.11.4) encodes `confidence_level` (`1` = high confidence, `2` = dubious, `3` = rejected/unreliable) and `special_solution_flag`.
- **Astrometric mass function** (`#12` §2.1 Eq. 1): $f_{M,a} = (a_0/\varpi_{\rm corr})^3 P^{-2}$ ($a_0, \varpi_{\rm corr}$ in same angular unit, $P$ in yr, result in $M_\odot$).

## 3. NSS covariance, solution flags and tools

Sources: `#21` §§2.2.3, 4.1–4.4, 6.1 and documentation §11.7.7, §11.8.6, §19.7.1–19.7.2.

- Decode `flags` (including **bit 40 `INFINITE_VARIANCE_REPLACEMENT`**, which replaces $\pm\infty$ variances with $\pm 10^{20}$ → errors $\sim 10^{10}$, propagating into `gaia_source` for 19 sources) and use `bit_index` to extract sub-covariances from `correlations`. Check `nss_multiple_orbits` before building covariances: 294 alternative jerk/multiple/acceleration solutions have out-of-range correlations for unconstrained parameters.
- For `EclipsingSpectroSBx`, exclude the 560 ESA-listed solutions (F2 used rescaled RV errors) and apply the separate 686-ID component-swap list for visualization; recheck semimajor-axis significance for `AstroSpectroSB2` (filter disabled; `*_supp` adds 8,804 `AstroSpectroSBx` solutions). For eclipsing binaries, light curves alone admit false eccentric solutions near $\omega = 90^\circ / 270^\circ$, and some `OrbitalAlternative` angles use $[-180^\circ, +180^\circ]$—wrap before comparing. For SB1 (`E58` Table 5, Figs. 27–30), flag 28 indicates significant ordering of $G$ photometry folded on the RV orbit—inspect eclipse/ellipsoidal morphology and intrinsic pulsation before deciding whether it supports or undermines the orbit.
- **Official tools & external RVs**: `NSS tools` (`dr4-nss-tools`, covariance reconstruction, CCD→transit combination, orbit fitting), `BINARYS` (`dr4-binarys`, joint astrometry + RV for binaries/triples), and ESA's 572-system external RV ECSV (`dr4-auxiliary-ground-based-radial-velocity-data-and-solutions-for-non-single-star-processing`, BJD & m/s, $P > 100\text{ d}$, $M > 0.1\,M_J$).

## 4. Brown-Dwarf Desert & Multi-Body Degeneracies (`#24`)

- **Photocentre vs. dark-companion degeneracy** (`#24` §3.1 Eqs. 1–3): $a_{\rm phot} = a|B - \beta|$ where $B = q/(1+q)$, $\beta = \ell/(1+\ell)$, and $f_m = (M_1+M_2)|B-\beta|^3$ (AU, yr, $M_\odot$). A bright near-equal-mass binary ($\beta \approx B$) produces a tiny photocentre orbit mimicking a planet or brown dwarf, and a bright outer third star can mimic a circumbinary brown dwarf. Only $\beta = 0$ yields a dark-companion mass. Test both dark and bright-companion hypotheses with CMD position, RVs, or imaging.
- **Validation tables & traps** (`#24` §2.3, App. A–C; `DPACP-292` §§2.3, 10): Join PV validation tables `nss_orbital_alternative_validation_criteria_{k1_a0,k1_a23,k2_a0}` (§25.11.12–14) to orbit tables via `solution_origin` + `(source_id, solution_type)`. Because `nss_masses(_supp)` (§25.10.4–5) lacks `solution_origin` and `solution_type`, locate the orbit row first and then trace mass rows via `source_id`, `combination_method`, `m1_ref`, and `flag` (`A` = alternative solution). FAP columns store $\log_{10}(\mathrm{FAP})$. Beware: solutions hitting the 50,000 d period ceiling or carrying $10^{10}\text{ d}$ placeholder errors can still pass `strict_sample` (54 of 81 ceiling K1A0 solutions did). Keep `NULL` values outside CMD classification bounds as null—never coerce to zero probability.

## 5. Resolved Binaries & Mass–Luminosity Calibration (`#25`)

- **SB2 + astrometry (`AstroSpectroSB2`)** (`#25` §§2.1–2.2): Propagate `nss_masses.m1`, `m2`, and `fluxratio` jointly using `nss_masses.correlations`. Formal orbital errors on $K_1, K_2$ can be optimistic—re-evaluate $K$ S/N from RV residual MAD. Note `all_source_rvs.astrometric_motion_corrected` shifts CCD wavelengths by photocentre motion only (cannot separate two SB2 components).
- **Primary/secondary swap guardrail** (`#25` §2.2): `rvs_epoch_parameters_double.is_reordered` tracks epoch swaps relative to the **pure SB2** solution. When comparing with `EclipsingSpectroSB2` (which defines the primary by brightness), a global primary/secondary swap may still be required.
- **Resolved-pair specialty table & caveats** (`#25` §§3.3–3.4, Table 1; §11.4.8; `E77` §5.1): `resolved_pair_orbit` (now indexed in `gaia-dr4-data-model`) has **already bias-corrected parallaxes**—do not subtract `tentative_parallax_bias` again. Entries flagged `MROnly` constrain only the mass ratio. A shared pair parallax can improve precision while its quoted uncertainty acts as an upper bound—a common significance cut on pair and single-star AGIS solutions selects different effective error scales. In `nss_resolved_pair`, `astrometric_n_obs_al_secondary` and `astrometric_n_good_obs_al_secondary` are always `0`, `DiverseAcceleration`/`DiverseJerk` lack `nss_epoch_flags`, and `nss_resolved_pair_supp` omits 274 pairs at $G<7$ while revising 5,666 pairs at $10 \le G \le 13$. Close pairs can suffer blended nominal photometry—inspect epoch photometry and flag unresolved inner triples.

For astrometric planet selection, occurrence rates and host-dependent mass assumptions, see [Exoplanets](exoplanets.md).

## 6. Compact-Companion Ellipsoidal Candidates (`E54`)

- **Tiers & Gold query** (`E54` Eq. 5, Fig. 2, Table 1, §§3.1, 4.3, App. A; §25.19.5): Adds period–luminosity filtering and extends the DR3 search to 50 d. Base sample uses `mod_min_mass_ratio > 0.5`; Silver uses point estimate `> 1`; Gold uses the 0.135th percentile (`mod_min_mass_ratio_three_sigma > 1`, 366 rows on live TAP). These are follow-up priorities, not confirmed compact objects:
  ```sql
  SELECT source_id, period, mod_min_mass_ratio, mod_min_mass_ratio_three_sigma
  FROM gaiadr4.vari_compact_companion
  WHERE mod_min_mass_ratio_three_sigma > 1
  ```
