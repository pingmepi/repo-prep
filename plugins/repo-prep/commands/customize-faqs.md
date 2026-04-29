---
description: Generate a role-tailored interview prep document combining the canonical question bank (~50 industry-standard questions) with repo-specific evidence and deep-dives
argument-hint: <role you are interviewing for>
---

Invoke the `customize-faqs` skill to build an interview prep document for the current repository.

**Target role:** $ARGUMENTS

If `$ARGUMENTS` is empty, ask once: "What role are you interviewing for? (e.g., 'Backend Engineer', 'AI Product Manager', 'DevOps / SRE')" then proceed.

Follow the skill's full workflow:
1. Load the pre-built canonical question bank for the role from `~/.claude/skills/interview-question-bank/data/<role-slug>.md`. If missing, say which role was requested and tell the user to run `/repo-prep:interview-question-bank <role>` to build it.
2. Run cache-aware alignment check (reuse `.alignment-cache.json` if fresh; otherwise run `codebase-docs-alignment`).
3. Survey repo structure to build the evidence lookup context.
4. Section A: For each canonical question, find repo evidence (code, config, docs) and write a repo-grounded answer. If no evidence, mark "prep from first principles."
5. Section B: Generate 8–12 repo-specific deep-dive questions unique to this codebase.
6. Write output to `interview-prep/<role-slug>.md` using the `customize-faqs` skill's template.

Report where the file landed and surface any HIGH alignment findings found during the scan.
