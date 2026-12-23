# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Source of truth and session routine

- **`../PROJECT_BRIEF.md`** (in the parent directory, deliberately *outside* this public repo; see ADR-0003) is the source of truth for scope, stack, data sources, the scoring method and milestones (§16). Read it before starting a milestone. The brief's own §5 layout lists it at the repo root; ignore that.
- `../CRE site selection MVP plan.md` is private background research. **Never copy its content into this repo**: it covers licensing strategy, employment and commercialization.
- If the parent directory isn't present (for example in a fresh clone), rely on `docs/adr/` and `docs/handoff/LATEST.md`.
- **Start of session:** read `docs/handoff/LATEST.md`. **End of session:** update it with what changed, milestone status, open questions and the next 3 concrete steps.
- **Gates:** don't code past M0 until the open brief §19 decisions are confirmed with the repo owner. They're tracked in the handoff file. Before relying on anything in brief §18 "Verify first", check it. Re-verify library versions and data endpoints when a milestone first adds them.
- Record every architecture decision, and every deviation from the brief, as `docs/adr/NNNN-short-title.md` (Context / Decision / Alternatives / Consequences).

## Commands

Python (uv workspace, Python 3.13; run from the repo root):

```sh
uv sync                                   # install all workspace members + dev group
uv run pytest                             # unit + integration (integration needs Docker)
uv run pytest -m "not integration"        # no Docker needed
uv run pytest packages/etl/tests/test_cli.py::test_parser_rejects_unknown_step   # single test
uv run ruff check --fix . && uv run ruff format .
uv run mypy                               # strict; checks the src/ dirs listed in pyproject
uv run cre-etl <step> <source> [--vintage …] [--counties …]   # ETL CLI (stub until M1)
uv run uvicorn cre_sites_api.app:app --reload                 # API: /api/healthz, /graphql
```

Web (`apps/web`, npm; see ADR-0002):

```sh
npm ci && npm run dev
npm test                                  # vitest run
npx vitest run src/App.test.tsx -t "disclaimer"               # single test
npm run typecheck && npm run lint && npm run build             # lint is oxlint
```

Other:

```sh
docker compose up -d --wait db            # local PostGIS (postgis/postgis:18-3.6)
pre-commit run --all-files                # ruff, mypy, uv-lock, gitleaks, large-file guard
```

CI (`.github/workflows/ci.yml`) runs the same checks with `uv sync --locked` and `npm ci`. After changing dependencies, commit `uv.lock` / `package-lock.json`. Playwright e2e and `cdk synth` jobs join CI in M5/M6.

### Local environment quirks (owner's Intel Mac)

- The Docker engine is **Colima** (`colima start`), not Docker Desktop. Testcontainers ignores docker contexts, so integration tests need:
  `DOCKER_HOST=unix://$HOME/.colima/default/docker.sock TESTCONTAINERS_DOCKER_SOCKET_OVERRIDE=/var/run/docker.sock uv run pytest`
- Homebrew no longer supports Intel. The dev tools are release binaries in `~/.local/bin`.
- **h3 ≥ 4.4 has no macOS x86_64 wheels**, so it builds from sdist and needs Xcode CLT.
- The PostGIS image tag lives in two places, `docker-compose.yml` and `POSTGIS_IMAGE` in `apps/api/tests/integration/test_postgis.py`. Keep both in step with the newest GA RDS major (ADR-0001).

## Architecture (big picture)

**Workspace members.** The root `pyproject.toml` is a virtual uv workspace and holds all tool config (ruff, mypy, pytest).

