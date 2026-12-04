---
name: gaia-dr4-data-model
description: Gaia DR4 release 1.0 data model (120 TAP tables, 21 DataLink products, 5,953 columns, units, flags, TAP metadata, and ESA release errata). Use when explaining DR4 fields, recommending tables/epoch/spectra/DataLink/VOParquet downloads or ADQL joins, verifying official Known Issues or Draft D/0 vs. release 1.0 changes, or migrating from DR3.
---

# Gaia DR4 Data Model

Authoritative schema lookup built from **Gaia DR4 Documentation release 1.0** (2026-11-30, §25; 120 TAP tables + 21 DataLink products = 5,953 fields: 5,459 TAP fields verified 1-to-1 against live `TAP_SCHEMA.columns`, 494 DataLink fields verified against release 1.0 product definitions; sources and license in [resources.md](references/resources.md)), paired with [release_errata.md](references/release_errata.md) covering all 35 ESA Known Issues and the 27 A&A DR4 special-issue papers.

## Boundaries

- Covers DR4 schema metadata, product routing, and known errata only—not live row counts, data distributions, physics/calibration recipes (see `gaia-dr4-science-recipes`), or DR3 schemas.
- Frozen at **Documentation release 1.0 (2026-11-30)** and **35 ESA Known Issues (verified 2026-12-04)**. For post-release updates or live archive behavior, query `TAP_SCHEMA` or check [resources.md](references/resources.md).

## Workflow & Completion Standard

1. **Fix grain**: State the target record level first (source, transit, CCD, component, orbital solution, or match pair).
2. **Verify against release 1.0 index and errata**: Read the matching domain reference below or run `query_schema.py` so every cited `table.column`, type, unit, TAP metadata, flag, and enum comes directly from the index or CLI output. **Always cross-check [release_errata.md](references/release_errata.md)** for the 35 ESA Known Issues, doc-vs-TAP/paper conflicts, and paper column typos.
3. **Deliver complete answers**:
   - **Field explanations**: Report `table.column`, type, unit, TAP datatype/unit/UCD if different, flag/enum meaning, release 1.0 §25 reference, and any applicable errata; distinguish availability flags, `NULL` values, and pipeline validity flags.
   - **Data recommendations**: Specify primary TAP tables, worthwhile DataLink or bulk VOParquet/SFTP products, filters, join keys, record grain, and section citations; separate schema facts from science-level selection advice.
   - **Ambiguities**: Flag multi-solution rows, candidate matches, `NULL` join expansion, or unresolved doc/paper/code conflicts with exact citations.

## Domain Navigation

| Domain / Question | Release 1.0 Sections | Reference |
|---|---|---|
| Locate any of the 141 products (120 TAP + 21 DataLink), grain, join keys | §25.1–25.19 | [tables_overview.md](references/tables_overview.md) |
| Main catalogue, consolidation, all-source, astrometry, bright stars, DR3 match, CRF4, SEAPipe, telemetry | §25.1–25.3, 25.5–25.7, 25.13, 25.17 | [astrometry_catalogues.md](references/astrometry_catalogues.md) |
| Apsis astrophysical parameters, ISM/extinction, non-single stars (NSS + `*_supp`), XP/RVS spectra | §25.4, 25.10, 25.18 | [stellar_spectroscopy.md](references/stellar_spectroscopy.md) |
| Photometry, GSPC, variability, epoch light curves, science alerts | §25.12, 25.14, 25.19 | [epoch_variability.md](references/epoch_variability.md) |
| Crowded fields, extragalactic, gravitational lenses, PV catalogues, simulations, Solar System | §25.8–25.9, 25.11, 25.15–25.16 | [special_catalogues.md](references/special_catalogues.md) |
| DataLink retrieval types, `DATAMODEL_GAIA` vs `DATAMODEL_STANDARD`, bulk VOParquet & SFTP | §23, §25 DataLink | [datalink.md](references/datalink.md) |
| All 35 ESA Known Issues, doc/TAP/paper conflicts, D/0 vs release 1.0 changes, paper typos | ESA Portal + 27 papers | [release_errata.md](references/release_errata.md) |
| Official ESA URLs, TAP endpoint, documentation PDF/HTML, license & citation | ESA Portal | [resources.md](references/resources.md) |

## Exact Schema CLI

Run `scripts/query_schema.py` (Python 3 stdlib only; see `--help`, replacing `<skill-dir>` with this skill's directory):

```bash
python3 "<skill-dir>/scripts/query_schema.py" --list-tables
python3 "<skill-dir>/scripts/query_schema.py" --table gaia_source
python3 "<skill-dir>/scripts/query_schema.py" --table gaia_source --column parallax
python3 "<skill-dir>/scripts/query_schema.py" --table nss_two_body_orbit_supp --column flags
python3 "<skill-dir>/scripts/query_schema.py" --search 'has_epoch_rvs' --limit 10
```

- Check identically named columns separately per table; compare published heading units against `TAP metadata` and [release_errata.md](references/release_errata.md) (e.g., `sso_observation.phase_angle` is **rad** in prose despite `deg` in header/TAP).
- Read [schema_index.json](references/schema_index.json) for bulk programmatic lookups; use the CLI for targeted queries to save context.

## Cross-Cutting Rules

- **Identity namespaces**: `source_id` is release-specific (map E/DR3 via `dr3_neighbourhood`; DR4 does **not** ship external cross-match tables—bridge via `dr3_neighbourhood` to DR3 `*_best_neighbour` per §20). Within DR4, separate main, bright-star, crowded-field, source-environment, SSO (negative), and simulation namespaces; use documented match/origin columns (`winning_source_id_astro`, `winning_source_id_phot`, `matched_source_id`). Treat `solution_id` as provenance, never a source or transit join key.
- **Consolidation & multiplicity**: `gaia_source` requires both eligible astrometry and photometry (~9M good-astrometry and ~41M good-photometry sources are excluded; check `all_source_*`). Align transit payloads on `(source_id, transit_id)` and verify multi-solution, multi-component, or multi-CCD multiplicity before joining. Confirm timescale, zero-point, and grain before comparing timestamps (see [release_errata.md](references/release_errata.md) for Apsis OBMT-ns epoch times).
- **TAP, DataLink & bulk**: Follow `[TAP]` / `[DataLink]` markers; consult [datalink.md](references/datalink.md) for retrieval types, `DATAMODEL_GAIA` vs `DATAMODEL_STANDARD` (`COMBINED` is deprecated), public VOParquet bulk files vs helpdesk SFTP for 6 heavy epoch products, and availability flag traps (`has_epoch_rv` vs `has_epoch_rvs`).
- **DR3 migration**: Verify DR4 release 1.0 definitions here and DR3 definitions from cited DR3 docs before stating changes or porting thresholds.
