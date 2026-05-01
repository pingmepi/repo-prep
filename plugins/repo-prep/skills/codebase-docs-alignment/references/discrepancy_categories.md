# Discrepancy Categories

**tool-version: 2.0.0** — bump this when categories change. The cache-freshness check in `SKILL.md` Step 0 invalidates cached reports whose recorded `tool_version` doesn't match.

Sixteen categories of doc/code drift, plus one tooling-assisted check (dead-link). For each: detection heuristic, a worked example, severity guidance, and false-positive watchouts.

Severity is HIGH / MED / LOW per the rubric in `SKILL.md`.

The categories are grouped:

- **Surface drift (1–7):** the original seven — what users *read* in docs vs. what *exists* in code.
- **Executability drift (8–10):** what users *try to run* in docs vs. what *actually runs*.
- **Consistency drift (11–13):** what docs say in *one place* vs. what they say in *another place* (or in code, named differently).
- **Reference rot (14–16):** *pointers* in docs (diagrams, migration steps, issue/PR links) that no longer line up with reality.
- **Tooling-assisted:** dead-link.

---

## 1. stale-instruction (covers command-rot)

Setup, install, run, build, or test instructions that no longer match current code. Includes renamed CLI flags and removed subcommands.

**Detection heuristic.** Extract every fenced code block tagged `bash`, `sh`, `shell`, `console`, or untagged with a leading `$`. For each command:

- Does the script/binary referenced still exist?
  - `make foo` → grep Makefile.
  - `npm run dev` → check `package.json` `scripts`.
  - `python manage.py X` → confirm subcommand exists.
- Are the flags still supported? Find the argument parser in source (`argparse`, `click`, `commander`, `cobra`, `yargs`) and confirm every flag and subcommand spelling.
- Does the install command match `requirements.txt` / `package.json` / `pyproject.toml`? (e.g., README says `pip install -r requirements.txt` but the project switched to `uv` / `poetry` / `pdm`.)

**Example (HIGH).**
> README: `npm run start:dev`
> `package.json` scripts: `dev`, `build`, `test` (no `start:dev`).
> First-run will fail.

**Example (MED).**
> Docs: `mytool generate --output-dir ./out`
> Argparse defines `--output` only (renamed last release).

**Filter steps (apply before flagging).**
1. Resolve script chains: if a doc command runs a script, follow `Makefile` / `package.json` / `Taskfile.yml` references one level before declaring the target missing. Three or more levels of indirection: note "could not resolve" rather than asserting failure.
2. Inspect the argument parser for aliases: a flag may accept `--output` and `-o` even if docs only show one. A "removed" flag may still be a backwards-compat alias — search for it in the parser config explicitly.
3. Read the section heading: skip any section labeled "legacy", "deprecated", "migration", or "v0.x" — old syntax may be intentional documentation.
4. Check the doc's pinned version: if the file is `docs/v1/setup.md` and the repo is on v2, drift is expected. Note the version context in the report rather than flagging.

---

## 2. removed-api

Symbol (function, class, CLI subcommand, env var, config key, HTTP route, OpenAPI endpoint) is documented but no longer present in code.

**Detection heuristic.** For every backticked identifier in prose and every code-fence content tagged with a language:

- Functions/classes: grep across source for `def NAME` / `class NAME` / `function NAME` / `const NAME =` / `export ... NAME` / `pub fn NAME`.
- CLI subcommands: grep argument parser definitions.
- Env vars: grep for the literal name in source.
- Config keys: check the schema or default config.
- HTTP routes / OpenAPI endpoints: cross-reference `openapi.yaml` / `swagger.json` against actual route registrations (`@app.route`, `app.get`, `r.HandleFunc`, `Router.post`).

**Example (HIGH).**
> `openapi.yaml` documents `POST /users/reset` → no matching handler in `src/routes/`.

**Example (MED).**
> Docs say: "Set `LEGACY_AUTH_TOKEN` to enable…"
> `git grep LEGACY_AUTH_TOKEN` returns no source hits.

**Filter steps (apply before flagging).**
1. Search the entry-point file for re-exports under a new name (`export { foo as bar }`, `__all__ = [...]`). A symbol may still be reachable under an alias.
2. In a monorepo, search the whole tree (every package, not just the one the doc points at). The symbol may live in a sibling package.
3. If the symbol is registered dynamically (decorators applied at import-time, plugin discovery via entry-points, runtime route registration), grep is unreliable — mark as "likely missing, manual verification required" rather than HIGH.

