---
name: repo-interview-prep
description: Generate a role-tailored interview-prep FAQ from a checked-out repository. The user provides the role they are interviewing for; the skill mines codebase + docs and produces grounded questions across architecture, common technical asks, deep dives, tradeoffs, and gotchas — with a quick-reference cheat sheet at the end. Use when the user asks "build interview FAQs for this repo", "what would they ask me about this codebase for an X role?", "interview prep for this codebase", or invokes the skill directly with a role argument. Always trigger when the user provides a target role alongside a codebase. Internally calls `codebase-docs-alignment` (cache-aware) so FAQs are not built on misleading docs.
---

# Repo Interview Prep

## Overview

Generate a structured, role-tailored interview FAQ from a checked-out repository. Every answer is grounded in observable code/config, with file references the user can study. Discrepancies between docs and code are surfaced inline so the user is not misled — and become candidate "gotcha" questions.

## Inputs

- **Required:** the role the user is applying for, as a free-text string (e.g. "Senior Backend Engineer", "ML Platform Engineer", "AI Engineer", "Frontend — React/Next.js", "Security Engineer").
- **Required:** a checked-out repository accessible via `Read` / `Grep` (the user's working directory or a path they specify).

If the role is missing, ask once: "What role are you interviewing for? (Be specific — 'Senior Backend Engineer at a fintech' is more useful than 'Engineer'.)"

If the repo is unclear, confirm the path before scanning.

## Workflow

The skill runs in two phases. Phase 1 is **cache-aware** so it doesn't waste compute when alignment was already checked recently.

### Phase 1 — Alignment check (cache-aware)

Goal: know which doc claims are reliable before quoting them in answers. Do **not** unconditionally re-scan.

1. **Look for an existing alignment cache** at `<repo-root>/.alignment-cache.json` or `docs-alignment-report.md`. The `codebase-docs-alignment` skill produces these.
2. **If cache is fresh** (mtime newer than most recently modified source/doc file, and `tool_version` matches): **reuse it.** Tell the user: "Reusing alignment cache from <date> — N findings (H high / M med / L low)."
3. **If cache is stale or missing:** invoke the `codebase-docs-alignment` skill as a sub-step. Pass `mode=sub-skill` so it returns findings in-memory and writes the cache without producing a separate user-facing report.
4. **If the user explicitly says** "skip the alignment check" or "the codebase was just indexed/audited, don't re-scan": **skip Phase 1 entirely.** Note in the FAQ output that alignment was skipped at user request.

Use the findings (or skipped-status) for two things in Phase 2:
- **Inline ⚠️ flags** on any FAQ answer that quotes a doc claim found to be HIGH or MED severity drift.
- **Curveball candidates:** every HIGH finding becomes a candidate question for Category 5 ("Curveballs & Gotchas") in the form: "The README says X, but the code does Y — how would you explain this?"

### Phase 2 — FAQ generation

#### Step 2.1 — Pick the role lens

Map the user's role string to one of the 13 lenses in `references/role_lenses.md`. The lens determines vocabulary, question patterns, and which repo signals to mine.

Available lenses: Backend / Frontend / Full Stack / ML or AI Engineer / AI Engineer (LLM) / AI Product Builder / LLM Researcher (Applied) / DevOps-Platform-SRE / Data Engineer / Engineering Manager / Product Manager / Developer Advocate / Security Engineer / General SWE (fallback).

Bucket the role string by keyword match against the lens table in `references/role_lenses.md`. If multiple lenses are plausible (e.g. "Full-stack with ML"), pick the dominant lens and pull 1–2 question patterns from the secondary one.

#### Step 2.2 — Survey the repo

Build a one-paragraph mental map by reading:

- Top-level directories (`ls` the root).
- Package manifests: `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `Gemfile`, `composer.json`.
- `README.md`, `ARCHITECTURE.md`, `DESIGN.md`, anything in `docs/`.
- Entry-point files (`index.{js,ts}`, `main.py`, `app.go`, `lib.rs`, `cmd/`).
- CI config (`.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`).
- Key infra/deploy files (`Dockerfile`, `docker-compose.yml`, `terraform/`, `helm/`).

Use the role lens to focus deeper reads on the role-relevant subsystems (see `references/role_lenses.md` for "repo signals to look for" per lens).

#### Step 2.3 — Generate FAQ across 5 categories

Produce questions in the five categories defined in `references/question_categories.md`. Tailor depth and emphasis to the role:

1. **Walk Me Through It** — high-level architecture & overview (3–5 questions).
2. **Common Technical Questions** — stack/framework/pattern-specific, likely to come up in any interview about this repo (4–6 questions).
3. **Deep-Dive / Hard Questions** — non-obvious decisions, scaling concerns, failure modes (3–5 questions).
4. **Tradeoffs & Design Decisions** — why X over Y, visible architectural tradeoffs (3–5 questions).
5. **Curveballs & Gotchas** — things that look one way but work another, plus HIGH/MED discrepancies from Phase 1 (2–4 questions).

Tailor aggressively: a DevOps FAQ for the same repo should look meaningfully different from an ML Engineer FAQ.

#### Step 2.4 — Render the output

Use the template in `assets/faq_template.md`. Write to `interview-prep/<role-slug>.md` in the repo (creating the `interview-prep/` directory if needed). Slugify the role: lowercase, hyphenate, drop punctuation. Example: `"Senior Backend Engineer"` → `senior-backend-engineer.md`.

If the user prefers stdout, print the rendered markdown instead of writing.

## Quality rules

- **Every answer must be grounded** in something observable: a file, a function, a config key, a test. Never fabricate.
- **Cite paths inline** with `📁 See: path/to/file.ext[:line]` so the user can verify.
- **If docs and code conflict**, show both and prefix with ⚠️. Don't silently pick a side.
- **No filler questions.** "What is X?" is only included if X is genuinely non-obvious in *this* codebase.
- **If the repo is small or sparse**, say so up-front and note which categories have limited signal — do not pad with generic CS questions.
- **Role-tailor aggressively.** A Frontend Engineer FAQ should not include 6 backend architecture questions even if the repo is full-stack.

## Execution checklist

- [ ] Confirm role string (ask once if missing).
- [ ] Confirm repo path.
- [ ] Phase 1: check alignment cache → reuse / refresh / skip per user.
- [ ] Phase 2.1: pick role lens from `references/role_lenses.md`.
- [ ] Phase 2.2: survey repo (mental map paragraph in head).
- [ ] Phase 2.3: generate 5 categories per `references/question_categories.md`.
- [ ] Phase 2.4: render via `assets/faq_template.md` to `interview-prep/<role-slug>.md`.
- [ ] Add ⚠️ inline flags for HIGH/MED discrepancies that touch FAQ topics.
- [ ] Add Quick-Reference Cheat Sheet at the bottom.
- [ ] Tell the user where the file was written (or print to stdout).

## Resources

- `references/role_lenses.md` — 13 role lenses, each with core concerns, question patterns, and repo signals to mine. Includes a keyword bucket guide for mapping free-text role strings.
- `references/question_categories.md` — the 5 FAQ categories with templates, depth guidance, and worked examples.
- `assets/faq_template.md` — output markdown scaffold with placeholder sections for repo map, alignment caveats, the 5 categories, and the cheat sheet.
