---
name: codebase-docs-alignment
description: Audit a repository for drift between its documentation and current code state. Catches stale instructions, removed/renamed APIs, undocumented features, env-var/config drift, stale comments and docstrings, broken test claims, version drift, non-executable code snippets, signature drift, example-output drift, terminology drift, cross-doc inconsistency, dead diagram references, stale migration guides, broken issue/PR/commit links, drifted docstring examples, and dead markdown links. Use when the user asks "are our docs up to date?", "audit the README", "find drift between docs and code", or before publishing a release. Also invoked as a pre-step by the `customize-faqs` skill so its interview-prep FAQs are not built on misleading docs.
---

# Codebase Docs Alignment

## Overview

Walk a repository's documentation against its actual code state and produce a structured discrepancy report. Each finding is categorized, scored HIGH / MED / LOW, and accompanied by a one-line suggested fix. Run this before a release, before onboarding new contributors, or before another skill (e.g. `customize-faqs`) consumes the docs as ground truth.

## Guiding principle: read the docs the way a stranger would

The single most useful frame for severity and prioritization is the **fresh-reader test**: simulate someone walking into the repo cold — a new contributor on day one, a candidate prepping for an interview, a user pasting the README into a clean Claude session. Would the docs lead them to the right action, or quietly off a cliff?

Apply this frame at three points in the workflow:

1. **Scanning** — when you read each doc surface, ask "would a stranger know what to do next, and is that next action actually correct against the current code?"
2. **Severity** — promote a finding to HIGH whenever following the doc literally would cause setup to fail, an interview answer to be wrong, or a contributor's mental model to be miscalibrated. Demote to LOW when a careful reader would notice and route around it.
3. **Output** — lead each finding with what the reader sees vs. what's true, then the fix. The category tag is for grouping, not the headline.

This framing is borrowed from the way Anthropic's doc-coauthoring workflow ends every drafting session: by reading the doc back through a fresh-context lens to catch what's missing or misleading. Use it as the lens for *every* category check below — not just the obvious user-facing ones.

## When to invoke

- User asks to audit docs, README, or `docs/`.
- User mentions doc drift, stale documentation, or "do our docs match the code?"
- Another skill calls this as a sub-step (e.g. `customize-faqs` runs it before FAQ generation).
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

Read `references/discrepancy_categories.md` for full detection heuristics, examples, and per-category filter steps. Run each of the sixteen categories, grouped:

**Surface drift — what users *read* in docs vs. what *exists* in code:**

1. **stale-instruction** — setup, install, run, or build commands in docs that no longer work (covers command-rot: renamed flags, removed subcommands, replaced package managers).
2. **removed-api** — symbols (functions, classes, CLI subcommands, env vars, config keys, HTTP routes, OpenAPI endpoints) documented but no longer present in code.
3. **undocumented-feature** — major user-facing surfaces in code (public exports, top-level CLI subcommands, primary endpoints, key config keys) with no doc mention.
4. **config-env-drift** — env vars or config keys listed in `.env.example` / docs but never read by code, OR read by code but not listed anywhere users would find them.
5. **stale-comments-docstrings** — function docstrings or top-level comments that describe old behavior (parameter names changed, return types changed, "temporary" hacks present for years).
6. **test-claim-mismatch** — skipped tests undocumented as such, test files importing modules that no longer exist, or "fully tested" claims that don't survive a coverage spot-check.
7. **version-drift** — version numbers, supported-runtime statements, or dependency versions in docs/badges disagreeing with `package.json` / `pyproject.toml` / `Cargo.toml` / `go.mod` / lock files.

**Executability drift — what users *try to run* vs. what *actually runs*:**

8. **snippet-executability** — code-fenced example snippets (Python, JS, TS, Go, Rust, etc.) that import or call symbols that no longer exist or whose static shape would fail today.
9. **signature-drift** — function/method signature documented one way, defined another (added required params, changed defaults, sync→async, single→batch, return-shape change).
10. **example-output-drift** — sample CLI stdout, JSON response body, log line, or error message in docs that no longer matches what the current code produces.

**Consistency drift — what docs say in *one place* vs. what they say *elsewhere*:**

11. **terminology-drift** — same concept named differently across docs vs. code, or across two doc surfaces (e.g. "tenant" in README, "workspace" in source).
12. **cross-doc-inconsistency** — README / CHANGELOG / ARCHITECTURE / OpenAPI / tutorials disagreeing on the same fact (version, install path, status, public surface count) or describing the same callable / endpoint with structurally different shapes.

**Reference rot — *pointers* in docs that no longer line up with reality:**

