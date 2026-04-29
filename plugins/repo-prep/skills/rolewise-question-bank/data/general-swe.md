# Interview Question Bank: General Software Engineer

**Role slug:** `general-swe`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Walk me through how you'd approach debugging a production issue you've never seen before. What's your methodology?
2. How do you think about code readability vs. performance optimization? When do you sacrifice one for the other?
3. Walk me through your mental model for when to write a test vs. not. What's the cost of not testing a piece of code?
4. How do you approach refactoring a large, complex function without breaking existing behavior?
5. What's your framework for making a build-vs-library decision? What factors matter?
6. Walk me through how you'd do a code review for a large PR from a developer you don't know. What are you looking for?
7. How do you think about error handling across an application — what's the contract between a library, a service, and its callers?
8. Walk me through the tradeoffs of synchronous vs. asynchronous processing for a task in your application.
9. How do you approach technical documentation — what do you write and when, and who's the audience?
10. Walk me through how you'd estimate a task you've never done before. What's your process?
11. How do you think about backward compatibility when making changes to a shared library or API?
12. Walk me through how you approach performance profiling when something is slow but you don't know why.

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. How has AI-assisted coding (Copilot, Cursor, Claude) changed how you write and review code? What do you trust vs. verify?
2. What's your opinion on the shift toward type safety across the stack (TypeScript, Python type hints, Rust) — what has it changed about how teams write code?
3. How has containerization changed how you think about local development, dependency management, and production parity?
4. What's your take on infrastructure as code — how has it changed the relationship between developers and the systems they deploy to?
5. How do you think about observability as a software engineer, not just an ops concern?
6. What's changed about how you approach testing in a world where AI can generate tests for you?
7. How has the rise of monorepos and build systems like Turborepo, Nx, and Bazel changed how large teams manage shared code?
8. What's your opinion on the "shift left" movement — earlier testing, earlier security, earlier observability — what does it actually change in day-to-day work?
9. How has streaming and event-driven architecture changed how you think about application design?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. You're asked to add a new feature to a codebase you've never worked in. Walk me through your first 2 days.
2. A critical bug is causing 5% of transactions to fail silently. Walk me through how you'd diagnose and fix it.
3. You need to migrate a service from one database to another with zero downtime. What's your strategy?
4. Design a simple URL shortener — walk me through your data model, API design, and the tradeoffs you'd make at each step.
5. You've been asked to reduce your service's error rate from 0.5% to 0.1%. Where do you start?
6. Walk me through how you'd implement rate limiting for an API without a third-party service.
7. A legacy codebase has zero tests and you've been asked to add a new feature. What do you do first?
8. Your team is discussing two approaches to a technical problem with significant tradeoffs. How do you facilitate the decision?
9. You need to deliver a feature in 2 weeks that you think requires 6 weeks. How do you handle this?

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. Walk me through a scenario where over-engineering a solution caused more problems than the original problem it was solving.
2. What's wrong with catching all exceptions at the top level and logging them without re-raising? What information do you lose?
3. Walk me through how "works on my machine" becomes a production incident — what's the underlying failure and what prevents it?
4. What are the failure modes of a "big bang" refactor vs. an incremental refactor? When does each approach get engineers into trouble?
5. Walk me through how technical debt accumulates when a team always prioritizes new features over sustainability work.
6. What's wrong with writing tests after the fact, after code is already working? What do you miss?
7. Walk me through how premature optimization damages a codebase — give a concrete example.
8. What happens when a team doesn't have clear ownership of shared libraries? What breaks over time?
9. What's the most common failure mode when engineers write code that works correctly but can't be understood or maintained by the next person?
