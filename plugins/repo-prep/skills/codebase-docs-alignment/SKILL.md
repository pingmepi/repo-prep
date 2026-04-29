---
name: codebase-docs-alignment
description: Audit a repository for drift between its documentation and current code state — stale README claims, removed APIs still documented, undocumented features, env-var/config drift, stale comments and docstrings, broken test claims, version drift, dead markdown links, and command-rot. Use when the user asks "are our docs up to date?", "audit the README", "find drift between docs and code", or before publishing a release. Also invoked as a pre-step by the `repo-interview-prep` skill so its FAQs are not built on misleading docs.
---

# Codebase Docs Alignment

## Overview

Walk a repository's documentation against its actual code state and produce a structured discrepancy report. Each finding is categorized, scored HIGH / MED / LOW, and accompanied by a one-line suggested fix. Run this before a release, before onboarding new contributors, or before another skill (e.g. `repo-interview-prep`) consumes the docs as ground truth.

## When to invoke

- User asks to audit docs, README, or `docs/`.
- User mentions doc drift, stale documentation, or "do our docs match the code?"
- Another skill calls this as a sub-step (e.g. `repo-interview-prep` runs it before FAQ generation).
- Pre-release checklist work.

Skip when: the repo has no docs (`README.md` smaller than ~10 lines and no `docs/` directory) — say so and stop.

## Workflow

### Step 0 — Check for a fresh cached report (skip work if possible)

Before scanning anything, look for a cached report at one of:

- `<repo-root>/docs-alignment-report.md`
- `<repo-root>/.alignment-cache.json` (machine-readable variant for sub-skill callers)

A cached report is **fresh** if **all** of these hold:

1. The cache file exists and is non-empty.
2. Its mtime is newer than the most-recently-modified file in the doc set AND in the source tree (use `git log -1 --format=%ct` if the repo is a git repo; fall back to `find`-based mtime scan).
3. The cache header records a `tool-version` matching this skill's current version (defined at the top of `references/discrepancy_categories.md`; bump it when categories change).

If fresh: **return the cached findings and stop.** Tell the caller (or user) "reused alignment cache from <date>."

If stale or missing: proceed to Step 1.

If the user explicitly says "skip the alignment check" or the calling skill passes `skip_alignment=true`, return an empty findings object with `status: "skipped"` and stop. Do not write a cache file in this case.

### Step 1 — Enumerate doc surfaces

Collect every doc surface in scope:

- Root markdown: `README.md`, `CONTRIBUTING.md`, `CHANGELOG.md`, `ARCHITECTURE.md`, `DESIGN.md`, `SECURITY.md`.
- Recursive: every `*.md` and `*.mdx` under `docs/`.
- API specs: `openapi.yaml`, `openapi.json`, `swagger.json`.
- Env templates: `.env.example`, `.env.template`, `env.sample`.
- Inline docstrings of public modules — only if the user explicitly asks for code-comment auditing (skip by default; too noisy).

Skip `node_modules/`, `.venv/`, `vendor/`, `dist/`, `build/`, `target/`, `.git/`.

### Step 2 — Run each discrepancy check

Read `references/discrepancy_categories.md` for full detection heuristics, examples, and false-positive watchouts. Run each of the seven categories:

1. **stale-instruction** — setup, install, run, or build commands in docs that no longer work (covers command-rot too: renamed flags, removed subcommands, replaced package managers).
2. **removed-api** — symbols (functions, classes, CLI subcommands, env vars, config keys, HTTP routes, OpenAPI endpoints) documented but no longer present in code.
3. **undocumented-feature** — major user-facing surfaces in code (public exports, top-level CLI subcommands, primary endpoints, key config keys) with no doc mention.
4. **config-env-drift** — env vars or config keys listed in `.env.example` / docs but never read by code, OR read by code but not listed anywhere users would find them.
5. **stale-comments-docstrings** — function docstrings or top-level comments that describe old behavior (parameter names changed, return types changed, "temporary" hacks present for years).
6. **test-claim-mismatch** — skipped tests undocumented as such, test files importing modules that no longer exist, or "fully tested" claims that don't survive a coverage spot-check.
7. **version-drift** — version numbers, supported-runtime statements, or dependency versions in docs/badges disagreeing with `package.json` / `pyproject.toml` / `Cargo.toml` / `go.mod` / lock files.

