---
name: interview-question-bank
description: Rebuild the canonical interview question bank for a given role by searching the web. The plugin ships with pre-built banks for all 13 roles — invoke this only to refresh them. Use when the user wants to update interview questions for a specific role or rebuild the bank from fresh web sources.
---

# Interview Question Bank

## Overview

Search the web to synthesize the top ~50 interview questions for a target role at the mid-level (3–8 years WEx). Questions are organized into 4 buckets: base concepts, new developments, applied/scenario, and failure modes. Output is written to `data/<role-slug>.md` inside this skill directory, overwriting any prior bank for that role.

**This skill is a maintenance tool.** The plugin ships with pre-built banks. Run this when you want to refresh a role's bank with more recent sources.

## Inputs

- **role** (required): free-text role string — e.g., "Backend Engineer", "DevOps / SRE", "AI Product Manager". Map to a slug via `references/categorization_guide.md`.

## Workflow

### Step 1 — Parse role

Map the input role string to one of the 13 canonical role slugs listed in `references/categorization_guide.md`. If no match, use `general-swe` as fallback and note the mismatch.

### Step 2 — Run 4 search passes

For each pass, run a targeted web search and WebFetch 2–3 of the top results to extract raw concept/question material.

**Pass A — Base concepts**
Search query: `"<role-title> core technical knowledge areas skills competencies"`
Goal: find what practitioners in this role are expected to *know*, not what interviewers ask. Extract skill domains, knowledge areas, and concept lists. Generate depth questions from them (not "what is X" trivia — questions that probe whether the candidate can reason about X).

**Pass B — New developments**
Search query: `"<role-title> modern practices recent ecosystem changes latest tools"`
Goal: surface paradigm shifts, new tooling, and evolving best practices relevant to this role. Do NOT hard-code years in the query — infer "recent" from your training knowledge. Focus on things that changed in the last few years that a mid-level engineer would be expected to have an opinion on.

**Pass C — Applied / scenario**
Search query: `"<role-title> system design tradeoffs decision-making scenario interview"`
Goal: situational and architectural questions. "You're designing X — how do you approach Y?" and "Why would you choose A over B?" style questions.

**Pass D — Failure modes**
Search query: `"<role-title> common mistakes anti-patterns what goes wrong pitfalls mid-level engineer"`
Goal: questions that probe failure scenarios, common traps, and what distinguishes a solid mid-level engineer from a sloppy one. "What's wrong with this approach?", "How would this break under load?", "What did you miss?" style questions.

### Step 3 — Synthesize

From the raw material gathered across all 4 passes:
- Deduplicate overlapping questions
- Filter to mid-level calibration: skip questions that test only recall ("define idempotency"), skip questions that assume staff-level org ownership ("design your org's deployment strategy for 500 engineers")
- Target 12–15 questions per bucket, ~50 total
- Write each question clearly and specifically — a well-formed question, not a topic label

### Step 4 — Write output

Write the synthesized bank to `data/<role-slug>.md` using `assets/question-bank-template.md` as the format scaffold. Include a metadata header with the generation date and role slug so consumers can detect staleness.

## Resources

- `references/categorization_guide.md` — role slug mapping, bucket definitions, mid-level calibration guide
- `references/source_strategy.md` — which sites yield quality content per role, false-positive filters
- `assets/question-bank-template.md` — output format template
- `data/` — pre-built bank files ship here; this skill overwrites them on refresh
