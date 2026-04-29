# Categorization Guide

## Role slug mapping

Map free-text role input to one of these canonical slugs:

| Slug | Matches |
|------|---------|
| `backend-engineer` | Backend, Backend Engineer, Backend Developer, Systems Engineer, Server-side, API Engineer |
| `frontend-engineer` | Frontend, Frontend Engineer, Frontend Developer, UI Engineer, Web Developer |
| `fullstack-engineer` | Full Stack, Full-Stack, Full Stack Engineer, Fullstack Developer |
| `ml-ai-engineer` | ML Engineer, AI Engineer, Machine Learning Engineer, MLOps, AI/ML |
| `ai-engineer-llm` | AI Engineer (LLM), LLM Engineer, GenAI Engineer, Generative AI, Prompt Engineer |
| `ai-product-builder` | AI Product Builder, Indie AI Developer, AI Builder, Founding Engineer (AI), AI Startup |
| `llm-researcher` | LLM Researcher, Foundation Model Researcher, Applied Researcher (LLM), NLP Researcher |
| `devops-sre` | DevOps, SRE, Platform Engineer, Infrastructure Engineer, DevSecOps, Cloud Engineer, Site Reliability |
| `data-engineer` | Data Engineer, Data Platform, Data Infra, ETL Engineer, Analytics Engineer |
| `engineering-manager` | Engineering Manager, EM, Tech Lead Manager, Engineering Lead |
| `product-manager` | Product Manager, PM, Technical PM, AI PM, Product Lead |
| `developer-advocate` | Developer Advocate, DevRel, Technical Writer, Developer Experience |
| `security-engineer` | Security Engineer, AppSec, Infosec, Penetration Tester, Security Researcher |
| `general-swe` | General SWE, Software Engineer (unspecified), SDE, Programmer (fallback when no match above) |

---

## 4 question buckets

### Bucket 1: Base Concepts
Questions that probe depth and reasoning about the core technical domain of the role. Target: engineers who have been doing this for 3+ years should answer confidently with nuance.

**Calibration:**
- ✅ "Walk me through how you'd design a connection pool — what tradeoffs matter?"
- ✅ "Why might you prefer eventual consistency over strong consistency in a distributed cache?"
- ❌ Too basic: "What is a REST API?" — tests recall, not reasoning
- ❌ Too senior: "How would you design the data architecture for a company with 50 data teams?" — org-level, not mid-level

### Bucket 2: New Developments
Questions about paradigm shifts, new tooling, and evolving practices that a current practitioner would have encountered or formed opinions about. The "recent" window is roughly the last 3 years from model training.

**Calibration:**
- ✅ "How has the shift to edge runtimes changed how you think about backend architecture?"
- ✅ "What's your take on the tradeoffs of React Server Components vs. the traditional client hydration model?"
- ❌ Too evergreen: "What do you think about microservices?" — been debated for a decade, not "new"
- ❌ Too bleeding edge: "What's your view on [framework released 2 months ago]?" — most candidates won't have hands-on experience

### Bucket 3: Applied / Scenario
Situational and design questions where the candidate must reason through a concrete problem. Focus on decisions, tradeoffs, and outcomes — not trivia.

**Calibration:**
- ✅ "You're seeing p99 latency spikes every 30 minutes. Walk me through your debugging approach."
- ✅ "Your team needs to add multi-tenancy to a single-tenant SaaS. What's your design approach?"
- ❌ Too vague: "Tell me about a challenging project." — behavioral, not technical scenario
- ❌ Too algorithmic: "Implement LRU cache in Python." — coding puzzle, not scenario

### Bucket 4: Failure Modes
Questions that reveal whether the candidate understands failure scenarios, has learned from mistakes, and can spot anti-patterns. These separate experienced engineers from those who've only worked in happy-path conditions.

**Calibration:**
- ✅ "What's a common mistake engineers make when implementing distributed locking, and how do you avoid it?"
- ✅ "Your deployment pipeline has been getting slower every quarter. What might be causing that, and how would you fix it?"
- ❌ Too behavioral: "Tell me about a time you failed." — HR question, not failure mode
- ❌ Too trivial: "What happens if you forget a semicolon?" — not mid-level territory

---

## Mid-level calibration summary (3–8 years WEx)

Include questions where the candidate is expected to:
- Have hands-on experience building and debugging in production
- Have formed opinions on tooling and approach, not just "learned about" them
- Understand system-level consequences of their code decisions
- Have encountered failure modes and war stories

Exclude questions that only test:
- Textbook definitions ("what is X")
- Pure algorithm/data structure puzzles (LeetCode-style)
- Staff/principal-level org and strategy decisions
- Entry-level "how do you get started" questions
