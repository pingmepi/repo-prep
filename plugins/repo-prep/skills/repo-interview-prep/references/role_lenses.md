# Role Lenses for Interview FAQ Generation

Each role has a distinct set of concerns, vocabulary, and interview question patterns. The same repo should produce meaningfully different FAQs for different roles. Use this file to calibrate FAQ content.

---

## Mapping a free-text role string to a lens

The user supplies a free-text role string (e.g. "Senior Backend Engineer at fintech", "ML Platform — embeddings"). Bucket it by keyword match, in priority order:

| If the role string contains... | Use lens |
|---|---|
| "security", "infosec", "appsec", "pentest" | **Security Engineer** |
| "developer advocate", "dev advocate", "DevRel", "devrel", "technical writer", "docs engineer" | **Developer Advocate** |
| "engineering manager", "EM", "tech lead manager", "TLM", "director of engineering" | **Engineering Manager** |
| "product manager", "technical PM", "AI PM", "PM" (alone) | **Product Manager** |
| "data engineer", "ETL", "ELT", "analytics engineer", "dbt" | **Data Engineer** |
| "DevOps", "SRE", "platform", "infrastructure", "infra", "release engineer", "build engineer" | **DevOps / Platform / SRE** |
| "LLM researcher", "applied researcher", "training", "pretraining", "fine-tuning", "post-training", "RLHF", "DPO" | **LLM Researcher (Applied)** |
| "AI product", "AI builder", "AI app", "indie AI", "AI startup founder", "AI features" | **AI Product Builder** |
| "AI Engineer" + ("LLM", "RAG", "agents", "prompt", "GenAI", "tool use") | **AI Engineer (LLM)** |
| "ML", "machine learning", "model", "data scientist + production", "MLE", "ML platform" | **ML / AI Engineer** |
| "frontend", "UI engineer", "web engineer" + ("React", "Vue", "Svelte", "Next") | **Frontend / UI Engineer** |
| "full stack", "fullstack", "full-stack" | **Full Stack Engineer** |
| "backend", "systems", "API engineer", "server", "platform backend" | **Backend / Systems Engineer** |
| anything else | **General SWE** (fallback) |

If multiple buckets match (e.g. "Senior Full-stack with ML"), pick the dominant one and pull 1–2 question patterns from the secondary lens. State the choice in the output's intro.

---

## Backend / Systems Engineer

**Core concerns:** Scalability, reliability, data consistency, API design, performance.
**What interviewers probe:** How does the system handle load? What happens when X fails? Why this DB choice?
**Question patterns:**
- "Walk me through what happens when a request comes in."
- "How would you scale this service?"
- "What are the failure modes here?"
- "Why [PostgreSQL / Redis / Kafka] instead of [alternative]?"
- "How is auth handled? What are the security implications?"

**Repo signals to mine:**
- Database schema, migrations, query patterns.
- Caching strategy (Redis, in-memory, CDN).
- API design (REST, GraphQL, gRPC) and versioning.
- Background jobs, queues, schedulers.
- Error handling and retry logic.
- Connection pooling, rate limiting.

---

## Frontend / UI Engineer

**Core concerns:** Component architecture, state management, performance, accessibility, UX tradeoffs.
**What interviewers probe:** How is state shared? How do you handle async? What's the rendering strategy?
**Question patterns:**
- "Why did you choose [React / Vue / Svelte / Solid]?"
- "How is global state managed?"
- "How do you handle loading and error states?"
- "What's the bundle size strategy?"
- "How do you test components?"

**Repo signals to mine:**
- Component hierarchy and composition patterns.
- State management library (Redux, Zustand, Jotai, Context API, Pinia).
- Routing approach (React Router, Next App Router, file-based).
- CSS strategy (modules, styled-components, Tailwind, CSS-in-JS).
- Build tooling and optimization (Vite, Turbopack, Webpack, code splitting).
- Test setup (Vitest, Jest, Testing Library, Cypress, Playwright).
- Accessibility patterns (ARIA, keyboard nav, focus management).

---

## Full Stack Engineer

**Core concerns:** End-to-end flow, API contracts, integration points, data ownership.
**What interviewers probe:** How does data flow from the DB to the UI? Who owns validation?
**Question patterns:**
- "Trace a user action from click to database and back."
- "Where does validation live — client, server, or both?"
- "How are the frontend and backend versioned independently?"
- "How do you handle optimistic UI updates?"

**Repo signals to mine:**
- Shared types or contracts between FE and BE (TypeScript types, Protobufs, Zod schemas, tRPC routers).
- Monorepo structure vs. separate repos.
- API layer design (REST routes, RPC, GraphQL resolvers).
- Auth flow (where tokens are stored, how sessions work).
- Form handling and validation logic location.

---

## ML / AI Engineer

**Core concerns:** Data pipeline, model lifecycle, serving infrastructure, experiment reproducibility.
**What interviewers probe:** How is data preprocessed? How are models versioned? How is drift detected?
**Question patterns:**
- "How is training data managed and versioned?"
- "How are experiments tracked?"
- "What's the model serving strategy?"
- "How do you handle model drift or degradation in production?"
- "What tradeoffs were made between accuracy and latency?"

