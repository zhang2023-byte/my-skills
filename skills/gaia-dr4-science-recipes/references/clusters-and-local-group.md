# Star Clusters & Local Group Benchmarks

Covers Magellanic Clouds, M31 & M33 (`#13`, 202662982) and open & globular star clusters (`#14`, 202663009).

## 1. Magellanic Clouds, M31 & M33 (`#13`)

- **PV tables** (`#13` §7, App. A; §§25.11.9–10): `lmc_smc_members` and `m31_m33_members`. LMC/SMC selection starts within $15^\circ$/$10^\circ$ of centre at $G < 20.5$ with membership score $S > 0.01$ (retaining 14,013,185 LMC and 2,356,728 SMC sources to preserve proper-motion wings). Reported classifier accuracy applies to simulated test sets. For LMC parallax maps and angular covariance testing (`E21`, distinct 5° PM-selected sample), see [astrometry.md](astrometry.md) §7.
- **Internal kinematics & coordinate projections** (`#13` §4.1 Eq. 1, Table 1, App. C):
  - Flat-disc mean rotation curve for LMC, M31, M33: $v_\phi(R) = v_0[1 + (r_0/R)^{\alpha_{\rm RC}}]^{-1/\alpha_{\rm RC}}$ ($R, r_0$ in kpc; $v_0, v_\phi$ in km/s). LMC disc shows a warp; SMC shows near-radial expansion.
  - LMC kinematics combine proper motions and RVs at fixed $D = 49.5\text{ kpc}$; M31/M33 use proper motions only. Project positions and proper motions into galaxy-centred frames (`#13` App. C) and include internal rotation/expansion when computing relative velocities or tracing past encounters.
- **Known release defects in `lmc_smc_members`** (`#PVPlmc_smc_incorrect_missing_values`): `vx_prime_vlos` is erroneous, `vz_prime_vlos` is absent, and `h_alpha`, `alphafe`, `cafe`, `mgfe`, and `nafe` (plus bounds) are unavailable—recompute line-of-sight velocity components from astrometry + RV and mask those abundance/Hα columns.
- **Systematics & stellar-parameter caveats** (`#13` §6.1, App. E):
  - Verify M33 proper-motion zero-point against quasars (`#13` App. E).
  - Milky Way stellar models frequently misfit LMC members as foreground dwarfs, and faint XP metallicities have limited precision—flag extragalactic candidates separately when using Galactic Apsis parameters.
  - Keep **present-day membership probability** distinct from **past-encounter / ejection traceback** (ejected stars will generally fail present-day membership cuts).

## 2. Open & Globular Star Clusters (`#14`)

- **Scope & improvement**: Anti-centre search recovers 39 known and discovers 11 new open clusters (member proper motion and parallax precision improved ~3× and ~2.5× over DR3 for common stars); paper also analyzes 131 globular clusters (more than double the DR3 members with RVs).
- **Paper membership product & NULL handling** (`#14` §3.4 Eqs. 4–5, App. A): Paper-specific product columns `probs_final_1` and `is_removed_lowess` (distributed with `#14`, not in `gaiadr4` TAP).
  - General membership gate: `probs_final_1 > 0.5` and `is_removed_lowess IS NOT True` (this retains stars lacking photometry for LOWESS evaluation).
  - Complete-photometry gate: explicitly require `is_removed_lowess == False`. Always distinguish **missing photometry (`NULL`)** from **photometric rejection (`True`)**.
- **Cleaned cluster systemic RVs & binary exclusion** (`#14` §8.1, App. A): Removing variable and binary members significantly improves cluster RV consistency. Note that `#14` excludes binaries using the four NSS supplementary tables `nss_acceleration_astro_supp`, `nss_masses_supp`, `nss_multiple_orbits_supp`, and `nss_two_body_orbit_supp` (spelled `*_suppl` in `#14` prose—use `*_supp` in `gaiadr4`).
- **Cluster error propagation**: When computing cluster mean parallaxes or systemic motions, propagate spatially correlated systematic errors (`astrometry.md` §2, `#1` Eq. E.14)—cluster means do not average down as $1/\sqrt{N}$.