---

## 3. undocumented-feature

Major user-facing surface in code with zero doc mention.

**Detection heuristic.** Identify the top "user-facing" surfaces:

- Public exports from package entry points (`__init__.py`, `index.ts`, `lib.rs`, `mod.rs`).
- Top-level CLI subcommands.
- Primary HTTP endpoints (look for routers, route decorators, `app.get/post`).
- Public config keys and feature flags.

For each, grep the doc set for any mention. Zero mentions in any doc → flag.

**Example (MED).**
> CLI has subcommands `init`, `run`, `audit`. README documents `init` and `run` only. Users won't discover `audit`.

**Example (LOW).**
> A new utility helper is exported from the package entry but not yet in the API reference. Low impact unless it's a primary surface.

**Filter steps.**
1. Skip internal/private surfaces by language convention: leading `_`, `internal/` directory, unexported (lowercase) Go identifiers, `@internal` JSDoc.
2. If the project's only doc surface is `CHANGELOG.md` (no separate user docs / README minimal), CHANGELOG mentions count as "documented."
3. Skip annotations like `@experimental`, `@beta`, `// EXPERIMENTAL`, or "internal use only" near the symbol — deliberate omission.

---

## 4. config-env-drift

Env vars or config keys listed in `.env.example` / docs but never read by code, OR read by code but not listed anywhere users would find them.

**Detection heuristic.** Build two sets:

- **Documented set:** parse `.env.example`, README env section, `docs/configuration.md`, settings module defaults.
- **Used set:** grep `process.env.X`, `os.getenv('X')`, `os.environ['X']`, `std::env::var("X")`, `Deno.env.get('X')`, `viper.GetString("X")`.

Diff the sets. Documented-but-unused → "phantom config." Used-but-undocumented → "ghost config."

Also compare default values: doc-stated default vs. code-stated default vs. required-vs-optional designation.

**Example (MED).**
> `.env.example`: `DATABASE_POOL_SIZE=10`
> `git grep DATABASE_POOL_SIZE`: no source hits. Phantom config — either remove from `.env.example` or wire it up.

**Example (HIGH).**
> Code reads `STRIPE_SECRET_KEY` and crashes if unset.
> `.env.example` does not list it. Onboarding will fail at runtime.

**Filter steps.**
1. Some env vars are read by libraries, not the project's own code (e.g., `OPENAI_API_KEY` consumed by the SDK). Inspect the major dependencies before flagging "ghost config."
2. Multi-environment defaults (dev vs prod) may live in CI / secret manager rather than `.env.example`. Check `.github/workflows/`, `terraform/`, `helm/`, `docker-compose.yml` before flagging.
3. Default-value mismatches (doc says `8080`, code says `3000`) get their own MED finding even when both sides "list" the var.

---

## 5. stale-comments-docstrings

Function docstrings or top-level comments that describe behavior the code no longer has.

**Detection heuristic.** For each public function/class with a docstring:

