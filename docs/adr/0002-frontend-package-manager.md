# ADR-0002: Frontend package manager is npm

- **Status:** Accepted (owner decision, brief §19 item 10)
- **Date:** 2026-12-22

## Context

`apps/web` needs a package manager, and the brief leaves the choice between npm and pnpm open.

## Decision

Use **npm**, which ships with Node 24, so there's nothing extra to install. `apps/web/package-lock.json` is committed, and CI installs with `npm ci`.

## Alternatives

- **pnpm** (through corepack): stricter dependency isolation and faster installs, but one more tool to enable for every contributor and in CI.

## Consequences

- Commands: `npm ci`, `npm test`, `npm run typecheck|lint|build`.
- The Node version is pinned in `apps/web/.nvmrc` and `engines.node`.
