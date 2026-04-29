---
description: Generate a role-tailored interview-prep FAQ from this repo
argument-hint: <role you are interviewing for>
---

Invoke the `repo-interview-prep` skill to build an interview-prep FAQ for the current repository.

**Target role:** $ARGUMENTS

If `$ARGUMENTS` is empty or unclear, ask once: "What role are you interviewing for? (Be specific — 'Senior Backend Engineer at fintech' is more useful than 'Engineer'.)" then proceed.

Follow the skill's full workflow:
1. Phase 1 — cache-aware alignment check (reuse `.alignment-cache.json` if fresh; call `codebase-docs-alignment` only if stale or missing; skip if I tell you the codebase was just audited).
2. Phase 2 — pick role lens, survey repo, generate the 5 FAQ categories per `references/question_categories.md`, render via `assets/faq_template.md`.

Write the output to `interview-prep/<role-slug>.md` in this repo. Tell me where the file landed and surface any HIGH discrepancies you found.