- Parameter names in the docstring vs. actual signature (signature-shape drift gets its own category — see #9).
- Return type/shape claimed vs. actual return statements.
- "Raises X" claims vs. actual `raise` / `throw` sites.
- "Temporary" / "TODO: remove this" comments older than ~1 year (use `git blame` if available).

Also: top-of-file comments declaring "this module does X" when the module has been refactored to do Y.

**Example (MED).**
> `auth.js` docstring says "returns JWT" → function actually returns a session cookie.

**Example (LOW).**
> `// TODO: remove this hack` — added 3 years ago, still present.

**Filter steps.**
1. Audit only public APIs and entry points; private helpers are too noisy.
2. Some "TODO" comments are intentional documentation of known constraints. If the comment explains *why* the workaround exists, leave it alone.
3. Auto-generated docstrings (some ORMs, RPC stubs) may be regenerated each build — mismatch against current schema is a tooling issue, not a doc issue. Flag once at the source of generation rather than per-symbol.

---

## 6. test-claim-mismatch

Tests claimed to cover a feature actually skipped, broken, or absent.

**Detection heuristic.**

- Skipped tests: grep for `xit(`, `xdescribe(`, `it.skip(`, `@pytest.mark.skip`, `@unittest.skip`, `t.Skip()`, `#[ignore]`. Cross-reference with docs claiming "fully tested" or "100% coverage."
- Dead test imports: test files importing modules/symbols that no longer exist. Run the test discovery (`pytest --collect-only`, `npm test -- --listTests`) if available; collection errors flag drift.
- Coverage gaps: critical paths (auth, payments, primary endpoints) with zero corresponding test files.
- Test assertions contradicting production code (rare but high-signal — e.g., test asserts old return shape while code returns new shape, indicating someone updated code but not tests, or vice versa).

**Example (HIGH).**
> README: "All payment flows are covered by integration tests."
> `tests/payments/` contains 3 files, all wrapped in `@pytest.mark.skip("flaky")`.

**Example (MED).**
> `tests/auth_test.py` imports `from auth import legacy_login` — `legacy_login` was removed in last refactor; test won't even collect.

**Filter steps.**
1. Tests may be deliberately skipped on CI but run locally (gated by env var). Read the skip-decorator reason before flagging.
2. Without access to a real coverage tool, "coverage gap" is a heuristic. Mark as "likely uncovered" rather than asserting.
3. Snapshot tests that match against old data files may report green while testing nothing meaningful — a separate concern, note as an aside.

---

## 7. version-drift

Version numbers, supported-runtime statements, or dependency versions in docs/badges disagreeing with manifests/lockfiles.

**Detection heuristic.** Extract version mentions from docs:

- Runtime support: "Requires Python 3.X+", "Node 18+", "Go 1.21+".
- Badges: shields.io URLs and similar (`...version-X.Y.Z`).
- Pinned-version install commands: `pip install pkg==1.2.3`.
- Dependency claims: "Built on Express 4.x".

Compare against:

- `pyproject.toml` `requires-python` / `python_requires`.
- `package.json` `engines.node` and `dependencies` versions.
- `go.mod` `go` directive.
- `Cargo.toml` `rust-version`.
- Lock files: `package-lock.json`, `poetry.lock`, `uv.lock`, `Cargo.lock`, `go.sum`.

**Example (MED).**
> README badge prose: "Python 3.9+"
> `pyproject.toml`: `requires-python = ">=3.11"` — users on 3.9 will hit install failures.

**Example (LOW).**
> README says "built with Express 4.x" → `package-lock.json` shows Express `5.0.1`.

**Filter steps.**
1. Live badge images (shields.io fetching from GitHub releases) auto-update — flag the prose claim, not the badge URL.
2. Some projects intentionally support a wider runtime range than they test. Check the CI matrix (`.github/workflows/test.yml`) before flagging the lower bound.
3. Lock-file version exceeding manifest range is a manifest issue (`^4.0` resolving to `5.0.1`), not docs drift — out of scope for this category.

---

## 8. snippet-executability

Code-fenced example snippets in docs (Python, JS, TS, Go, Rust, etc.) that import or call symbols that no longer exist, or whose static shape would fail today. Distinct from `stale-instruction` (which targets shell commands) and `removed-api` (which checks backticked names in prose).

**Detection heuristic.** For every fenced block tagged with a programming language:

1. Extract every `import` / `require` / `use` / `from X import Y` line.
2. Resolve each import target against the current source tree. Missing module or missing named export → flag.
3. Extract every function / method call where the receiver is a project symbol. Cross-reference signature in source.
4. For typed languages (TS, Rust, Go), if the snippet does `obj.field` or `Type<T>`, check the type still exposes that field / accepts that generic.

**Example (HIGH).**
> `README.md` snippet:
> ```python
> from myproj.client import Client
> c = Client(api_key="...")
> c.search("query", limit=10)
> ```
> Code: `Client.search` no longer accepts `limit`; renamed to `top_k`. Users copy-pasting will hit a `TypeError`.

**Example (MED).**
> Doc snippet imports `from myproj.utils import retry` — `retry` was moved to `myproj.retry`. Re-exported from `utils` for one release as a deprecation shim, but the shim will be removed next minor.

**Filter steps.**
1. Skip blocks tagged `text`, `output`, `console`, `diff`, or untagged blocks that don't begin with code-like tokens — they're not meant to be runnable.
2. If the snippet uses a placeholder like `<your-key>` or `...`, only check the structural shape (imports, call shape), not literal values.
3. Pseudo-code or "conceptual" examples (often in design docs) may be intentionally aspirational. Look at the surrounding heading — "Future API", "Proposal", "Sketch" — and downgrade or skip.

---

## 9. signature-drift

Function or method signature documented one way, defined another. Stronger than `stale-comments-docstrings` (which only catches param-name mismatches inline) — this catches structural changes: added required params, changed defaults, switched positional → keyword-only, return type shape changes.

**Detection heuristic.** For every signature documented in a code fence or in a backtick run (`foo(a, b, *, c)`):

1. Locate the actual definition.
2. Compare arity, required-vs-optional, keyword-only marker, default values, return type (if annotated), and async-ness.
3. Flag any mismatch — even if the *names* still line up — because callers will break.

**Example (HIGH).**
> Docs: `client.embed(text: str) -> list[float]`
> Code: `async def embed(self, texts: list[str], *, model: str) -> list[list[float]]`
> Every documented call shape is wrong: sync→async, single→batch, missing required `model`.

**Example (MED).**
> Docs: `def parse(input)` — Code: `def parse(input, *, strict=True)`. Default `strict=True` may have changed user-observable behavior even though calls still work positionally.

**Filter steps.**
1. If the project ships type stubs or `.pyi` files, prefer those as the source of truth for the signature comparison.
2. Overloads (`@overload` in Python, function overloads in TS) require comparing each variant. Don't flag as drift if at least one overload matches the docs.
3. Variadic signatures (`*args, **kwargs`) accept anything — don't flag a doc that shows specific args as "drifted" unless the underlying impl also constrains them.

---

## 10. example-output-drift

Docs show an example output (CLI stdout, JSON response body, log line, error message) that no longer matches what the current code produces.

**Detection heuristic.** For every fenced block tagged `output`, `console`, `json`, `text`, or following a "produces:" / "returns:" / "you'll see:" cue line:

1. Identify what produced it (a CLI invocation? An API call? A function return?).
2. If it's a JSON response with a known schema (OpenAPI, dataclass, Pydantic model, struct), diff the documented keys against the current schema. Missing or extra keys → flag.
3. If it's a CLI banner / version string, extract the version and compare to current `--version` output (or to the manifest).
4. If it's an error message, grep source for the exact string. Missing → flag.

**Example (HIGH).**
> Docs: `$ mytool --version` → `mytool 1.2.3` — current `cli.py` returns `mytool v2.0.0-beta`.

**Example (MED).**
> Docs show JSON response with `"created_at": "2023-01-01T00:00:00Z"` — current schema renamed the field to `createdAt` (camelCase) but docs still show `created_at`.

**Filter steps.**
1. Outputs containing wall-clock timestamps, UUIDs, port numbers, or PIDs vary per run — compare structure / field names, not values.
2. Pretty-printed vs. minified JSON is a formatting choice, not drift. Compare parsed shapes.
3. ANSI color codes / terminal escape sequences in docs are formatting only — strip before diffing.

---

## 11. terminology-drift

Same concept named differently across docs vs. code (or across two doc surfaces). Confuses readers and signals weak doc maintenance.

**Detection heuristic.** Build a small glossary of "load-bearing nouns" in the docs — terms used 5+ times in the doc set that name a domain concept. For each:

1. Grep source for the same term and reasonable casing variants.
2. If the source uses a *different* dominant noun for the same concept, flag.
3. Heuristic for "same concept": shared neighbor words (e.g., docs say "tenant.id"; code shows `workspace.id` in the same call shape).

**Example (MED).**
> Docs talk about "tenants" throughout the README. Source consistently uses `Workspace`, `workspace_id`, `WorkspaceContext`. New contributors waste 30 minutes mapping the two vocabularies.

**Example (LOW).**
> Docs say "endpoint" in some places and "route" in others to mean the same thing. Annoying, not blocking.

**Filter steps.**
1. Synonyms with established conventions are not drift: "user" / "account" / "principal" may be deliberately distinct in domain models. Check the glossary or a `types.py` / `models.ts` file before flagging.
2. Marketing-tier docs (landing pages, top of README) may use friendlier terms while internal docs use the technical ones — flag only if the *technical* docs don't bridge the two.
3. If the code uses both terms (legacy + new), the doc choosing one is fine — flag only when docs use a term that has *no* presence in code.

---

## 12. cross-doc-inconsistency

Two doc surfaces (README, CHANGELOG, ARCHITECTURE, docs/, OpenAPI, tutorials) make claims that disagree with each other about the same fact — prose facts (versions, stack, status) or structural shape (same callable / endpoint described differently).

**Detection heuristic — prose facts.** Pick fact types that tend to be repeated across docs and compare:

- Latest version number (README badge / banner, CHANGELOG top entry, package manifest).
- Stack list ("we use X, Y, Z") in README vs. ARCHITECTURE.
- Quickstart / installation steps — should match if duplicated.
- Public API surface count — README "5 endpoints", OpenAPI documents 7.
- Project status: README says "production-ready", `docs/status.md` says "alpha".

**Detection heuristic — structural shape.** When the same function / endpoint / type appears in multiple doc surfaces, compare:

- Parameter list and order.
- Return / response shape.
- Required-vs-optional flags.
- Status codes and error shapes.

**Example (MED) — prose.**
> README: "Latest: v1.2.0" — CHANGELOG top entry: `## [1.4.0] - 2026-03-01`. Two-version drift in the README.

**Example (HIGH) — prose.**
> README quickstart: `pip install foo && foo serve`. `docs/getting-started.md`: `uv tool install foo && foo run`. Two contradictory paths; new users won't know which is current.

**Example (MED) — structural.**
> `README.md` documents `POST /tasks` with body `{title, due}`. `openapi.yaml` documents the same route with body `{title, due, priority}`. One of them is out of date relative to the other (and possibly to the handler — that's a separate finding under #2 / #9).

**Filter steps.**
1. CHANGELOG and README intentionally serve different audiences — light tone differences are not drift. Flag only when *facts* disagree.
2. If one of the disagreeing surfaces is clearly archival (e.g., `docs/v1/`), skip — covered by `stale-instruction` filter step 4.
3. When multiple surfaces disagree, point to the manifest / source as ground truth and report which surfaces differ.
4. If only one of the doc surfaces is auto-generated (e.g., OpenAPI emitted from code annotations), prefer it as ground truth for the structural shape check.
5. Tutorials may simplify by omitting optional fields — that's not drift unless the omitted field is required.

---

## 13. diagram-reference-drift

Architecture diagrams (Mermaid, PlantUML, ASCII art, embedded images) reference components, services, files, or endpoints that no longer exist or have been renamed.

**Detection heuristic.** For each diagram source:

- Mermaid / PlantUML: parse node labels and edge labels. Treat each unique label as a candidate symbol — grep source for matching service names, file names, or component identifiers.
- ASCII boxes-and-arrows: extract capitalized multi-word phrases ("AuthService", "Order Worker") and grep similarly.
- Image diagrams (PNG / SVG embedded in docs): note the image path and last-modified date. If the surrounding prose mentions component names not present in code, flag.

**Example (HIGH).**
> ARCHITECTURE.md Mermaid diagram shows `AuthService → BillingService → Stripe`. Source has no `BillingService` directory, package, or class — replaced by `subscriptions/` six months ago. New contributors form a wrong mental model.

**Example (LOW).**
> Diagram still labels a renamed worker by its old name (`EmailDispatcher` → `Notifier`). Confusing but not architecturally misleading.

**Filter steps.**
1. Diagrams often abstract — a label "Database" doesn't correspond to a file. Only flag specific named components, not generic infra labels.
2. Image diagrams without source files (raw PNGs) can't be auto-updated — flag once with "image diagram out of date; consider replacing with a Mermaid source."
3. If a label matches multiple plausible symbols (e.g., "Worker" in a project with five worker classes), don't flag — too noisy.

---

## 14. migration-guide-drift

"Before / After" code blocks in upgrade guides whose "After" no longer matches current code, or whose migration steps target a version that has since been superseded.

**Detection heuristic.** For each `MIGRATING.md` / `UPGRADE.md` / `docs/upgrade/*.md` / "Migrating from X" section:

1. Identify the target version of the guide ("Migrating to v2.0").
2. If the current version is past that target by more than one major, the guide may itself be stale — flag and recommend archive.
3. For each "After" code block, treat it like a snippet-executability check (#8) against the current code state. The "After" block, by definition, claims to show current best practice.
4. For each migration step (e.g., "rename `oldFn` to `newFn`"), check that `newFn` still exists with the documented shape.

**Example (HIGH).**
> `MIGRATING.md` "Migrating from v1 to v2" shows the new API as `client.post(endpoint, data=...)`. Current v3 client uses `client.request("POST", endpoint, json=...)`. Anyone reading this guide today gets misled.

**Example (MED).**
> `UPGRADE.md` step says "delete the old `config.yaml`" — the file was renamed to `settings.yaml`, so the instruction is stale.

**Filter steps.**
1. Multiple migration guides may coexist intentionally (one per major). Each is scoped to its own target version. Compare each guide's "After" to the version it targets, not to the current head — except where the guide claims to describe "current" practice.
2. If the guide is the *only* place where a migration step is documented, removing it would lose history. Recommend marking the guide as `## v1 → v2 (archived)` rather than deleting.

---

## 15. stale-issue-pr-ref

Docs link to a GitHub / GitLab issue, PR, commit SHA, or external bug tracker reference that has been closed-as-wontfix, reverted, superseded, or otherwise no longer represents the current state.

**Detection heuristic.**

- Extract every `#NNN`, full URL to an issue/PR, and full or short commit SHA from doc prose.
- For URL references, fetch issue/PR state via `gh issue view` / `gh pr view` (or the API). State `closed` with reason `not_planned` / `duplicate` / `wontfix` → flag.
- For commit SHAs, run `git log -1 SHA --format='%s %H'`. If the SHA isn't reachable from the current branch (rebased / squashed away), flag.
- For inline references like "fixed in #123": confirm the PR was actually merged (not closed without merge).

**Example (MED).**
> `docs/known-issues.md`: "See #412 for the multi-tenant bug". PR #412 was closed-as-not-planned eight months ago; the bug actually got fixed via #501. Reader follows a dead link.

**Example (LOW).**
> A footnote references a 7-character commit SHA that has since been squashed during a release rebase. Pointer rot, not a correctness issue.

**Filter steps.**
1. Closed-and-merged PRs/issues are usually fine references — flag only when the resolution is `not planned` / `wontfix` / `duplicate`, or when a PR was closed without merge.
2. CHANGELOG entries reference closed PRs by design — that's the format. Skip CHANGELOG for this check unless the PR was reverted.
3. Without network access, fall back to: (a) commit-SHA reachability via `git log`, (b) flagging any link to an external bug tracker as "verify manually."

---

## 16. docstring-example-drift

Runnable example blocks inside docstrings — Python doctests (`>>> foo(1)`), JSDoc `@example`, rustdoc fenced examples — whose code or expected output no longer matches current behavior.

**Detection heuristic.**

- Python: parse `>>> ` and `... ` lines; if a doctest runner is available (`python -m doctest path/to/module.py`), execute and capture failures.
- JSDoc: extract content of `@example` blocks; treat each as a snippet-executability check (#8).
- rustdoc: rust examples in `///` are compiled by `cargo test --doc` — if available, run and surface failures.
- Without a runner: do static checks per #8 (imports resolve, calls match signatures).

**Example (HIGH).**
> Python module docstring:
> ```
> >>> tokenize("hello world")
> ['hello', 'world']
> ```
> Current `tokenize` returns `['hello', ' ', 'world']` (preserves whitespace). Doctest fails on first run.

**Example (MED).**
> JSDoc `@example` references a constructor that now requires an options object; example would throw at construction.

**Filter steps.**
1. Doctests with `# doctest: +SKIP` or `# doctest: +ELLIPSIS` are intentionally not strictly checked — respect the directive.
2. rustdoc `no_run` / `ignore` blocks are documentation-only by design.
3. JSDoc examples often elide setup (`// ...`) — apply the snippet-executability filter step 2.

---

## Tooling-assisted: dead-link

Relative markdown link whose target file no longer exists.

**Detection heuristic.** Use `scripts/find_dead_doc_links.py`. It walks all `*.md` / `*.mdx` files, parses `[text](path)` and `[text][ref]` patterns, ignores fenced code blocks, and reports relative links whose resolved path doesn't exist.

**Example (MED).**
> `docs/setup.md` line 14: `See [auth flow](../architecture/auth.md)` — file deleted.

**Example (LOW).**
> `CHANGELOG.md` line 230: links to a renamed migration guide. Low-traffic doc, low impact.

**Filter steps.**
1. Static-site generators have rewrite rules. Check `mkdocs.yml`, `_redirects`, Docusaurus `sidebars.js`, Next.js rewrites before asserting a link is broken.
2. Anchor-only links (`#section`) require parsing the target file's headings — handle as best-effort, don't fail loud.
3. Absolute URLs (`http(s)://`) are out of scope for this script — covered partially by category #16 for issue/PR/commit URLs.

---

## Cross-cutting: large-repo prioritization

When the repo has more than ~50 source files, prioritize per `SKILL.md` Step 2 large-repo guidance: top-level docs, entry-point files, OpenAPI specs, recently-modified files, test files. Note in the report which areas were sampled vs. exhaustively scanned.

For categories that require executing examples (#8, #10 partially, #15, #17), running everything on a large repo is expensive — sample to ~10 representative blocks and note the sample ratio in the report. Full execution can be opted into with `mode=exhaustive`.
