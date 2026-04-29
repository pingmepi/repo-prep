# repo-prep

A Claude Code plugin for **interview prep** and **docs/code drift auditing**.

Three commands, one install:

- **`/repo-prep:customize-faqs <role>`** — combine a pre-built canonical question bank (~50 industry-standard questions for the role) with evidence from the current repo. For each question, find the code that answers it. Add repo-specific deep-dives that only this codebase can answer. Output: `interview-prep/<role-slug>.md`.

- **`/repo-prep:docs-audit`** — audit the current repo for drift between its docs and its code. Seven categories: stale instructions, removed APIs, undocumented features, env/config drift, stale comments, broken test claims, version drift. Plus dead-link scanning. Cache-aware.

- **`/repo-prep:interview-question-bank <role>`** — refresh the canonical question bank for a role by browsing the web (Pass A: base concepts, Pass B: new developments, Pass C: scenario, Pass D: failure modes). The plugin ships with pre-built banks for all 13 roles — run this only when you want to update them.

The question bank covers **13 roles at mid-level (3–8 years WEx):** Backend, Frontend, Full Stack, ML/AI Engineer, AI Engineer (LLM), AI Product Builder, LLM Researcher, DevOps/SRE, Data Engineer, Engineering Manager, Product Manager, Developer Advocate, Security Engineer.

## Install

```bash
# in any Claude Code session:
/plugin marketplace add pingmepi/repo-prep
/plugin install repo-prep@repo-prep
```

Then `/help` will show the namespaced commands.

## Usage

```
/repo-prep:customize-faqs "Senior Backend Engineer"
/repo-prep:customize-faqs "AI Product Manager"

/repo-prep:docs-audit              # uses cache if fresh
/repo-prep:docs-audit --fresh      # forces a re-scan

/repo-prep:interview-question-bank "Security Engineer"  # refresh bank for one role
```

`customize-faqs` writes `interview-prep/<role-slug>.md` in the current repo.  
`docs-audit` writes `docs-alignment-report.md` and `.alignment-cache.json`.

## What's inside

```
plugins/repo-prep/
├── skills/
│   ├── customize-faqs/           # canonical bank + repo evidence mapper
│   │   ├── SKILL.md
│   │   ├── references/evidence_mapping_guide.md
│   │   └── assets/customized-faq-template.md
│   ├── interview-question-bank/  # web-sourced question bank builder
│   │   ├── SKILL.md
│   │   ├── references/{categorization_guide.md, source_strategy.md}
│   │   ├── assets/question-bank-template.md
│   │   └── data/                 # pre-built banks for all 13 roles
│   └── codebase-docs-alignment/  # drift detection (7 categories + dead-link)
└── commands/
    ├── customize-faqs.md
    ├── interview-question-bank.md
    └── docs-audit.md
```

## How it works

`customize-faqs` loads the pre-built question bank for your role, then mines the current repo's code for evidence that answers each canonical question. For a Backend Engineer role, it finds your connection pool config, retry strategy, cache layer, and migration setup — then writes answers that cite those specific files. Questions with no repo evidence are flagged as "prep from first principles." Then it adds 8–12 repo-specific questions that only this codebase can answer.

The `docs-audit` step runs automatically inside `customize-faqs` (cache-aware) so interview answers aren't grounded in stale documentation.

## Privacy

The plugin reads files in the repo you point it at and reads the bundled question bank data files. `interview-question-bank` uses web search to refresh the bank when invoked. Nothing is sent anywhere outside your Claude Code session.

## License

MIT — see [LICENSE](LICENSE).

## Receipts

`receipts/` contains `docs-audit` runs against well-known OSS repos. Useful as worked examples of what the drift detection finds in the wild.
