# Interview Question Bank: Frontend Engineer

**Role slug:** `frontend-engineer`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Walk me through the browser's critical rendering path — what are the stages and where are the common bottlenecks?
2. Explain the difference between reflow and repaint. What kinds of CSS or DOM operations trigger each?
3. You need to share state between two sibling components that aren't close in the tree. Walk me through the options and when you'd choose each.
4. What's the difference between `useEffect` with an empty dependency array and `useLayoutEffect`? When does the distinction matter in practice?
5. How does the JavaScript event loop work? Walk me through a concrete scenario where misunderstanding it caused a bug.
6. Explain how browser caching works for static assets — what headers matter, what's the interaction with service workers, and what breaks when you get it wrong?
7. What's the difference between `null`, `undefined`, and missing keys in JavaScript, and when does conflating them cause real bugs?
8. Walk me through how you'd implement accessible keyboard navigation for a custom dropdown component.
9. What's the difference between `React.memo`, `useMemo`, and `useCallback`? When does each actually prevent a re-render?
10. How does CSS specificity work? Walk me through a real scenario where it caused a hard-to-debug style issue.
11. Explain how `Promise.all`, `Promise.allSettled`, and `Promise.race` differ. Give a production use case for each.
12. What's the difference between a controlled and uncontrolled form component in React? When would you prefer one over the other?
13. Walk me through how you'd diagnose and fix a memory leak in a React application.
14. Explain how virtual DOM diffing works in React. What are its limitations and when does it fail to optimize?
15. What's the difference between client-side routing and server-side routing? What breaks if you don't account for both in a SPA?

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. Walk me through your mental model for React Server Components. What does "server" mean here, and how does the data flow differ from a traditional SPA?
2. How do you think about the tradeoffs of moving rendering to the server vs. the client for a data-heavy dashboard?
3. What's your take on the shift toward signals-based reactivity (SolidJS, Preact Signals, Vue's composition API) vs. React's model?
4. How has the rise of edge rendering changed your assumptions about what "fast" means for a web app?
5. What's the practical difference between Turbopack and Webpack for a large application — when does switching matter?
6. How do you think about CSS-in-JS vs. utility-first CSS (Tailwind) vs. CSS modules for a large team? What drives the choice?
7. What are the tradeoffs of using a component library (ShadCN, MUI, Radix) vs. building your own primitives?
8. How has the browser's native capabilities (View Transitions API, CSS Container Queries, `has()` selector) changed what you need JavaScript for?
9. What's your opinion on the "islands architecture" pattern — when does it make sense vs. a full React or full SSR approach?
10. How do you think about TypeScript strictness levels in a frontend codebase — what's the actual cost of being loose?
11. How has the shift to streaming SSR (React 18's Suspense + streaming) changed how you architect data loading?
12. What's your take on the state management landscape — has Zustand/Jotai made Redux obsolete, or do they solve different problems?
13. How do you approach performance budgets in a CI pipeline — what metrics matter and how do you enforce them?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. A page in your app loads noticeably slowly on first visit. Walk me through how you'd diagnose and fix it — what tools and what sequence?
2. You need to build an infinite scroll list that displays 10,000+ items without performance degradation. What approach do you take?
3. Design a real-time collaborative editing feature (like Google Docs) — what are the key technical challenges on the frontend?
4. Your app's bundle size has grown to 2MB gzipped. Walk me through your investigation and prioritization for reducing it.
5. You're adding dark mode to an existing app. Walk me through the implementation approach and the gotchas.
6. Design a data table component that handles sorting, filtering, and pagination — where does logic live and what's the contract with the backend?
7. How do you approach building a design system from scratch for a team of 20 engineers? What are the first things you build and why?
8. A form with 15 fields needs to perform well, support dynamic field validation, and work offline. Walk me through your architecture.
9. You need to implement authentication flows (login, logout, token refresh, protected routes) in a SPA. What are the edge cases?
10. Design a file upload component that supports drag-and-drop, progress indication, and resumable uploads for large files.
11. How would you implement a frontend feature flags system that supports A/B testing without adding render latency?
12. You're building a dashboard that fetches from 6 different API endpoints. How do you handle loading states, error states, and partial failures gracefully?

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. What breaks when you put everything in a global store vs. keeping state local? Walk me through a real scenario where over-centralization caused pain.
2. What are the most common ways engineers accidentally cause memory leaks in React applications?
3. What happens when you add too many items to a React context? What's the actual performance model and how does it break?
4. Walk me through a scenario where `useEffect` dependency arrays caused a stale closure bug and how you diagnosed it.
5. What's wrong with fetching data on every component mount without caching? What does that cost at scale?
6. Your app's CSS is working in dev but broken in production. What's your debugging checklist?
7. A junior engineer sets up React.StrictMode for development. What behaviors should they expect and why do they exist?
8. What are the failure modes of optimistic updates when the server request fails? How do you handle rollback gracefully?
9. Walk me through how an XSS vulnerability gets introduced through React code — what patterns are dangerous?
10. What happens when you use array index as a `key` prop in a list that can reorder? Why does React misbehave?
11. What's the common failure mode when you try to fix a performance problem by adding `useMemo` everywhere?
12. Your CI is passing but your QA environment looks broken after a deploy. What's your hypothesis list and debugging approach?
