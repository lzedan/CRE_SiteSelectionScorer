# Handoff: latest

- **Updated:** 2026-12-22
- **Milestone:** M0 (scaffold): done locally, but not yet accepted. CI hasn't run on a PR because the repo has no remote or commits yet.

## What changed this session

- Scaffolded the uv workspace (Python 3.13): `packages/core` (`cre_sites_core`), `packages/etl` (`cre_sites_etl`, `cre-etl` CLI stub) and `apps/api` (`cre_sites_api`: FastAPI with `/api/healthz` and a placeholder Strawberry schema at `/graphql`).
- Scaffolded `apps/web`: Vite 8 + React 19 + TS 7, with Vitest + Testing Library, and the oxlint the template ships. The page is a placeholder with the candidacy disclaimer.
- `docker-compose.yml` runs `postgis/postgis:18-3.6`, matching RDS's newest GA major (PG 18.7 / PostGIS 3.6.3).
- Added a Testcontainers PostGIS smoke test (`-m integration`), pre-commit (ruff, mypy, uv-lock, gitleaks, large-file guard) and `.github/workflows/ci.yml` (python, web and gitleaks jobs).
- Added the README skeleton, `SECURITY.md`, the `ATTRIBUTION.md` stub, `.env.example` and `.gitignore`.
- ADRs: 0001 stack (with the versions re-verified today), 0002 npm, 0003 CLAUDE.md committed and planning docs kept outside the repo.
- Local toolchain (owner's Intel Mac): uv, gh, gitleaks, colima, lima and docker plus compose went into `~/.local/bin` (and `~/.docker/cli-plugins`) from official release binaries. Homebrew no longer supports Intel. pre-commit came from `uv tool install`.

## Verified locally

`docker compose up -d db`, `uv run pytest` (7 passed, including integration), ruff, mypy strict, and web `typecheck`/`lint`/`test`/`build`.

## Open: brief §19 decisions (confirm with the owner before coding past M0)

| # | Decision | Status |
|---|---|---|
| 1 | License + contribution policy | **Open.** No `LICENSE` file until decided |
| 2 | API compute: Lambda + LWA vs ECS Express | Open (default: Lambda) |
| 3 | DB: RDS t4g.micro vs Aurora Serverless v2 | Open (default: RDS) |
| 4 | Keep Java out | Open (default: yes) |
| 5 | IaC: CDK (Python) vs OpenTofu-first | Open (default: CDK) |
| 6 | Repo and package names (`cre_sites` prefix is a placeholder) | Open |
| 7 | Study area: Hillsborough only vs + Pinellas/Pasco | Open (default: Hillsborough) |
| 8 | Basemap: Protomaps PMTiles vs Amazon Location | Open |
| 9 | AWS account (dedicated? Free vs Paid plan) | Open |
| 10 | Frontend package manager; commit CLAUDE.md | **Decided:** npm (ADR-0002); CLAUDE.md committed (ADR-0003) |
| 11 | Python 3.13 vs 3.14 | 3.13 in use (ADR-0001); awaiting confirmation |

## Next 3 steps

1. The owner reviews the scaffold, makes the first commit, creates the GitHub repo and pushes. Open a PR to get CI green, which closes M0's last acceptance item.
2. Confirm the open §19 decisions above and record each as an ADR.
3. Start M1: work through brief §18's data items (DOR use codes, FGIO county field, FDOT `COUNTY` format, ACS variable IDs, Overture release path), then write `config/sources.yaml` and `fetch`/`normalize` for `fdot_aadt`.
