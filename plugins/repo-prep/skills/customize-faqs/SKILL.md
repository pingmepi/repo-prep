---
name: customize-faqs
description: Generate a complete interview prep document for a target role. Loads the pre-built canonical question bank for the role, maps each question to evidence in the current repo, then appends repo-specific deep-dives. Output covers both industry-standard questions answered with repo evidence and unique questions only this codebase can answer. Use when prepping for an interview about a specific codebase.
---

# Customize FAQs

## Overview

Produce a role-tailored interview prep document in two parts:

- **Section A — Canonical questions, concept-first:** Take the ~50 industry-standard questions for the role (from the pre-built question bank). For each, write a brief generic answer to the concept itself, *then* check whether THIS repo uses the concept and either map it to the code or note its absence (with a transferable-skill bridge if useful). Users keep correct conceptual answers AND know exactly where this repo does or doesn't exemplify them.

- **Section B — Repo-specific deep-dives:** Generate 8–12 questions that only THIS repo can answer — questions about architectural choices, unusual patterns, non-obvious trade-offs, and "why is this done this way?" moments unique to this codebase.

### Anti-pattern this skill avoids

Earlier versions of this workflow morphed every canonical question's answer into a repo-specific narrative — even when the repo didn't actually use the concept. That trained candidates to confidently misrepresent what's in the codebase. The concept-first format below prevents that: the generic answer always stands on its own, and the repo evidence is a *separate* claim that can honestly say "not used here."

## Inputs

- **role** (required): free-text role string — e.g., "Backend Engineer", "ML Platform Engineer". If missing, ask for it before proceeding.
- **repo path** (implicit): the current working directory.

## Workflow

### Step 1 — Validate inputs

Confirm:
1. A role string was provided. If not, ask: "What role are you prepping for? (e.g., Backend Engineer, AI Product Manager)"
2. The current directory looks like a repo (README.md or a package manifest exists). If not, warn and stop.

### Step 2 — Load canonical question bank

Load the question bank for the mapped role from `~/.claude/skills/rolewise-question-bank/data/<role-slug>.md` (or the bundled path inside the plugin).

If the bank file is missing for this role:
- Warn: "No pre-built question bank found for role '<role>'. Run `/repo-prep:rolewise-question-bank <role>` to build it first."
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

### Step 5 — Section A: Concept-first answer, then repo mapping

For each question in the canonical bank (across all 4 buckets: base concepts, new developments, applied/scenario, failure modes), produce a three-part entry: **Concept → In this repo → Transferable skill (if not used)**.

The order matters. Always answer the concept first, in plain general terms, *before* looking at the repo. This keeps the conceptual answer correct even when the repo doesn't use the concept, and prevents the answer from being warped to fit unrelated code.

#### Step 5a — Concept (always)

Write 1–3 sentences answering the question on its own merits. Define the term, give the standard tradeoff, name the canonical use cases. No repo references. This is the answer the candidate gives if asked the question in any room about any system.

#### Step 5b — In this repo (always)

Look up the question's topic category in `references/evidence_mapping_guide.md`, then search the repo. Classify into exactly one of three states:

- **Used** — the concept is implemented in code, config, or docs. Cite `path/to/file.ext:LINE` and explain how the repo uses it, what the local choice was, and what tradeoff that choice implies. 1–3 sentences plus the citation.
- **Partially used** — present but limited (e.g., caching exists but only for one endpoint; auth exists but no RBAC). Cite the partial implementation and note the gap honestly.
- **Not used** — concept does not appear. Say so plainly. Do NOT pad with vaguely related code.

#### Step 5c — Transferable skill (only when "Not used")

When the concept isn't in the repo, ask: does this repo demonstrate a *related* skill or pattern that an interviewer would respect as evidence the candidate has the underlying judgement?

Examples of valid transferable bridges:
- Question is about "distributed locking" → repo doesn't have it, but uses idempotency keys to solve a similar problem. Cite that.
- Question is about "RAG eval" → repo has no RAG, but has an `evals/` directory with deterministic LLM grading. Cite that as evidence of eval thinking.
- Question is about "blue/green deploys" → repo deploys to a single environment, but the CI has a staged approval gate. Cite that as evidence of deploy-risk awareness.

If no honest bridge exists, write `Transferable skill: none in this repo — prep this from first principles.` and stop. **Do not invent a connection.** A clean "no" is more useful than a stretched "yes."

#### Output format

```markdown
### Q: {question text}

**Concept:** {1–3 sentences — generic answer, no repo anchor}

**In this repo:** {Used | Partially used | Not used}
{If Used / Partially used: `path/to/file.ext:L42` — how the repo uses it, what choice was made, what tradeoff. 1–3 sentences.}
{If Not used: one sentence stating absence, no padding.}

{If Not used, append:}
**Transferable skill:** {`path/to/related.ext:L12` — the related pattern this repo demonstrates and why it counts as adjacent evidence.} OR `none in this repo — prep this from first principles.`
```

Questions in the "Not used + no transferable bridge" state are still valuable: they tell the candidate exactly what to study generically and signal honesty when an interviewer probes.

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

- Every Section A entry MUST have a **Concept** block written before any repo lookup, and the Concept block must read as a correct standalone answer to the question.
- Every "Used" or "Partially used" claim MUST include a `path/to/file.ext:LINE` citation. No citation → downgrade to "Not used."
- "Not used" is a first-class outcome. Do not paper over absence with tangentially-related code; that's the failure mode this skill exists to prevent.
- A **Transferable skill** bridge is only valid if the repo *actually* demonstrates the related pattern. "None in this repo" is the right answer when there's no honest bridge.
- Section B questions must be genuinely specific — no generic "how does this handle errors?" unless the error handling is distinctively unusual.
- Do not pad. 8 sharp repo-specific questions beat 12 vague ones.
- Alignment caveats must be honest: if the README is stale, say so.

## Resources

- `references/evidence_mapping_guide.md` — question topic → repo signal lookup table
- `assets/customized-faq-template.md` — output format scaffold
- `~/.claude/skills/rolewise-question-bank/data/` — pre-built canonical question banks (read-only from this skill)
