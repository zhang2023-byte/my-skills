---
name: gaia-dr4-data-model
description: Look up Gaia DR4 fields, units, flags and release errata. Use for ADQL joins, TAP/DataLink product selection, bulk downloads and DR3 or Draft D/0 migration.
---

# Gaia DR4 data model

Use the offline release 1.0 index for schema questions. For live archive metadata check TAP_SCHEMA. For calibration and sample selection use `gaia-dr4-science-recipes`.

## Lookup

Run [query_schema.py](scripts/query_schema.py) with Python 3 from this skill directory.

- **Known table or field** — use `python3 scripts/query_schema.py --table TABLE [--column COLUMN]`. Table output includes complete release notes that name the table. Column output prioritizes field-specific entries, including inherited definitions. Use `--errata TABLE` for all named entries without the column listing.
- **Known keyword** — use `--search TEXT --limit 10`, then look up the selected table or field. For bulk schema processing use [schema_index.json](references/schema_index.json).
- **Unknown product names** — browse only the relevant numbered section of [tables_overview.md](references/tables_overview.md). Its headings 1–19 correspond to §25.1–25.19. Locate their ranges with `grep -n '^## ' references/tables_overview.md`.
- **Global or cross-table issues** — consult the matching section of [release_errata.md](references/release_errata.md): §1 groups ESA notices by domain (including notices described only by phenomenon), §2 compares documentation, TAP, papers and code, §3 covers Draft D/0 migration, §4 lists paper spelling errors.

## Product and join routing

| When selecting products or join keys | Reference |
|---|---|
| Consolidation, identifier namespaces, DR3/external counterparts, astrometry, bright stars, SEAPipe, CRF4 or telemetry | [Astrometric catalogues](references/astrometry_catalogues.md) |
| Apsis (including metallicity provenance ADQL), ISM, primary and supplementary NSS solutions, XP or RVS spectra | [Stellar spectroscopy](references/stellar_spectroscopy.md) |
| Photometry, GSPC, variability, light curves or alerts | [Epoch and variability](references/epoch_variability.md) |
| Crowded fields, galaxies, lenses, performance verification, simulations or Solar System | [Special catalogues](references/special_catalogues.md) |
| Retrieval types, Gaia/standard formats, VOParquet or SFTP | [DataLink and bulk access](references/datalink.md) |
| Sources, license, citations or updates beyond the 2026-12-19 Known Issues snapshot | [ESA resources](references/resources.md) |

## Answer checks

For a field, give the verified `table.column`, type, unit, flag or enum meaning, §25 citation and applicable errata. Report differences in TAP datatype, unit or UCD. For DR3 comparisons verify the cited DR3 definition before transferring a threshold.

For a data request, specify product, access route, filters, record grain and join keys. Verify identifier namespace, candidate matches, NULLs and model/component/CCD multiplicity. Match transits on compatible source and transit IDs, and check epoch timescale and zero point. Distinguish availability, populated values and pipeline validity.
