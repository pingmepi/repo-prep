# FAQ Question Categories

Five categories. Tailor depth and emphasis to the role lens (`role_lenses.md`). For each category: purpose, target count, format, and a worked example.

The same repo should produce a meaningfully different set of questions per role. A Backend FAQ should not look like a Frontend FAQ even when generated from the same codebase.

---

## Format for every question

```markdown
**Q: <question>**
A: <answer grounded in observable repo state — file, function, config, test, commit, dep>
📁 *See: `path/to/file.ext[:line]`*
```

Optional inline flag for any answer that quotes or relies on a doc claim found to be HIGH or MED severity drift in Phase 1:

```markdown
> ⚠️ The README says X here, but the code does Y. Mention both in an interview.
```

---

## Category 1 — Walk Me Through It (Architecture & Overview)

**Purpose:** Verify the candidate has actually surveyed the repo. High-level system design, entry points, key abstractions, component interaction.

**Target count:** 3–5 questions.

**What to ask:**
- "What does this system do at a high level, and how do its main components interact?"
- "Where is the entry point, and what's the request lifecycle from there?"
- "What are the key abstractions, and what's each responsible for?"

**Worked example (Backend lens, Python FastAPI repo):**
> **Q: Walk me through what happens when a `POST /jobs/apply` request comes in.**
> A: The request hits `app/main.py:42` where FastAPI's router dispatches to `app/routes/jobs.py:apply()`. That handler validates input via the `JobApplication` Pydantic model in `app/schemas.py:18`, calls `app/services/applications.py:submit()` which writes to Postgres via SQLAlchemy and enqueues a confirmation email job in Redis (RQ). The response is the created application's id.
> 📁 *See: `app/main.py:42`, `app/routes/jobs.py:18-58`, `app/services/applications.py`*

---

## Category 2 — Common Technical Questions

**Purpose:** Stack/framework/pattern-specific questions that come up in any interview about *this* repo. Should map directly to the technologies and patterns the repo uses.

**Target count:** 4–6 questions.

**What to ask:**
- Framework-specific: "Why FastAPI over Flask?", "Why Next.js App Router over Pages Router?"
- Library-specific: "How is Pydantic used here, and what would break without it?"
- Pattern-specific: "How is dependency injection done in this codebase?"

**Worked example (Frontend lens, Next.js + Zustand repo):**
> **Q: How is global state managed here, and why this approach?**
> A: Global state is in `lib/store.ts` using Zustand (`createStore` with `persist` middleware backed by `localStorage`). The team chose Zustand over Redux because the state shape is small and the API surface is lighter. Selectors are co-located with components rather than a separate `selectors/` dir.
> 📁 *See: `lib/store.ts`, example consumer in `components/Header.tsx:14`*

---

## Category 3 — Deep-Dive / Hard Questions

**Purpose:** Non-obvious decisions, scaling concerns, failure modes. Questions only someone who actually read the code can answer.

**Target count:** 3–5 questions.

**What to ask:**
- "What happens under high load — where's the bottleneck?"
- "What's the failure mode if [external dependency] goes down?"
- "Why is this code structured this way — what's the non-obvious constraint?"

**Worked example (AI Engineer LLM lens):**
> **Q: The RAG pipeline retrieves 8 chunks but only sends 4 to the model. Why?**
> A: `services/rag/retriever.py:71` over-fetches (k=8) then re-ranks via a cross-encoder in `services/rag/rerank.py`, dropping to top-4 before assembly. The rerank step adds ~300ms latency but improves accuracy on the eval set in `evals/rag_eval.py` by ~12 percentage points. Without it, retrieval picks lexically close but topically wrong chunks.
> 📁 *See: `services/rag/retriever.py:71`, `services/rag/rerank.py`, `evals/rag_eval.py`*

---

## Category 4 — Tradeoffs & Design Decisions

**Purpose:** Why X over Y. Architectural tradeoffs visible in the codebase. What the repo does well and what it sacrifices.

**Target count:** 3–5 questions.

**What to ask:**
- "Why was [tech / approach A] chosen over [B]?"
- "What is this codebase optimizing for, and what does it give up?"
- "What would you revisit if you owned this for a year?"

Mine signals: framework choices, sync vs async, monolith vs services, schema shape, caching layer presence/absence, sync vs eventual consistency, build-vs-buy decisions evident in deps.

**Worked example (DevOps lens):**
> **Q: Why GitHub Actions instead of a self-hosted runner pool, given the build is ~12 minutes?**
> A: `.github/workflows/ci.yml` uses GitHub-hosted runners. The trade is operational simplicity vs. cost — the team explicitly avoids managing a runner fleet. The 12-minute build is amortized over ~30 PRs/week, which costs less than ~1 SRE-day/month of self-hosted maintenance. The `cache:` blocks for `pnpm` and Docker layers cut a typical build from ~22min to ~12min.
> 📁 *See: `.github/workflows/ci.yml`*

---

## Category 5 — Curveballs & Gotchas

**Purpose:** Things that look one way but work another. Pull every HIGH discrepancy from Phase 1 (alignment check) into a question here.

**Target count:** 2–4 questions.

**What to ask:**
- "The README says X but the code does Y — how would you discover and explain this in a real interview?"
- "What's a non-obvious trap in this code that someone reading it for the first time would miss?"
- "Why is this hack in here, and what would you do about it?"

**Worked examples:**

> **Q: ⚠️ The README claims "all payment flows are covered by integration tests," but `tests/payments/` is wrapped in `@pytest.mark.skip("flaky")`. How would you talk about this in an interview?**
> A: Acknowledge the gap honestly: integration coverage exists but is currently disabled. The unit tests in `services/payments/test_charge.py` do cover the happy path. A serious answer demonstrates that you read the actual test code, not just the README, and proposes either fixing the flake or replacing with contract tests against the payment provider's sandbox.
> 📁 *See: `README.md:84`, `tests/payments/`, `services/payments/test_charge.py`*

> **Q: A `// TODO: remove this hack` comment in `auth/middleware.ts:23` is 4 years old. What's the hack, and what would you do?**
> A: The hack manually re-encodes a JWT after a third-party SSO step because the upstream lib at the time double-encoded. The lib has since been fixed (see `package-lock.json` showing `jsonwebtoken@9.x`). Safe to remove behind a feature flag with a regression test.
> 📁 *See: `auth/middleware.ts:23`*

---

## Quick-Reference Cheat Sheet (always include)

End every FAQ with a "Quick-Reference Cheat Sheet" — 5–8 bullet facts the user should be able to recite cold before walking into the interview. Examples of what belongs here:

- Repo's one-line purpose, framework stack.
- Primary data store + version.
- Key external dependencies (vendor APIs, queues, caches).
- Auth model (session vs JWT vs OAuth).
- Test framework + approximate coverage signal (count of test files, presence of CI gates).
- Deploy target (where it actually runs).
- One non-obvious architectural quirk worth name-dropping.

Keep each bullet to one line.