**Repo signals to mine:**
- ML framework (PyTorch, TensorFlow, JAX, sklearn).
- Experiment tracking (MLflow, Weights & Biases, Neptune).
- Data versioning (DVC, Delta Lake, LakeFS).
- Feature store or feature engineering pipeline.
- Model registry and deployment artifacts.
- Evaluation scripts and metrics definitions.
- Online vs. batch inference patterns.

---

## AI Engineer (LLM)

**Core concerns:** LLM integration patterns, prompt engineering, context management, cost/latency tradeoffs, reliability of non-deterministic outputs.
**What interviewers probe:** How are prompts managed and versioned? How is output quality evaluated? How is hallucination handled?
**Question patterns:**
- "How are prompts structured and versioned in this codebase?"
- "How does the system handle non-deterministic or incorrect LLM outputs?"
- "What's the context window management strategy?"
- "How is RAG implemented — what's the chunking and retrieval strategy?"
- "How do you evaluate output quality at scale?"
- "What's the fallback when the model fails or times out?"
- "How is token cost tracked and optimized?"

**Repo signals to mine:**
- LLM provider SDKs (OpenAI, Anthropic, Gemini, Cohere, local via Ollama / vLLM).
- Prompt templates — how stored (hardcoded, external files, DB).
- RAG pipeline: embedding model, vector DB (Pinecone, Weaviate, pgvector, Chroma, Qdrant).
- Output parsing and validation (structured outputs, Pydantic models, Zod schemas, retry logic).
- Eval framework (LangSmith, PromptFlow, Braintrust, custom harness, human review).
- Caching strategy for LLM calls (semantic cache, exact cache, prompt-prefix cache).
- Streaming vs. batch completion patterns.
- Agent / tool-use patterns (function calling, MCP, ReAct loops).
- Guardrails or content moderation layer.

---

## AI Product Builder / Indie AI Developer

**Core concerns:** End-to-end AI product design, speed of iteration, prompt-to-product pipeline, cost efficiency, user experience of AI features.
**What interviewers probe:** How did you decide what to build? How do you iterate on prompts and UX together? What broke and how did you fix it?
**Question patterns:**
- "Walk me through how a user interacts with the AI feature end-to-end."
- "How do you iterate when the AI output quality isn't good enough?"
- "How do you balance AI feature cost vs. user value?"
- "What's your strategy for making AI outputs feel reliable to users?"
- "How would you add a new AI capability to this product?"
- "What does the UI do when the AI is slow, wrong, or refuses?"

**Repo signals to mine:**
- How AI outputs surface in the UI (streaming, loading states, error fallbacks).
- User feedback loops on AI outputs (thumbs up/down, corrections, regenerate).
- Prompt management approach (versioned, per-user, dynamic).
- Any fine-tuning or system prompt customization per user/org.
- Cost instrumentation per feature or per user.
- Rate limiting and abuse prevention on AI endpoints.
- Human-in-the-loop or review workflows.

---

## LLM / Foundation Model Researcher (Applied)

**Core concerns:** Training pipelines, evaluation methodology, model architecture decisions, dataset curation, benchmarking rigor.
**What interviewers probe:** How is the training pipeline structured? How are evals designed? What tradeoffs were made in model design?
**Question patterns:**
- "How is the training dataset curated and filtered?"
- "What evaluation benchmarks are used, and why those specifically?"
- "How are hyperparameters managed and logged?"
- "What's the strategy for catching eval overfitting?"
- "How are model checkpoints versioned and selected?"
- "What does the loss curve / training log tell you about this run?"

**Repo signals to mine:**
- Training framework (HuggingFace Transformers, PyTorch Lightning, Axolotl, custom).
- Dataset processing scripts and data cards.
- Eval harness and benchmark definitions (lm-evaluation-harness, HELM, custom).
- Experiment config management (Hydra, YAML configs, CLI flags).
- Checkpoint storage and model registry.
- Distributed training setup (FSDP, DeepSpeed, multi-node config).
- RLHF / RLAIF pipeline components (reward model, PPO, DPO scripts).

---

## DevOps / Platform / SRE

**Core concerns:** Deployment reliability, observability, infrastructure as code, incident response.
**What interviewers probe:** How is the system deployed? How do you know when something breaks?
**Question patterns:**
- "Walk me through the deployment pipeline."
- "How would you debug a production outage here?"
- "What SLOs/SLIs does this system have?"
- "How is infrastructure managed — is it reproducible?"
- "What's the rollback strategy?"

**Repo signals to mine:**
- CI/CD config (`.github/workflows`, `Jenkinsfile`, `.gitlab-ci.yml`, CircleCI).
- Container strategy (Dockerfile, docker-compose, Helm charts, K8s manifests).
- IaC (Terraform, Pulumi, CDK, Ansible).
- Monitoring/alerting config (Prometheus, Datadog, CloudWatch, Grafana).
- Log structure (structured JSON logs vs. plaintext).
- Health check endpoints, readiness/liveness probes.
- Feature flags (LaunchDarkly, Unleash, GrowthBook, custom gates).

---

