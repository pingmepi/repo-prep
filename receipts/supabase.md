# Supabase Docs/Code Drift Audit
Date: 2026-04-30
Repo: /tmp/audit/supabase (supabase/supabase)

---

## Primary Finding: CONTRIBUTING.md instructs `npm run build`, but the repo actively blocks npm

### Doc claim
**File:** `/CONTRIBUTING.md` line 32
```
Run `npm run build` locally to ensure that your code builds successfully...
```

### Code reality
**File:** `/package.json` line 9
```json
"preinstall": "npx only-allow pnpm"
```
**File:** `/package.json` line 71
```json
"packageManager": "pnpm@10.24.0"
```
**File:** `/package.json` engines block
```json
"engines": { "pnpm": "10.24", "node": ">=22" }
```

`npm install` (which `npm run build` would trigger if `node_modules` is absent) is blocked at the preinstall hook by `only-allow pnpm`. The correct command is `pnpm run build`. Any new contributor following CONTRIBUTING.md verbatim would get an error before the build even starts.

---

## Secondary Finding: DEVELOPERS.md documents wrong pnpm version floor

### Doc claim
**File:** `/DEVELOPERS.md` line 39
```
[pnpm](https://pnpm.io/) version 9.x.x or higher
```

### Code reality
**File:** `/package.json`
```json
"packageManager": "pnpm@10.24.0",
"engines": { "pnpm": "10.24" }
```
**File:** `/pnpm-lock.yaml` line 1
```
lockfileVersion: '9.0'
```

The documented floor is pnpm v9; actual requirement is pnpm v10.24. A contributor installing pnpm 9.x.x as instructed would pass the version check in their head but fail against the engine enforcement. The lockfile format `9.0` was introduced in pnpm v9, but the `packageManager` field pins to v10.24.

---

## Audit Methodology
1. Listed repo structure: apps/, packages/, docker/, supabase/
2. Read README.md, CONTRIBUTING.md, DEVELOPERS.md
3. Examined apps/docs/spec/cli_v1_commands.yaml and cli_v1_config.yaml
4. Read actual supabase/config.toml and docker/docker-compose.yml
5. Grepped for build commands, pnpm version requirements, npm references
6. Parsed package.json programmatically to extract preinstall, engines, packageManager

---

## Verdict
**Winner: CONTRIBUTING.md `npm run build` vs `only-allow pnpm` preinstall guard**

This is the most surprising because it is a *self-defeating* instruction — following it exactly triggers an error from the very repo tooling it describes building. The fix is a one-word change: `npm` → `pnpm`.
