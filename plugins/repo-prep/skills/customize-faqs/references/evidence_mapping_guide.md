# Evidence Mapping Guide

How to map a question's topic to the repo signals that answer it. Use this in Step 5 of the `customize-faqs` workflow to know WHERE to look for evidence.

---

## Authentication & Authorization

**Repo signals:** middleware files, auth/ directories, JWT/session handling code, permission decorators, OAuth config, .env vars with `AUTH_` or `JWT_` prefix, login/logout routes.

**What to look for:** How sessions are stored (cookie vs. token), token expiry strategy, RBAC/ABAC patterns, third-party auth integration (Clerk, NextAuth, Supabase Auth, Passport).

---

## Caching Strategy

**Repo signals:** Redis config, cache decorators/wrappers, TTL constants, cache invalidation logic, CDN config (Cloudfront, Vercel edge), memoization patterns, `@cache` / `lru_cache` / `unstable_cache`.

**What to look for:** What is cached vs. not, TTL values and why, cache invalidation triggers, cache miss handling.

---

## Database Design & Queries

**Repo signals:** Schema files (migrations/, prisma/schema.prisma, models/, alembic/), ORM usage, raw SQL queries, indexing decisions, N+1 query patterns, connection pool config.

**What to look for:** Schema normalization choices, index strategy, transaction boundaries, ORM vs. raw SQL decision points.

---

## API Design

**Repo signals:** Route files (routes/, pages/api/, app/api/), request/response schemas, versioning patterns, error response shapes, middleware chain, OpenAPI/Swagger specs.

**What to look for:** REST vs. GraphQL vs. tRPC choice, versioning approach, error contract, pagination pattern.

---

## Async / Queuing / Background Jobs

**Repo signals:** Queue configs (BullMQ, Celery, SQS, RQ), worker files, cron jobs, pub/sub patterns, event handlers, retry logic.

**What to look for:** Why async vs. synchronous, retry strategy (exponential backoff?), dead-letter handling, job priority.

---

## Error Handling & Observability

**Repo signals:** Error boundary components, try/catch patterns, logger config (Sentry, Datadog, OpenTelemetry), structured logging, alerting config, health check endpoints.

**What to look for:** Error propagation strategy, what gets logged vs. not, alert thresholds, structured vs. unstructured logs.

---

## Testing Strategy

**Repo signals:** test/ or __tests__/ directories, pytest/jest/vitest config, fixture files, mock patterns, integration vs. unit test ratio, CI test runs.

**What to look for:** Coverage philosophy, what gets mocked vs. hit real, test pyramid shape, snapshot tests.

---

## CI/CD & Deployment

**Repo signals:** .github/workflows/, Dockerfile, docker-compose, Makefile, deploy scripts, environment-specific config, feature flags.

**What to look for:** Build → test → deploy chain, environment promotion strategy, rollback mechanism, secrets management.

---

## Data Pipeline & ETL (Data Engineer / ML / AI)

**Repo signals:** Pipeline DAGs (Airflow, Dagster, Prefect), ETL scripts, dbt models, data quality checks, schema registries, Spark/Flink jobs, feature store config.

**What to look for:** Batch vs. streaming choice, data quality enforcement, lineage tracking, reprocessing strategy.

---

## Model Serving & ML Infrastructure (ML/AI roles)

**Repo signals:** Model loading code, inference endpoints, serving config (FastAPI, Triton, BentoML), feature transformation code, model registry references, experiment tracking config (MLflow, W&B).

**What to look for:** Latency vs. throughput tradeoffs, model versioning, rollback on regression, online vs. batch inference.

---

## LLM Integration (LLM / AI Product roles)

**Repo signals:** LLM API calls (Anthropic, OpenAI), prompt templates, RAG pipeline code, vector DB config (Pinecone, Weaviate, pgvector), eval scripts, context management, tool definitions, agent loop code.

**What to look for:** Prompt construction strategy, RAG chunking and retrieval approach, eval methodology, fallback on LLM failure, cost management (caching, token limits).

---

## State Management (Frontend / Full Stack)

**Repo signals:** Store files (Redux, Zustand, Jotai, Context), server state patterns (React Query, SWR, TanStack Query), URL state management, form state.

**What to look for:** Server vs. client state boundary, optimistic updates, cache invalidation, hydration strategy.

---

## Performance & Scaling

**Repo signals:** N+1 query patterns, pagination implementation, load balancer config, rate limiting middleware, connection pool sizes, lazy loading, code splitting config (webpack/Vite chunks).

**What to look for:** Known bottlenecks (visible via TODOs or profiling comments), horizontal vs. vertical scaling decisions, caching layers.

---

## Security Posture (Security / General)

**Repo signals:** Input validation (Zod, Pydantic, Joi), CORS config, CSP headers, SQL parameterization patterns, secret scanning (.gitignore, secret manager usage), dependency audit config.

**What to look for:** How untrusted input is handled, which surfaces are protected, what's conspicuously unprotected.

---

## Team / Process Signals (EM / PM roles)

**Repo signals:** PR template (.github/PULL_REQUEST_TEMPLATE.md), CONTRIBUTING.md, CODEOWNERS, issue templates, ADR (Architecture Decision Record) docs, changelog.

**What to look for:** How decisions are documented, contribution expectations, who owns what.

---

## When the repo doesn't use the concept

The Section A format requires three parts: **Concept → In this repo → Transferable skill (if not used)**. The concept block is always written generically, before any repo lookup. The "In this repo" block is one of three honest answers:

- **Used** — the concept is implemented. Cite path and line.
- **Partially used** — present but limited. Cite the partial implementation and name the gap.
- **Not used** — concept does not appear in code, config, or docs. Say so plainly.

When the answer is **Not used**, ask whether a *related* pattern in the repo demonstrates the underlying judgement an interviewer is probing for. This is the "transferable skill" bridge. Examples of valid bridges:

| Question topic | Repo doesn't have | But repo does have | Bridge |
|----------------|-------------------|---------------------|--------|
| Distributed locking | Locks / Redlock / Zookeeper | Idempotency keys on writes | Both solve "don't process this twice." Cite the idempotency-key code. |
| RAG eval | A retrieval-augmented LLM pipeline | Deterministic LLM-grader scripts in `evals/` | Both demonstrate eval-design discipline. Cite the eval scripts. |
| Blue/green deploy | Multi-environment cutover | Staged approval gate in CI | Both show deploy-risk awareness. Cite the workflow file. |
| Circuit breakers | Hystrix-style breakers | Bounded retries with backoff | Both reason about cascading-failure containment. Cite the retry config. |
| Sharding | A sharded datastore | Tenant-scoped partitioning at the query layer | Both reason about scale boundaries. Cite the partition logic. |

**The bridge is only valid if the repo actually implements the related pattern.** If no honest bridge exists, write `Transferable skill: none in this repo — prep this from first principles.` and move on. A clean "no" beats a stretched "yes" — interviewers respect the candidate who knows the difference between "I've used this" and "I understand this conceptually."

### What NOT to do

- **Do not** rewrite the concept block to be repo-specific. The concept block is the candidate's standalone answer to the question and must be correct without any repo context.
- **Do not** claim the concept is "Used" when only a tangentially-related file exists. That's the over-fitting failure mode — say "Not used" and offer a transferable bridge instead.
- **Do not** invent a transferable bridge. If the related pattern isn't really in the repo, "none in this repo" is the right answer.
