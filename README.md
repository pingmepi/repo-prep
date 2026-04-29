# repo-prep

A Claude Code plugin for **interviewing about codebases** and **auditing doc/code drift**.

Two skills, two slash commands, one install:

- **`/repo-prep:interview-prep <role>`** — generate a role-tailored interview-prep FAQ from the current repo. 13 role lenses (Backend, Frontend, ML, AI Engineer, DevRel, Security, EM, PM, Data, LLM Researcher, AI Product Builder, Full-Stack, General SWE). Five FAQ categories per role (walk-me-through / common technical / deep dive / tradeoffs / curveballs) plus a cheat sheet.
- **`/repo-prep:docs-audit`** — audit the current repo for drift between its docs and its code. Seven categories: stale instructions, removed APIs, undocumented features, env/config drift, stale comments, broken test claims, version drift. Plus dead-link scanning. Cache-aware: re-runs only when source/doc files change.

The audit runs as a sub-step before FAQ generation, so the FAQ doesn't quote claims that aren't true anymore. HIGH-severity drift becomes "the README says X but the code does Y" curveball questions.

## Install

```bash
# in any Claude Code session:
/plugin marketplace add pingmepi/repo-prep
/plugin install repo-prep@repo-prep
```

Then `/help` will show the namespaced commands.

## Usage

```
/repo-prep:interview-prep "Senior Backend Engineer at fintech"
/repo-prep:docs-audit              # uses cache if fresh
/repo-prep:docs-audit --fresh      # forces a re-scan
```

The interview-prep command writes `interview-prep/<role-slug>.md` in the current repo. The audit command writes `docs-alignment-report.md` and `.alignment-cache.json` in the repo root.

## What's inside

```
plugins/repo-prep/
├── skills/
│   ├── repo-interview-prep/      # FAQ generator with 13 role lenses
│   └── codebase-docs-alignment/  # drift detection (7 categories + dead-link)
└── commands/
    ├── interview-prep.md
    └── docs-audit.md
```

The skills are designed to be composable: `repo-interview-prep` calls `codebase-docs-alignment` internally, but each can be invoked on its own.

## Privacy

The plugin only reads files in the repo you point it at. It writes outputs into the repo (`interview-prep/`, `docs-alignment-report.md`, `.alignment-cache.json`) — review the diffs before committing. Nothing is sent anywhere outside your normal Claude Code session.

## License

MIT — see [LICENSE](LICENSE).

## Receipts

`receipts/` contains `docs-audit` runs against well-known OSS repos, with the alignment cache JSON checked in. Useful as worked examples of what the tool finds in the wild.
