# Discrepancy Categories

**tool-version: 1.0.0** — bump this when categories change. The cache-freshness check in `SKILL.md` Step 0 invalidates cached reports whose recorded `tool_version` doesn't match.

Seven categories of doc/code drift, plus one tooling-assisted check (dead-link). For each: detection heuristic, a worked example, severity guidance, and false-positive watchouts.

Severity is HIGH / MED / LOW per the rubric in `SKILL.md`.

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

**Watchouts.**
- Some scripts wrap others (`Makefile` → `npm run X`); chase the chain before flagging.
- Tutorial docs may intentionally show old syntax for migration guides — check if the section header says "legacy" or "deprecated."
- CLIs may accept aliases (`--output` and `-o`); inspect the parser config for aliases before flagging.
- Docs pinned to an older release may have intentional command-rot. Note the version context in the report.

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

**Watchouts.**
- Symbol may be re-exported under a new name. Search the entry-point file for any new export aliasing.
- In a monorepo, the symbol may live in a sibling package. Check the whole tree before flagging.
- Auto-generated routes (decorators applied at runtime, dynamic plugin discovery) may not be greppable — note as "likely missing, manual verification required."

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

**Watchouts.**
- Don't flag internal/private surfaces. Use language conventions: leading `_`, `internal/` directory, unexported (lowercase) Go identifiers.
- Don't flag features documented only in CHANGELOG if the project has no separate user docs — that may be the intended doc surface.
- Beta or experimental features sometimes deliberately omit docs. Look for `@experimental`, `@beta`, or "internal use only" annotations near the symbol.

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

**Watchouts.**
- Some env vars are read by libraries, not the project's own code (e.g., `OPENAI_API_KEY` consumed by the SDK). Grep the `node_modules` / `site-packages` of major deps before flagging.
- Multi-environment defaults (dev vs prod) may live in CI/secret manager rather than `.env.example`. Check `.github/workflows/`, `terraform/`, etc. before flagging "ghost config."

---

## 5. stale-comments-docstrings

Function docstrings or top-level comments that describe behavior the code no longer has.

**Detection heuristic.** For each public function/class with a docstring:

- Parameter names in the docstring vs. actual signature.
- Return type/shape claimed vs. actual return statements.
- "Raises X" claims vs. actual `raise` / `throw` sites.
- "Temporary" / "TODO: remove this" comments older than ~1 year (use `git blame` if available).

Also: top-of-file comments declaring "this module does X" when the module has been refactored to do Y.

**Example (MED).**
> `auth.js` docstring says "returns JWT" → function actually returns a session cookie.

**Example (LOW).**
> `// TODO: remove this hack` — added 3 years ago, still present.

**Watchouts.**
- Don't audit every comment; signal-to-noise is bad. Prioritize public APIs and entry points.
- Some "TODO" comments are intentionally kept as documentation of known constraints. If the comment explains *why* the workaround exists, leave it alone.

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

**Watchouts.**
- Tests may be deliberately skipped on CI but run locally (gated by env var). Check skip-decorator reasons before flagging.
- "Coverage gaps" is best-effort without running coverage tooling. If the audit doesn't have access to a coverage report, mark as "likely uncovered" rather than "uncovered."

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

**Watchouts.**
- Live badge images (shields.io fetching from GitHub releases) auto-update — flag the prose claim, not the badge URL.
- Some projects intentionally support a wider range than they test. Check the CI matrix (`.github/workflows/test.yml`) before flagging the lower bound.
- Lock file versions may legitimately exceed manifest ranges (`^4.0` resolving to `5.0.1` is a different bug — that's a manifest issue, not docs drift).

---

## Tooling-assisted: dead-link

Relative markdown link whose target file no longer exists.

**Detection heuristic.** Use `scripts/find_dead_doc_links.py`. It walks all `*.md` / `*.mdx` files, parses `[text](path)` and `[text][ref]` patterns, ignores fenced code blocks, and reports relative links whose resolved path doesn't exist.

**Example (MED).**
> `docs/setup.md` line 14: `See [auth flow](../architecture/auth.md)` — file deleted.

**Example (LOW).**
> `CHANGELOG.md` line 230: links to a renamed migration guide. Low-traffic doc, low impact.

**Watchouts.**
- Static-site generators have rewrite rules. Check `mkdocs.yml`, `_redirects`, Docusaurus `sidebars.js`, Next.js rewrites before asserting a link is broken.
- Anchor-only links (`#section`) require parsing the target file's headings — handle as best-effort, don't fail loud.
- Absolute URLs (`http(s)://`) are out of scope; the script ignores them.

---

## Cross-cutting: large-repo prioritization

When the repo has more than ~50 source files, prioritize per `SKILL.md` Step 2 large-repo guidance: top-level docs, entry-point files, OpenAPI specs, recently-modified files, test files. Note in the report which areas were sampled vs. exhaustively scanned.
