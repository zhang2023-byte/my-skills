# my-skills

A collection of reusable [Agent Skills](https://agentskills.io) for astronomy data workflows, literature-driven scientific dataset construction, and disciplined codebase ownership.

## Install

Install all skills with the [Skills CLI](https://skills.sh/):

```bash
npx skills add zhang2023-byte/my-skills
```

Or install a single skill:

```bash
npx skills add zhang2023-byte/my-skills --skill gaia-dr4-data-model
npx skills add zhang2023-byte/my-skills --skill build-domain-catalog
npx skills add zhang2023-byte/my-skills --skill reclaim
```

### Manual installation

Clone this repository and copy any folder under `skills/` into your agent's skill directory (for example `~/.agents/skills/`, `.agents/skills/`, or `~/.claude/skills/`).

## Included Skills

| Skill | Description | Requirements |
| --- | --- | --- |
| [`gaia-dr4-data-model`](skills/gaia-dr4-data-model/SKILL.md) | Gaia DR4 preliminary catalogue data model reference (tables, columns, units, flags, DataLink products, ADQL joins, and DR3 migration) with an offline schema query CLI. | Python 3 (stdlib only) |
| [`build-domain-catalog`](skills/build-domain-catalog/SKILL.md) | Staged meta-workflow for building an independent, traceable, evidence-verified scientific literature catalog harness (contract → arXiv acquisition → isolated extraction & validation). | Python 3 (`pip install -r skills/build-domain-catalog/requirements.txt`) |
| [`reclaim`](skills/reclaim/SKILL.md) | Reclaim comprehension and architectural ownership of a codebase one deep module at a time through plain-language specs, differential tests, independent code reviews, and interactive acceptances. | Depends on [mattpocock/skills](https://github.com/mattpocock/skills) (`codebase-design`, `grilling`, `domain-modeling`, `tdd`, `code-review`) |

### Note on `reclaim` dependencies

`reclaim` orchestrates several foundational skills from [Matt Pocock's `skills` repository](https://github.com/mattpocock/skills) (`codebase-design`, `grilling`, `domain-modeling`, `tdd`, and `code-review`). Install them before using `reclaim`:

```bash
npx skills add mattpocock/skills
```

## License

Released under the [MIT License](LICENSE). Third-party reference materials included inside individual skills (such as the Gaia DPAC pre-release data model draft in `skills/gaia-dr4-data-model/resources/`) remain subject to their respective licenses and citation terms.
