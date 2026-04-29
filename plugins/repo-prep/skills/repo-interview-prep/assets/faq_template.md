# Interview Prep FAQ: {{repo_name}}

**Role:** {{target_role}}
**Lens applied:** {{role_lens}}
**Generated from:** {{one-line repo description}}
**Repo HEAD:** {{git rev-parse --short HEAD or "uncommitted"}}
**Generated on:** {{ISO date}}

---

## Alignment Caveats

{{One of:
- "✅ Docs and code are well aligned — no HIGH or MED discrepancies found." (when alignment cache is clean)
- "Reused alignment cache from {{date}}. {{N HIGH / M MED}} discrepancies — see inline ⚠️ flags below."  (when cache hit)
- "Ran fresh alignment check. {{N HIGH / M MED}} discrepancies — see inline ⚠️ flags below."  (when fresh)
- "⚠️ Alignment check skipped at user request — answers below trust docs as-is."  (when skipped)
}}

---

## Repo Map (one paragraph)

{{One paragraph: what this repo does, primary stack, key directories the candidate should know, deploy target. Include a one-line "if you only memorize one fact" highlight.}}

---

## 1. Walk Me Through It

**Q: {{question}}**
A: {{grounded answer}}
📁 *See: `{{path[:line]}}`*

{{repeat for 3–5 questions; tailored to {{role_lens}}}}

---

## 2. Common Technical Questions

**Q: {{question}}**
A: {{grounded answer}}
📁 *See: `{{path[:line]}}`*

{{repeat for 4–6 questions}}

---

## 3. Deep-Dive Questions

**Q: {{question}}**
A: {{grounded answer}}
📁 *See: `{{path[:line]}}`*

{{repeat for 3–5 questions}}

---

## 4. Tradeoffs & Design Decisions

**Q: {{question}}**
A: {{grounded answer}}
📁 *See: `{{path[:line]}}`*

{{repeat for 3–5 questions}}

---

## 5. Curveballs & Gotchas

**Q: {{question}}**
A: {{grounded answer}}
📁 *See: `{{path[:line]}}`*

> ⚠️ {{discrepancy note when applicable: "The README says X, the code does Y."}}

{{repeat for 2–4 questions; include every HIGH discrepancy from Phase 1 here}}

---

## Quick-Reference Cheat Sheet

Memorize cold before walking in:

- {{Repo's one-line purpose, framework stack}}
- {{Primary data store + version}}
- {{Key external deps (vendor APIs, queues, caches)}}
- {{Auth model}}
- {{Test framework + coverage signal}}
- {{Deploy target}}
- {{One non-obvious quirk worth name-dropping}}

---

## If asked about something not above

Default fallback: "I'd start by reading `{{primary entry-point file}}` to confirm, but my read of the repo is {{summary}}." Honesty about repo familiarity beats fabrication.
