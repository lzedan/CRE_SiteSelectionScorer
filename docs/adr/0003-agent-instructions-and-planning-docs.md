# ADR-0003: CLAUDE.md is committed; planning docs stay outside the repo

- **Status:** Accepted (owner decision, brief §19 item 10). This deviates from brief §5.
- **Date:** 2026-12-22

## Context

The brief's layout (§5) places `PROJECT_BRIEF.md` at the repo root, and §19 asks whether an agent instruction file is committed.

## Decision

- **`CLAUDE.md` is committed.** It holds only commands, architecture notes and working agreements, nothing sensitive (brief §14).
- **`PROJECT_BRIEF.md` and the planning report stay in the parent directory, outside this repo.** `CLAUDE.md` points agents to `../PROJECT_BRIEF.md`. Whatever the repo needs from them is restated in ADRs, the README and `docs/`.

## Alternatives

- Commit `PROJECT_BRIEF.md` as the brief suggests. The owner preferred to keep the planning material private.
- Keep `CLAUDE.md` local and gitignored. Committing it supports the README's "How this was built" section.

## Consequences

- A fresh clone has no brief. Scope and decisions must be discoverable from the ADRs, `docs/` and the README.
- Agents working in a fresh clone without the parent directory should rely on the ADRs and `docs/handoff/LATEST.md`.
