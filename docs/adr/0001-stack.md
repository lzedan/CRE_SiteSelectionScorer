# ADR-0001: Stack

- **Status:** Accepted
- **Date:** 2026-12-22

## Context

The project brief fixes the stack for the MVP (brief §3 and §4) and asks for every library version and data endpoint to be re-verified at scaffold time. This ADR records the stack and what that verification found on 2026-12-22.

## Decision

Adopt the brief's stack:

- **Python 3.13** uv workspace (`packages/core`, `packages/etl`, `apps/api`), with Ruff, mypy (strict) and pytest.
- **API:** FastAPI + Strawberry GraphQL, with SQLAlchemy (async) + GeoAlchemy2 + asyncpg and Alembic. One container image runs on Lambda (via Lambda Web Adapter), on Fargate and locally.
- **ETL:** GeoPandas, Shapely, DuckDB (spatial + h3), h3, PyArrow and Tippecanoe. These live in the ETL image only.
- **DB:** PostgreSQL + PostGIS on RDS (optional h3-pg).
- **Web:** React + TypeScript + Vite, Apollo Client + GraphQL Code Generator, MapLibre GL + react-map-gl, pmtiles, deck.gl and h3-js.
- **Testing:** pytest + Testcontainers (PostGIS) and Playwright.
- **Infra:** AWS CDK v2 in Python.

M0 installs only what the scaffold uses. Each remaining dependency is added, and pinned, in the milestone that first needs it.

### Versions verified at scaffold (2026-12-22)

| Package | Brief | Verified | Note |
|---|---|---|---|
| strawberry-graphql | 0.347.x | **0.348.0** | Exact pin (still 0.x) |
| pyarrow | 26 | **27.0.0** | Pin when ETL adds it (M1) |
| TypeScript | (unspecified) | **7.1** | Vite template default |
| uv / Ruff / mypy / pytest | 0.14 / 0.17 / 2.5 / 9.2 | 0.14.0 / 0.17.8 / 2.5.0 / 9.2.0 | |
| FastAPI / Pydantic / SQLAlchemy | 0.168 / 2.14 / 2.1 | 0.168.4 / 2.14.4 / 2.1.10 | |
| React / Vite / Apollo / MapLibre | 19.3 / 8.4 / 4.3 / 6.23 | 19.3.1 / 8.4.5 / 4.3.12 / 6.23.1 | |
| Playwright / aws-cdk-lib | 1.66 / 2.279 | 1.66.1 / 2.279.0 | |

### Database version (brief §18)

The newest GA PostgreSQL major on RDS is **18** (18.7), with **PostGIS 3.6.3** and **h3-pg 4.2.3** available. PostgreSQL 19 is preview-only on RDS, and preview builds don't support h3-pg. Local dev and Testcontainers use `postgis/postgis:18-3.6` to match. That image is published for amd64 only.

### Python 3.13 vs 3.14 (brief §18, §19 item 11)

cp314 wheels exist for shapely, pyarrow, asyncpg, psycopg-binary and pydantic-core. duckdb and pyogrio ship abi3 wheels that cover 3.14. **h3 ≥ 4.4 publishes no macOS x86_64 wheels for any Python version**, so on Intel Macs h3 builds from its sdist under either version. That's not a reason to prefer one version over the other. We stay on the brief's default, **3.13**, pending the owner's confirmation (§19 item 11).

### Frontend linter

The current Vite `react-ts` template ships **oxlint** instead of ESLint. We keep oxlint. The brief only requires "lint".

## Alternatives

As listed in brief §2: Graphene, Mapbox GL JS, Java services, Next.js SSR, App Runner, Aurora DSQL and Kubernetes. Each is excluded there with reasons.

## Consequences

- The API image stays slim: GeoPandas and GDAL never enter the request path.
- Version pins are verified per milestone, not only once.
- Intel-Mac contributors need a C toolchain (Xcode CLT) to build h3 from source, starting in M1/M3.
