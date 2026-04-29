---
description: Audit this repo for drift between docs and code (stale instructions, removed APIs, version drift, dead links, etc.)
argument-hint: [optional: --fresh to bypass cache, or notes]
---

Invoke the `codebase-docs-alignment` skill to audit this repository.

**Args:** $ARGUMENTS

Behavior:
- If `$ARGUMENTS` contains `--fresh` or `--no-cache`, skip Step 0's cache check and run a full fresh scan.
- Otherwise follow the skill's normal workflow: check `.alignment-cache.json` / `docs-alignment-report.md` for a fresh cached report and reuse it if valid; only run a fresh scan if stale or missing.

Run all 7 categories (stale-instruction, removed-api, undocumented-feature, config-env-drift, stale-comments-docstrings, test-claim-mismatch, version-drift) plus the dead-link script. Use `references/discrepancy_categories.md` for detection heuristics and watchouts.

Write the human-readable report to `docs-alignment-report.md` and the machine-readable cache to `.alignment-cache.json` in the repo root. Then summarize for me: counts at HIGH/MED/LOW, plus the top 3 HIGH findings inline.
