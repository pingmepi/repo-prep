# Audit: prisma/prisma
Date: 2026-04-30

## Finding: CONTRIBUTING.md instructs `nvm install 18` but repo requires Node >=20.19

### The Discrepancy

**Doc claim — CONTRIBUTING.md, line 36 (code block):**
```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.5/install.sh | bash
nvm install 18
npm install --global pnpm@10 ts-node
```

**Actual requirement — package.json, line 7:**
```json
"engines": {
  "node": "^20.19 || ^22.12 || >=24.0",
  "pnpm": ">=10.15 <11"
}
```

### Analysis

CONTRIBUTING.md line 25 correctly states "Install Node.js `>=20.19` minimum" in plain text, but the copy-pasteable code block three lines later (line 36) tells contributors to run `nvm install 18`, which installs Node 18 — a version that fails the `^20.19 || ^22.12 || >=24.0` engine constraint entirely. The preinstall script (`scripts/only-allow-pnpm.js`) enforces pnpm, but there is no equivalent guard for Node version at install time, meaning a contributor who follows the quick-start block verbatim will set up an unsupported environment silently.

### Evidence files
- `/tmp/audit/prisma/CONTRIBUTING.md` — line 36: `nvm install 18`
- `/tmp/audit/prisma/CONTRIBUTING.md` — line 25: prose says `>=20.19`
- `/tmp/audit/prisma/package.json` — line 7: `"node": "^20.19 || ^22.12 || >=24.0"`

### Other checks (no finding)
- `prisma dev` command: exists in CLI.ts (line 134), properly registered — doc matches code.
- `npx create-db --interactive`: referenced in README.md line 152; CLI Init.ts line 712 also emits it as a suggestion — no discrepancy found, it is an external package not shipped in this repo.
- `pnpm@10` in CONTRIBUTING.md line 37: consistent with `packageManager: pnpm@10.15.1` in package.json.
- `pnpm run watch` script: CONTRIBUTING.md line 68 describes it correctly, matches package.json scripts.
