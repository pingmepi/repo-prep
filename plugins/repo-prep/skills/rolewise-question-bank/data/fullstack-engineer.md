# Interview Question Bank: Full Stack Engineer

**Role slug:** `fullstack-engineer`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Where do you draw the line between what logic lives in the API vs. the frontend? Walk me through a decision you made and why.
2. How do you think about authentication — what happens in the browser, what happens at the API layer, and where can it go wrong?
3. Explain the tradeoffs between SSR, SSG, ISR, and CSR. When would you mix them in a single application?
4. Walk me through how you'd handle optimistic updates that fail — what's the user experience and what's the recovery path?
5. How does a REST API's shape affect frontend code quality? Give a concrete example of a poorly shaped API and its impact.
6. How do you approach shared types or contracts between your API and frontend? What breaks when you don't?
7. Walk me through how you'd implement a real-time notification system — what technologies, where does complexity live?
8. You're designing a form with 20 fields that needs client-side and server-side validation. How do you avoid duplicating validation logic?
9. How do you think about database schema design when you know it'll drive a heavily interactive UI?
10. What's the relationship between your data model, your API contract, and your frontend component design? Where do impedance mismatches appear?
11. Walk me through how you'd implement a file upload flow from frontend drag-and-drop to cloud storage.
12. How do you handle environment configuration that needs to exist on both client and server without leaking secrets?
13. Explain how CORS works and walk me through a debugging session for a CORS issue you'd encounter in full stack development.

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. How has Next.js App Router changed the mental model for full stack development? What does it get right and what creates new confusion?
2. What's your take on tRPC vs. GraphQL vs. REST for a new full stack TypeScript application in terms of developer experience and long-term maintainability?
3. How do React Server Components change where you put data fetching logic? What would you migrate and what would you leave alone?
4. What's your opinion on the Bun/Node debate for backend services — when does the runtime choice actually matter?
5. How has Prisma (and similar typed ORMs) changed how you think about the database-application boundary?
6. What are the tradeoffs of a monorepo (Turborepo/Nx) for a full stack application vs. separate repositories?
7. How do you think about edge functions for full stack apps — what moves to the edge and what stays at origin?
8. What does "streaming" in the context of React 18 and Next.js actually mean for how you build pages?
9. How has the emergence of Supabase/Neon/PlanetScale changed the full stack architecture decision space?
10. What's your take on Zod for runtime validation — how do you use it across the full stack without duplication?
11. How do you think about AI-assisted features (LLM calls) in a full stack app — where do they fit in the request lifecycle?
12. How has deployment tooling (Vercel, Railway, Fly.io) changed what's reasonable for a solo full stack engineer to operate?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. Build a multi-tenant SaaS where users can invite team members, set permissions, and see each other's data — what does the data model look like and what are the API boundaries?
2. Your full stack app is working locally but has a race condition in production only visible under concurrent users. How do you reproduce and fix it?
3. Design the data model and API for a social feed where users follow each other and see posts from people they follow, sorted by recency.
4. You need to add a real-time chat feature to an existing full stack app. Walk me through your architecture decisions from database to websocket to UI.
5. A user reports that after logging out, they can still access their old session in another tab. Walk me through the failure mode and fix.
6. Design a notifications system where users get in-app, email, and push notifications based on configurable preferences.
7. Your app needs to support offline-first functionality for key features. What's your strategy for data sync and conflict resolution?
8. Walk me through how you'd implement a search feature with autocomplete across user-generated content in a full stack app.
9. You need to build a dashboard that shows metrics from 5 different services. How do you handle the aggregation — on the backend, in the database, or in the frontend?

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. Walk me through a scenario where a full stack engineer accidentally exposes sensitive data to the frontend — what caused it and how do you prevent it?
2. What's the most common mistake when implementing role-based access control across both frontend (hiding UI) and backend (enforcing rules)?
3. What breaks when your API types and frontend types drift out of sync? How do teams usually discover this and what prevents it?
4. Walk me through how a timing attack can be introduced in a full stack authentication flow — what's vulnerable and how do you fix it?
5. What goes wrong when you put business logic in the frontend instead of the API layer? Give a concrete example.
6. Your app is slow on first load. You profile it and find both large bundle size and slow API responses. How do you prioritize fixes?
7. What are the failure modes of calling third-party APIs directly from the frontend instead of proxying through your backend?
8. What's wrong with using localStorage for session tokens, and what's the safer approach?
9. A deploy broke something for only some users. What are the likely causes in a full stack context — what do you check first?
10. Walk me through what happens when database migrations and application deploys are not coordinated — what breaks, in what order?
