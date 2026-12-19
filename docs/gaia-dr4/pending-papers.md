# DR4 bibliography follow-up · 2026-12-19

See the [ESA coverage table](paper-coverage.md) for official entries. For additional candidates search by the numeric suffix of `DR4-DPACP-`. These are **working bibliography keys**. Some supplied BibTeX files contain the whole planning list, including uncited entries. Never count keys as released papers, treat a stale “submitted” as a current publication status, or infer availability of a calibration from a planned title.

Scope: 27 original A&A source packages (TeX, BibTeX, compiled bibliographies or PDF text). Check author, collaborators and product as well as title against [arXiv](https://export.arxiv.org/api/query?search_query=ti:%22Gaia%20Data%20Release%204%22&max_results=200), DR4 abstracts, author + Gaia searches (2025–2026) and [Crossref](https://api.crossref.org/journals/0004-6361/works?query.title=Gaia%20Data%20Release%204&rows=50). The five-digit witness below expands to A&A DOI `10.1051/0004-6361/2026xxxxx`; search its source bibliography for the key. “Text” means a literal key in the TeX source (including possible comments), “Bib” gives a bibliography witness only. Alternate citation labels and prose references can still occur.

## Unresolved by author and topic

These candidates lack a secure public paper match in this search. Public status **unknown**. Check for renamed, merged or withdrawn projects before treating any as unpublished. Draft labels are historical evidence only. Revisit the corresponding recipe when full text becomes public.

| Key | Lead | Working topic | Draft labels | Witness |
|---|---|---|---|---|
| 135 | Crowley | The L2 radiation environment and its impact on the Gaia detectors: a full-mission summary | prep / submitted | Text 62345 |
| 140 | Riva | AVU/BAM in first 34 months CU3 Gaia operations | prep | Bib 62721 |
| 230 | Meichsner | Improved Basic Angle Calibration in AGIS | prep | Bib 62345 |
| 247 | Seabroke | Skew mapping | prep | Bib 62721 |
| 253 | Chaudet | Period Search Algorithms comparison and performance | prep | Bib 62345 |
| 257 | Binnenfeld | USuRPER, periodogram for Gaia spectra (RVS and XP) | prep | Bib 62345 |
| 301 | Castro-Ginard | A Statistical Model of the Gaia Selection Function | prep | Bib 62345 |

## Identity checks and exceptions

- ESA E82, Mean RVS spectra, has no secure ID in these bibliographies. Appendix A of [Seabroke et al.](https://arxiv.org/abs/2612.06128) covers **DR3** mean spectra. Do not count it again for E82.
- 214 (62345, Pagani et al., [arXiv:2601.19353](https://arxiv.org/abs/2601.19353), [A&A 707 A218](https://doi.org/10.1051/0004-6361/202557540)) is published detector background on serial CTI and radiation damage. It cannot establish 135 or supply a catalogue correction.
- 245 appears as both “Apsis validation” (62721) and the full validation title (63161). The GSP-Spec bibliography (63310) also uses `Heitier26`. Search Heiter + Lobel + Carballo. Keep 237 (pipeline overview) and 238 (FLAME) separate.
- 294 points to Anderson and a Cepheid working title in 62345. Use the 63161 entry and the LMC parallax discussion in 62982 for the Recio-Blanco/Navarrete match. For 284 the placeholder in 63449 names Cánovas and Hodgkin, distinguishing diffuse light from 283 (source environment). Do not map 140 (34 months) onto 308 (66 months) by author alone.
- Deblending uses `DR3-DPACP-154` in 62452 and 62554, despite its DR4 RVS deblending title. Keep separate from 247. Exclude 999 (63161, explicitly DR5). The GaiaXPy citation `DPACP-311` in 63161 has placeholder pagination. [Package availability](https://pypi.org/project/GaiaXPy/) cannot verify journal publication.
- Prose leads without secure identifiers include Andrae (61211, Local Group membership, and 62982, XP regularisation and truncation, potentially separate projects), Gerlach (62982, CRF4, compare 229 and 309), and Cristi-Cambiaso (63310, M giants, [related material](https://zenodo.org/records/20593595)). Do not substitute conference material for a validated pipeline. Likewise [the DR3 selection model](https://arxiv.org/abs/2610.32551) does not establish 301 for DR4.
- External examples excluded from the DR4 series include Juneau (63405, DESI quasars, no secure match from the placeholder) and [Yahalomi](https://arxiv.org/abs/2611.06915) (62807). Maintain release-specific evidence separately from external comparisons.