Plus one tooling-assisted check:

- **dead-link** — relative markdown links pointing at files that no longer exist. Run the bundled script:

  ```bash
  python3 scripts/find_dead_doc_links.py <repo-root>
  ```

  Pure stdlib, no install. Prints `<source.md>:<line>: [text] -> <missing-target>`.

### Step 3 — Assemble the report

Emit a single markdown report with this exact shape:

```
# Docs Alignment Report — <repo-name>

Scanned <N> doc surfaces against <M> code files on <date>.

## Summary
- HIGH: <count>     (would mislead someone in setup, usage, or an interview answer)
- MED:  <count>     (noticeable, can trip a careful reader, doesn't break core understanding)
- LOW:  <count>     (cosmetic, stale comment, minor inconsistency)

## Findings

### [<severity>] <category> — <one-line title>
**File:** path/to/doc.md:LINE
**Says:** <quoted claim from docs>
**Actually:** <what the code shows>
**Fix:** <one-sentence suggested edit>

## Clean Areas
- <area where docs and code agree, e.g. "API spec matches handlers in src/routes/">
```

Order findings: HIGH → MED → LOW; within a tier, group by category.

### Step 4 — Hand off and write cache

**Direct invocation:** write the human-readable report to `docs-alignment-report.md` and a machine-readable cache to `.alignment-cache.json` (both in the repo root). The cache enables Step 0 to skip work on subsequent runs. The cache must include:

```json
{
  "tool_version": "<from references/discrepancy_categories.md header>",
  "generated_at": "<ISO-8601 UTC>",
  "repo_head": "<git rev-parse HEAD if available, else null>",
  "scanned_doc_files": <count>,
  "scanned_code_files": <count>,
  "findings": [
    {"severity": "HIGH|MED|LOW", "category": "<one of the seven>", "file": "path:line", "says": "...", "actually": "...", "fix": "..."}
  ],
  "clean_areas": ["..."]
}
```

If the repo is read-only, print the markdown to stdout and skip cache write — Step 0 will simply re-run next time.

**Called as a sub-step (e.g. by `repo-interview-prep`):** return the structured findings object in-memory. Do not write the markdown report. Still write `.alignment-cache.json` so a future run (this skill or another caller) can reuse it. The caller surfaces HIGH/MED items inline as ⚠️ FAQ flags and turns HIGH items into "curveball" interview questions.

## Severity rubric

- **HIGH** — would cause someone to make an incorrect statement in an interview, or cause setup/usage to fail. Examples: install command references a removed package; README's quickstart calls a deleted endpoint; OpenAPI documents a route that doesn't exist.
- **MED** — claim is wrong but a careful reader figures it out. Examples: CLI flag renamed; version badge stale; docstring describes old return type.
- **LOW** — typos, dead links to non-essential files, formatting drift, ancient `// TODO` comments.

## Large-repo prioritization

When the repo has more than ~50 source files, do not exhaustively scan every file. Prioritize:

1. Top-level `README.md` and everything under `/docs`.
2. Entry-point files (`index.{js,ts}`, `main.py`, `app.go`, `lib.rs`).
3. Any OpenAPI / Swagger specs.
4. The most recently modified files (use `git log` if available).
5. Test files in `__tests__/`, `spec/`, `test/`, `tests/`.

Note in the report which areas were sampled vs. exhaustively scanned.

## False-positive watchouts

Per-category guidance lives in `references/discrepancy_categories.md`. Common traps across categories:

- A "removed-api" hit may be re-exported from a different module — grep the whole repo, not just the file the doc points at.
- A "dead-link" may resolve via a static-site rewrite (`mkdocs.yml`, `_redirects`, Docusaurus `sidebars.js`, Next.js rewrites). Note in the report rather than asserting it's broken.
- A "version-drift" hit on a live badge image URL (e.g. `shields.io/...version`) is usually fine — flag only the prose claim next to it.
- A "stale-comments-docstrings" hit on `// TODO` is usually LOW, not MED — don't inflate severity.

## Resources

- `references/discrepancy_categories.md` — detection heuristics, examples, severity guidance, and per-category false-positive watchouts for all seven categories.
- `scripts/find_dead_doc_links.py` — stdlib-only scanner for relative markdown links whose targets are missing.
