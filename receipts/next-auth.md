# Audit: nextauthjs/next-auth

**Date:** 2026-04-30
**Version audited:** next-auth 5.0.0-beta.31 (packages/next-auth/package.json)
**Branch examined:** main (shallow clone at /tmp/audit/next-auth)

---

## Finding: `NEXTAUTH_` env vars declared "no longer in use" but actively consumed in source

### Doc claim

**File:** `docs/pages/getting-started/migrating-to-v5.mdx`, **line 321**

> "All environment variables should be prefixed with `AUTH_`, `NEXTAUTH_` is no longer in use."

### Code reality

`NEXTAUTH_URL`, `NEXTAUTH_SECRET`, and `NEXTAUTH_URL_INTERNAL` are actively read in two separate source files:

**File 1:** `packages/next-auth/src/lib/env.ts`
- Line 8: `const url = process.env.AUTH_URL ?? process.env.NEXTAUTH_URL`
- Line 24: `config.secret ??= process.env.AUTH_SECRET ?? process.env.NEXTAUTH_SECRET`
- Line 25: `const url = process.env.AUTH_URL ?? process.env.NEXTAUTH_URL`
- Comment on line 16-20 explicitly says "For backwards compatibility, `next-auth` checks for `NEXTAUTH_URL`... For the same reason, `NEXTAUTH_SECRET` is also checked."

**File 2:** `packages/next-auth/src/react.tsx` — _most egregious_
- Lines 55-63: The `__NEXTAUTH` client config object reads `NEXTAUTH_URL`, `NEXTAUTH_URL_INTERNAL`, and `VERCEL_URL` with **zero** fallback to `AUTH_URL`.
  ```ts
  baseUrl: parseUrl(process.env.NEXTAUTH_URL ?? process.env.VERCEL_URL).origin,
  basePath: parseUrl(process.env.NEXTAUTH_URL).path,
  baseUrlServer: parseUrl(
    process.env.NEXTAUTH_URL_INTERNAL ??
      process.env.NEXTAUTH_URL ??
      process.env.VERCEL_URL
  ).origin,
  basePathServer: parseUrl(
    process.env.NEXTAUTH_URL_INTERNAL ?? process.env.NEXTAUTH_URL
  ).path,
  ```

### Severity

If a developer follows the migration guide and only sets `AUTH_URL` (dropping `NEXTAUTH_URL` as instructed), `useSession()` and all client-side session calls in `next-auth/react` will silently use an empty/wrong base URL, breaking session resolution on the client. The server-side (`env.ts`) at least falls back to `AUTH_URL`, but the client-side code does not.

### Claims checked (3 total)

1. **"NEXTAUTH_ is no longer in use"** → FAILED. Consumed in both `env.ts` and `react.tsx`. (This finding.)
2. **"`idToken: false` won't entirely disable the ID token"** → Confirmed true by code at `packages/core/src/lib/actions/callback/oauth/callback.ts:249`. The doc's description here is accurate.
3. **"middleware.ts has been renamed to proxy.ts in Next.js 16"** → The source file at `packages/next-auth/src/middleware.ts` still exports from the old path; the doc acknowledges both names; this is a docs/Next.js naming change, not a discrepancy in the library itself.

---

**Verdict:** Finding #1 is the strongest and is fully verified.