- `packages/core` → `cre_sites_core`: pure Python with no I/O. It holds the scoring engine, the source/factor Protocols (`TrafficSource`, `ParcelSource`, `DemographicsSource`, `PoiSource`, `FactorProvider`) and the Pydantic `WeightProfile`.
- `packages/etl` → `cre_sites_etl`: the `cre-etl` CLI. The pipeline steps are `fetch → normalize → score → load → tiles`. Each is idempotent and writes a `manifest.json`. Data flows `raw/{source}/{vintage}/{run_date}/` → `processed/` (GeoParquet) → `tiles/` (PMTiles), locally under the gitignored `./data/`.
- `apps/api` → `cre_sites_api`: FastAPI + Strawberry. `create_app()` in `app.py` mounts `/graphql` and `/api/healthz` (the Lambda Web Adapter readiness path). Alembic migrations will live here.
- `apps/web`: Vite + React + TS. Apollo Client with codegen'd hooks generated from the schema snapshot the API emits. MapLibre reads PMTiles.
- `infra/cdk` (M6): CDK in Python.

**Split of responsibilities that spans files:**

- **GraphQL carries IDs, centroids and scores. Geometry never goes through GraphQL.** Parcels, AADT segments, block groups and H3 hexes are static PMTiles under `/tiles/`.
- **Two images.** The API image holds FastAPI, Strawberry, SQLAlchemy/asyncpg, Shapely and h3 only. GeoPandas, GDAL and Tippecanoe live only in the ETL image. Push heavy spatial work into PostGIS SQL or precompute it in ETL. The same API image must run locally, on Lambda and on Fargate unchanged.
- **Plugin seams.** Providers register through the entry-point group `cre_sites.providers`. This repo registers only public-data providers (`FdotAadtSource`, `FloridaCadastralSource`, ACS, Overture), so other providers can install as separate packages without core changes. The API loads `config/weights/default.yaml` unless `WEIGHTS_PROFILE` (a path or `s3://` URI) overrides it, and it validates the profile at startup.
- **Scoring.** Each factor's raw value is normalized to 0–1 by percentile within the study area and stored in `parcel_factor`. Total = 100 × Σ(wᵢ·nᵢ)/Σ|wᵢ|. Missing factors are marked unavailable and the remaining weights renormalized. **Per-factor contributions must sum to the total.** Custom weights are scored in memory from stored normalized vectors, with no spatial query per request. The default profile is precomputed into `site_score`.
- **Geo conventions.** Storage is SRID 4326. Florida distance and area math uses **EPSG:3086**. H3 indexes are computed in ETL and stored as BIGINT/TEXT, so tests don't need h3-pg. Resolution 8 is the primary grid, with 7 and 9 for zoomed views.
- **API guardrails.** Resolvers are `async def` only. Per-site sub-fields go through DataLoaders, enforced by a query-count test. Depth and complexity limits apply, `first` is capped at 200, `radiusMeters` is capped, and introspection is off in prod.

## Hard rules specific to this project

- **Never commit data** (datasets, tiles, parquet, shapefiles, zips), not even public data. The only exception is tiny synthetic fixtures in `tests/fixtures/`. `.gitignore` and the pre-commit large-file hook back this up.
- **Drop `OWN_NAME` and all `OWN_ADDR*` parcel fields at fetch/normalize.** Never persist them, and keep a test asserting they're absent.
- Don't open `.env` files or credential stores. Config comes from env vars or AWS SSM. Keep AWS account IDs, ARNs and domains out of code; use CDK context and placeholders.
- No scraping of listing sites, no licensed or vendor data, and no Google Places or Routes content on the MapLibre map.
- Put DOR use codes, ACS variable IDs, vintages, Overture release and POI groups in `config/sources.yaml` and weight files, **never hard-coded**. Vintages roll over soon: ACS in Jan 2027, FDOT in Apr 2027.
- AWS cost guardrails are enforced by CDK assertion tests: no NAT gateway, EIP, load balancer or interface VPC endpoints, and RDS must not be public.
- Unit tests never touch the network. Use recorded fixtures. Live-endpoint checks belong only in the scheduled contract-test workflow.
- Attribution and disclaimer text must appear both in `ATTRIBUTION.md` and in the in-app attribution control.
