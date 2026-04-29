---
description: Refresh the canonical interview question bank for a role by searching the web. Use this to update the pre-built banks that ship with the plugin.
argument-hint: <role to refresh>
---

Invoke the `interview-question-bank` skill to rebuild the canonical question bank for the specified role.

**Target role:** $ARGUMENTS

If `$ARGUMENTS` is empty, ask: "Which role's question bank do you want to refresh? (e.g., 'Backend Engineer', 'Security Engineer')"

Follow the skill's full workflow:
1. Map the role string to a canonical slug via the categorization guide.
2. Run all 4 web search passes:
   - Pass A (base concepts): core technical knowledge areas for the role
   - Pass B (new developments): modern practices and recent ecosystem changes
   - Pass C (applied/scenario): system design and decision-making scenarios
   - Pass D (failure modes): common mistakes, anti-patterns, pitfalls
3. WebFetch 2–3 top results per pass; synthesize into ~50 questions organized by bucket.
4. Write/overwrite `~/.claude/skills/interview-question-bank/data/<role-slug>.md`.

Report the output path and the question counts per bucket when done.
