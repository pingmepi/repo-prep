# Interview Question Bank: Backend Engineer

**Role slug:** `backend-engineer`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. You're designing a connection pool for a service that handles bursty traffic. What parameters matter and how do you tune them?
2. Walk me through how you'd design an idempotent API endpoint — what has to happen at the application layer, and what at the database layer?
3. Your service receives duplicate events from a message queue due to at-least-once delivery. How do you handle deduplication without killing performance?
4. Explain the difference between optimistic and pessimistic locking. When would you reach for each?
5. What does a distributed transaction actually solve, and what does it introduce? When would you avoid it entirely?
6. You have a table with 50M rows being heavily read. Walk me through your indexing strategy decision — what do you consider, and what tradeoffs do you make?
7. What's the N+1 query problem? Walk me through a production scenario where it caused real pain and how you resolved it.
8. Explain how a cache stampede happens and what mechanisms you'd put in place to prevent one.
9. What's the difference between a queue and a topic in a pub/sub system? How does your choice affect consumer scaling?
10. You're choosing between horizontal and vertical scaling for a specific service. Walk me through what factors drive that decision.
11. How do you think about transaction isolation levels in practice? When does "read committed" bite you?
12. Walk me through how you'd implement rate limiting for a public API — where does the limiter live, and what happens at the edge vs. the app layer?
13. What's the difference between a 500 and a 503 in terms of what they imply about your service's health, and how should they be handled differently by the caller?
14. You need to expose a paginated API over a large dataset that changes frequently. Cursor-based vs. offset-based pagination — what's the tradeoff and when does it matter?
15. Explain how you'd design a webhook delivery system that guarantees eventual delivery and allows retries without hammering the receiver.

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. How has the rise of serverless and edge runtimes changed how you think about connection management and cold starts?
2. What's your take on the shift toward event-driven architectures in microservices? What problems does it solve vs. create?
3. How do you think about schema evolution in a service-based architecture — what approaches actually work in production?
4. What's the practical difference between running in a container vs. a VM from a backend engineer's perspective? When does it matter?
5. How do you think about database branching workflows (like PlanetScale's approach or Neon's branching) — do they change how you do migrations?
6. What's your take on the "database per service" pattern? When is it the right call and when does it create more problems than it solves?
7. gRPC vs. REST vs. GraphQL — walk me through a scenario where each is the right choice for an internal service API.
8. How has eBPF and tools like Cilium changed what's possible in network observability and policy enforcement?
9. What are data contracts in the context of APIs and event streams, and why are teams adopting them now?
10. How do you think about async-first vs. sync-first API design for internal services?
11. What's the difference between a service mesh and an API gateway? When do you need both, and when is one sufficient?
12. How has the emergence of Temporal and similar workflow engines changed how you approach long-running operations?
13. What's your opinion on the shift from REST to event sourcing for state management in complex domains?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. Your service's p99 latency spikes every 30 minutes for about 2 minutes. Nothing correlates obviously in your metrics. Walk me through your debugging approach.
2. Design a URL shortener that needs to handle 1000 requests/sec at peak with <100ms p99 latency. Walk through your architecture decisions.
3. Your team needs to add multi-tenancy to a single-tenant SaaS. What are the schema-level approaches and how do you pick one?
4. You're migrating a monolith to services. How do you decide what to extract first, and how do you handle the data seam during the transition?
5. A third-party payment provider you depend on is returning 500s intermittently. How do you design your integration to be resilient to this?
6. Design an audit log system for a fintech app where records must be tamper-evident and queryable. What are the tradeoffs in your approach?
7. You need to add a full-text search capability to an existing application backed by Postgres. Walk me through your decision to use pg_search vs. a dedicated search engine.
8. A database migration needs to run on a table with 100M rows in production. Walk me through how you'd do it with zero downtime.
9. Design a background job system for a SaaS application where jobs have priorities, retries, and need to show status to users.
10. Your service handles file uploads. Walk me through your architecture for handling large files (multi-GB) reliably.
11. You need to implement a feature flag system from scratch. What are the key requirements and how does your design account for them?
12. A service you own is consuming 3x the expected CPU. Walk me through your profiling and optimization approach.
13. Design an API rate limiter that works correctly when you have multiple instances of your service running.

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. What's wrong with catching all exceptions in a service and returning a generic 500? What should happen instead?
2. Walk me through a time when your caching layer made a bug harder to find. What was the signal and how did you track it down?
3. What's the most common mistake engineers make when implementing distributed locking, and what's the safer pattern?
4. You deployed a schema migration that caused a production incident. What was the mechanism of failure and what processes came from it?
5. What goes wrong when you add an index to a large production table without planning the impact on write performance?
6. What are the failure modes of long-lived database transactions, and how do you avoid them in web application code?
7. Your API has been getting slower over the past month, but no single deploy caused it. What's likely happening and how do you investigate?
8. What's the danger of using `SELECT *` in production application code, beyond just "it's inefficient"?
9. A junior engineer proposes storing user sessions in a shared database table. What failure modes do you walk them through?
10. What happens when your message queue backlog grows unboundedly? What usually causes it and what are your options?
11. Walk me through how a missing database index can cause a full-table lock under certain query patterns.
12. What's wrong with implementing retry logic with a fixed delay, and what should you use instead?
13. Your service was down during a deployment because of a database migration that ran before the old code stopped. What pattern prevents this?