## Data Engineer

**Core concerns:** Pipeline design, data quality, schema evolution, orchestration.
**What interviewers probe:** How does data move through the system? How are failures handled? How does schema change?
**Question patterns:**
- "Walk me through the ETL/ELT pipeline."
- "How do you handle late-arriving data?"
- "How is data quality validated?"
- "How do you manage schema migrations?"
- "What's the partitioning strategy?"

**Repo signals to mine:**
- Orchestration tool (Airflow, Prefect, dbt, Dagster, Mage).
- Data warehouse / lake tech (BigQuery, Snowflake, Databricks, S3, Iceberg).
- Transformation framework (dbt models, Spark jobs, Pandas pipelines).
- Data quality checks (Great Expectations, dbt tests, custom assertions).
- Schema definitions and migration files.

---

## Engineering Manager (Technical)

**Core concerns:** Tech debt signals, team process, architectural decisions, risk management.
**What interviewers probe:** What decisions were made and why? What would you change? How was the team structured?
**Question patterns:**
- "What tech debt do you see in this codebase?"
- "How would you prioritize addressing it?"
- "What does the testing strategy tell you about the team's practices?"
- "What architectural decisions would you revisit?"
- "How would you onboard a new engineer to this repo?"

**Repo signals to mine:**
- Age and consistency of code patterns (indicates refactor history).
- Test coverage and quality.
- Documentation completeness.
- TODOs and FIXMEs (count and age).
- Number of authors, bus-factor signals (use `git shortlog -sn` if available).
- Configuration sprawl or duplication.

---

## Product Manager (Technical PM / AI PM)

**Core concerns:** User impact, feature decisions, prioritization rationale, data-driven thinking, build vs. buy tradeoffs.
**What interviewers probe:** Why was this built? What problem does it solve? How would you measure success? What would you cut?
**Question patterns:**
- "What user problem does this repo solve, and how well does it solve it?"
- "How would you define and measure success for this product?"
- "What would you prioritize if given 2 engineers for one quarter?"
- "What's missing from this codebase that users would want?"
- "How does the architecture enable or constrain the product roadmap?"
- "What does the analytics / instrumentation setup tell you about the team's data culture?"

**Repo signals to mine:**
- Analytics and event tracking setup (Mixpanel, Segment, PostHog, Amplitude, custom logging).
- Feature flag infrastructure (signals product experimentation culture).
- A/B testing framework or rollout tooling.
- Error monitoring (Sentry, Bugsnag) — signals quality awareness.
- API versioning strategy (signals how breaking changes are managed).
- README framing: user-centric vs. engineer-centric.
- Presence of product specs, PRDs, ADRs in `/docs`.

---

## Developer Advocate / Technical Writer

**Core concerns:** Developer experience, documentation quality, onboarding friction, API ergonomics, example coverage.
**What interviewers probe:** How easy is this to adopt? What's missing from the docs? How would you improve the DX?
**Question patterns:**
- "What's the time-to-hello-world for a new developer using this?"
- "What's the biggest gap in the documentation?"
- "How intuitive is the public API / SDK surface?"
- "What sample apps or tutorials would you build first?"
- "How would you structure a blog post or video walkthrough of this repo?"

**Repo signals to mine:**
- README quality: quickstart, prerequisites, clear examples.
- `/examples` or `/samples` directory presence and coverage.
- API surface clarity (naming conventions, consistency, discoverability).
- Changelog / release notes discipline.
- Contributing guide and issue templates.
- SDK ergonomics (method chaining, error messages, type hints).
- Interactive docs (Swagger UI, Storybook, Docusaurus, Mintlify).

---

## Security Engineer

**Core concerns:** Attack surface, auth/authz patterns, secret management, dependency vulnerabilities, data handling.
**What interviewers probe:** Where are the trust boundaries? How are secrets managed? What's the input validation story?
**Question patterns:**
- "Where are the trust boundaries in this system?"
- "How are secrets and credentials managed?"
- "What's the input validation and sanitization strategy?"
- "How would you find and fix the most critical vulnerability here?"
- "How is auth implemented — what are the weaknesses?"
- "What does the dependency tree look like from a supply chain risk perspective?"

**Repo signals to mine:**
- Secret management (env vars, Vault, AWS Secrets Manager — or hardcoded 🚩).
- Auth implementation (JWT, sessions, OAuth2 flows — and where tokens are stored).
- Input sanitization (SQL parameterization, HTML escaping, schema validation).
- Dependency audit files (`npm audit`, `pip-audit`, Dependabot, Renovate config).
- CORS, CSP, rate limiting configuration.
- Logging of sensitive data (PII, tokens in logs 🚩).
- HTTPS enforcement, certificate pinning.
- Security-relevant tests (auth bypass, injection tests).

---

## General SWE (fallback)

Use when the role is unspecified or very broad.

**Balanced coverage across:**
- Code quality and patterns.
- System design concepts the repo demonstrates.
- Testing and reliability practices.
- Key technical decisions made.
- Onboarding complexity.

**Default question mix:** 30% overview, 25% technical depth, 20% tradeoffs, 15% testing/quality, 10% gotchas.