13. **diagram-reference-drift** — Mermaid / PlantUML / ASCII / image diagrams referencing components, services, files, or endpoints that no longer exist or have been renamed.
14. **migration-guide-drift** — "Before / After" code blocks in `MIGRATING.md` / `UPGRADE.md` whose "After" no longer matches current code, or guides targeting a long-superseded version.
15. **stale-issue-pr-ref** — links to GitHub / GitLab issues, PRs, or commit SHAs that have been closed-as-wontfix, reverted, squashed away, or otherwise no longer represent current state.
16. **docstring-example-drift** — runnable examples inside docstrings (Python doctests, JSDoc `@example`, rustdoc fenced blocks) whose code or expected output no longer matches current behavior.

Plus one tooling-assisted check:

- **dead-link** — relative markdown links pointing at files that no longer exist. Run the bundled script:

  ```bash
  python3 scripts/find_dead_doc_links.py <repo-root>
  ```

  Pure stdlib, no install. Prints `<source.md>:<line>: [text] -> <missing-target>`.

### Step 2.5 — Fresh-reader walkthrough (lightweight)

Before assembling the report, do one explicit pass through the repo's *primary entry doc* (usually `README.md`, occasionally `docs/getting-started.md`) reading it as if you have no prior context:

1. Start at the top. At each instruction, ask: "if I ran this now, against the current code, would it work?"
2. At each conceptual claim ("uses X for Y", "supports Z"), ask: "is this still true in the source?"
3. Note any moment where the doc would silently mislead a stranger. These almost always become HIGH findings, even if they fall under a category that *usually* scores MED.

This pass costs little but catches the cross-category cases that an item-by-item check misses (e.g., the install command works AND the snippet runs, but the conceptual order they're presented in no longer matches the actual flow). Record any such cases as their best-fit category with severity reasoning that cites the fresh-reader impact.

### Step 3 — Assemble the report

Emit a single markdown report with this exact shape:

```
# Docs Alignment Report — <repo-name>

Scanned <N> doc surfaces against <M> code files on <date>.

## Summary
- HIGH: <count>     (a fresh reader following the doc literally would fail or be misled)
- MED:  <count>     (a careful reader notices and routes around it)
- LOW:  <count>     (cosmetic — stale comment, minor inconsistency, dead link in low-traffic doc)

## Top fixes (do these first)
1. <fix-as-imperative-sentence>  — addresses <doc.md:LINE>
2. <fix-as-imperative-sentence>  — addresses <doc.md:LINE>
3. <fix-as-imperative-sentence>  — addresses <doc.md:LINE>

## Findings

### [<severity>] <one-line title — what the reader sees vs. what's true>
**File:** path/to/doc.md:LINE
**Says:** <quoted claim from docs>
**Actually:** <what the code shows>
**Reader impact:** <one phrase — what fails, what gets miscalibrated>
**Fix:** <one-sentence suggested edit>
**Category:** <one of the sixteen, plus "dead-link">

## Clean Areas
- <area where docs and code agree, e.g. "API spec matches handlers in src/routes/">
```

Order findings: HIGH → MED → LOW; within a tier, group by category. The "Top fixes" block is the action-first surface a maintainer reads first — pick the top 3–5 HIGH items and write each as an imperative ("Update README quickstart to call `client.embed(texts=[...])`").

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
    {"severity": "HIGH|MED|LOW", "category": "<one of the sixteen>", "file": "path:line", "says": "...", "actually": "...", "fix": "..."}
  ],
  "clean_areas": ["..."]
}
```

If the repo is read-only, print the markdown to stdout and skip cache write — Step 0 will simply re-run next time.

**Called as a sub-step (e.g. by `customize-faqs`):** return the structured findings object in-memory. Do not write the markdown report. Still write `.alignment-cache.json` so a future run (this skill or another caller) can reuse it. The caller surfaces HIGH/MED items inline as ⚠️ FAQ flags and turns HIGH items into "curveball" interview questions.

## Severity rubric (anchored to the fresh-reader test)

- **HIGH** — a fresh reader following the doc literally would fail, get a wrong answer in an interview, or build a wrong mental model. Examples: install command references a removed package; README's quickstart calls a deleted endpoint; OpenAPI documents a route that doesn't exist; ARCHITECTURE diagram still shows a service that's been split apart.
- **MED** — the claim is wrong but a careful reader figures it out from surrounding context. Examples: CLI flag renamed but the new one is mentioned later; version badge stale; docstring describes the old return type but the current return type is obvious from one call site.
- **LOW** — cosmetic. Typos, dead links to non-essential files, formatting drift, ancient `// TODO` comments. Worth fixing in batch, never worth blocking on.

When unsure between HIGH and MED, ask: "could a candidate confidently state the wrong thing in an interview because of this?" If yes, it's HIGH.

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
