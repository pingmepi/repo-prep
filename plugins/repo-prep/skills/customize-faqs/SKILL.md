---
name: customize-faqs
description: Generate a complete interview prep document for a target role. Loads the pre-built canonical question bank for the role, maps each question to evidence in the current repo, then appends repo-specific deep-dives. Output covers both industry-standard questions answered with repo evidence and unique questions only this codebase can answer. Use when prepping for an interview about a specific codebase.
---

# Customize FAQs

## Overview

Produce a role-tailored interview prep document in two parts:

- **Section A — Canonical questions + repo evidence:** Take the ~50 industry-standard questions for the role (from the pre-built question bank) and, for each, find the code, config, or docs in THIS repo that demonstrates or answers it. Users walk into interviews able to answer standard questions with concrete evidence from a real codebase.

- **Section B — Repo-specific deep-dives:** Generate 8–12 questions that only THIS repo can answer — questions about architectural choices, unusual patterns, non-obvious trade-offs, and "why is this done this way?" moments unique to this codebase.

## Inputs

- **role** (required): free-text role string — e.g., "Backend Engineer", "ML Platform Engineer". If missing, ask for it before proceeding.
- **repo path** (implicit): the current working directory.

## Workflow

### Step 1 — Validate inputs

Confirm:
1. A role string was provided. If not, ask: "What role are you prepping for? (e.g., Backend Engineer, AI Product Manager)"
2. The current directory looks like a repo (README.md or a package manifest exists). If not, warn and stop.

### Step 2 — Load canonical question bank

Load the question bank for the mapped role from `~/.claude/skills/interview-question-bank/data/<role-slug>.md` (or the bundled path inside the plugin).

If the bank file is missing for this role:
- Warn: "No pre-built question bank found for role '<role>'. Run `/repo-prep:interview-question-bank <role>` to build it first."
- Stop. Do NOT auto-fetch from the web.

Use `references/evidence_mapping_guide.md` to understand which repo signals are relevant for each question category.

### Step 3 — Run alignment check

Invoke the `codebase-docs-alignment` skill (or equivalent logic) in cache-aware mode:
- If `.alignment-cache.json` exists and is fresh (same git HEAD, tool-version matches), reuse it.
- If stale or absent, run the alignment scan and save `.alignment-cache.json`.
- Surface any HIGH-severity findings as caveats in the output — FAQs should not be built on stale doc claims.

### Step 4 — Survey repo structure

Read: README.md, package manifests (package.json / pyproject.toml / Cargo.toml / go.mod), top-level directory listing, any ARCHITECTURE.md / DESIGN.md / docs/ files, CI config (.github/workflows, Dockerfile, docker-compose).

Build a 2–3 sentence mental map: what does this repo do, what is its primary stack, what are the 3–4 most important subsystems for the given role?

### Step 5 — Section A: Map canonical questions to repo evidence

For each question in the canonical bank (across all 4 buckets: base concepts, new developments, applied/scenario, failure modes):

1. Look up the question's topic category in `references/evidence_mapping_guide.md` to know WHERE to look in the repo.
2. Search the repo for the relevant code, config, or docs.
3. Produce an entry in this format:

```
### Q: {question text}

**Repo evidence:** `path/to/file.ext` (line N–M) — {one line explaining what the code shows}

**Your answer:** {2–4 sentences anchored in the repo evidence. What does this repo do, why, and what tradeoff does it reveal?}
```

If no repo evidence exists for a question, output:
```
### Q: {question text}

**Repo evidence:** None found — prep this from first principles.

**Your answer:** {1–2 sentences on the standard answer, no repo anchor}
```

Flag: questions with no repo evidence are still useful — they tell the candidate what to study generically.

### Step 6 — Section B: Repo-specific deep-dives

Mine the repo for 8–12 things that are unusual, non-obvious, or architecturally interesting:
- An unusual technology choice (why Redis and not Postgres for X?)
- A non-standard pattern (custom auth instead of a library — why?)
- A design decision visible in the code (event-sourcing, a particular retry strategy, etc.)
- Something the repo does that most repos in this space don't
- A known rough edge or TODO that reveals a tradeoff

For each finding, write:
```
### Q: {question about the finding — as an interviewer would ask it}

**Where to look:** `path/to/file.ext`

**Answer:** {2–4 sentences explaining the decision, the tradeoff, and the "why"}
```

### Step 7 — Render output

Write the full document to `interview-prep/<role-slug>.md` in the current repo using `assets/customized-faq-template.md` as the scaffold.

Include at the top:
- Role and date
- Repo name (from package manifest or directory name)
- Alignment caveats: list any HIGH-severity findings from Step 3 that might affect FAQ accuracy
- Count of canonical questions covered (with evidence) vs. flagged "first principles"

## Quality rules

- Every Section A answer grounded in repo evidence MUST include a `path/to/file.ext` citation.
- Section B questions must be genuinely specific — no generic "how does this handle errors?" unless the error handling is distinctively unusual.
- Do not pad. 8 sharp repo-specific questions beat 12 vague ones.
- Alignment caveats must be honest: if the README is stale, say so.

## Resources

- `references/evidence_mapping_guide.md` — question topic → repo signal lookup table
- `assets/customized-faq-template.md` — output format scaffold
- `~/.claude/skills/interview-question-bank/data/` — pre-built canonical question banks (read-only from this skill)
