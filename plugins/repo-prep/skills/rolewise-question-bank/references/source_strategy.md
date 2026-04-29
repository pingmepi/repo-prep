# Source Strategy

## High-signal sites by role type

### Engineering roles (Backend, Frontend, Full Stack, DevOps, Data, Security)
- `roadmap.sh` — curated skill roadmaps with concept breakdowns; good for Pass A
- `bytebytego.com` / ByteByteGo newsletter — system design scenarios; good for Pass C
- `interviewing.io/blog` — real interview transcripts and patterns; good for Pass C and D
- `dev.to` — practitioner posts on "what I wish I knew" and lessons learned; good for Pass D
- `medium.com/engineering` blogs from companies (Stripe, Shopify, Notion, etc.) — failure postmortems, architectural decisions; good for Pass C and D
- `nilmamano.com`, `igotanoffer.com` — curated question sets; good for Pass A and C

### AI/ML/LLM roles
- `huggingface.co/blog` — model releases, technique comparisons; good for Pass B
- `sebastianraschka.com` — ML fundamentals and practitioner depth; good for Pass A
- `eugeneyan.com` — applied ML systems, production patterns; good for Pass C and D
- `newsletter.pragmaticengineer.com` — LLM engineering in production; good for Pass B and C

### Product/EM/DevRel roles
- `lenny.substack.com` — PM practice, frameworks, failure patterns; good for all passes
- `staffeng.com` — engineering management patterns and failure modes; good for Pass D
- `swyx.io` — DevRel/developer experience patterns; good for all passes

---

## False-positive filters

Do NOT include questions if they:
- Are pure algorithm/data-structure puzzles ("implement a linked list", "find the kth element") — these belong in LeetCode prep, not role interview prep
- Are HR/behavioral without technical grounding ("tell me about a time you disagreed with your manager")
- Are textbook definitional recall ("what is polymorphism?", "define eventual consistency") — unless the definition is genuinely contested or nuanced
- Target entry-level content ("how do you run a Python script?")
- Target staff/principal/director scope ("design the engineering org for 100% global coverage")
- Are clearly specific to one company's internal tooling (e.g., "how does Google's Spanner work internally?")

---

## Query construction tips

- Do NOT use `site:` operator in the primary query — it limits result diversity. Use it for a *secondary targeted fetch* if the primary results are low quality.
- Add `-"junior"` `-"entry level"` to avoid surfacing beginner content in Pass A
- For Pass D, "what goes wrong" and "pitfalls" often return better results than "common mistakes" (which surfaces overly generic content)
- If a search returns mostly job postings or course ads, narrow by adding `-"apply now"` `-"enroll"` `-"course"`
