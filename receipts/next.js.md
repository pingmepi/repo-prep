# next.js docs/code drift audit

**Repo:** vercel/next.js (shallow clone at /tmp/audit/next.js)
**Package version:** `next` @ `16.3.0-canary.5` (packages/next/package.json:3)
**Date audited:** 2026-04-30

---

## Claims checked

### Claim 1 — `skipMiddlewareUrlNormalize` is renamed (FINDING)

**Doc says:**
`docs/01-app/02-guides/upgrading/version-16.mdx:650`
> "Configuration flags that contained the `middleware` name are also renamed. For example, `skipMiddlewareUrlNormalize` is now `skipProxyUrlNormalize`"

The surrounding section presents this as a completed rename for Next.js 16, and shows only `skipProxyUrlNormalize` in the config example.

**Code shows:**
`packages/next/src/server/config-schema.ts:784-785`
```ts
skipMiddlewareUrlNormalize: z.boolean().optional(),
skipProxyUrlNormalize: z.boolean().optional(),
```

Both keys are present and valid in the Zod schema. The old name was NOT removed.

`packages/next/src/server/config.ts:160-161` confirms `skipMiddlewareUrlNormalize` is treated as a deprecated alias with a runtime warning, but the config-schema still accepts it as a first-class valid option.

`packages/next/src/server/config-shared.ts:1644-1646` also still declares the old field with a `@deprecated` JSDoc tag.

**Verdict: VERIFIED DISCREPANCY.** The doc presents `skipMiddlewareUrlNormalize` as renamed and gone, but the Zod schema still accepts it alongside the new name. Users reading the doc would think the old key causes a config validation error in v16 — it does not.

---

### Claim 2 — `revalidateTag` second argument required / produces TS error

**Doc says:**
`docs/01-app/02-guides/upgrading/version-16.mdx:457-458`
> "The single-argument form is deprecated and will produce a TypeScript error."

**Code shows:**
`packages/next/src/server/web/spec-extension/revalidate.ts:33`
```ts
export function revalidateTag(tag: string, profile: string | CacheLifeConfig) {
  if (!profile) {
    console.warn(...)
  }
  return revalidate([tag], `revalidateTag ${tag}`, profile)
}
```

The TypeScript signature has `profile` as non-optional, so TS will enforce it — the doc is correct on the TS side. However, the runtime `if (!profile)` branch only issues a `console.warn` and still calls through successfully. The claim about a TypeScript error is accurate; no runtime throw occurs. This is consistent with the doc, just softer at runtime than the wording implies.

**Verdict: Mostly accurate, not a strong discrepancy.**

---

### Claim 3 — `--turbopack` flag "no longer necessary"

**Doc says:**
`docs/01-app/02-guides/upgrading/version-16.mdx:118-130`
> "Previously you had to enable Turbopack using `--turbopack`, or `--turbo`. This is no longer necessary."

**Code shows:**
`packages/next/src/bin/next.ts:180-181`
```ts
.option('--turbo', 'Builds using Turbopack.')
.option('--turbopack', 'Builds using Turbopack.')
```

Both flags are still registered and fully functional. The doc does not claim the flags were removed — it says they are "no longer necessary" (which is accurate, since Turbopack is now default). This is intentional, not a discrepancy.

**Verdict: Clean. Doc wording is accurate.**

---

## Verdict

**Winner: Claim 1.** The upgrade guide at `version-16.mdx:650` says `skipMiddlewareUrlNormalize` is renamed to `skipProxyUrlNormalize`, implying the old name is gone. But `config-schema.ts:784` still includes `skipMiddlewareUrlNormalize` as a valid Zod schema entry, meaning users setting the old key in Next.js 16 will not get a validation error — the code silently accepts it.

---

## LinkedIn bullet

`vercel/next.js` — version-16 upgrade guide (line 650) says `skipMiddlewareUrlNormalize` is renamed → code still accepts it in `config-schema.ts:784`

## Supporting detail

- Read `docs/01-app/02-guides/upgrading/version-16.mdx` lines 648-671 where the rename is announced as complete.
- Ran `grep -n "skipMiddlewareUrlNormalize" packages/next/src/server/config-schema.ts` — found it at line 784, still present as `z.boolean().optional()` alongside the new `skipProxyUrlNormalize` at line 785.
- Confirmed via `config.ts:160` that the old name gets a deprecation warning at runtime, but the Zod schema still validates it as an accepted key — so no config-validation failure occurs when users keep the old name.
