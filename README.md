# CRE site-selection scorer

> **Status: M0 (scaffold).** Nothing is scored yet. See [docs/handoff/LATEST.md](docs/handoff/LATEST.md) for progress.

A web app that scores candidate commercial and industrial parcels in the Tampa Bay area using **only free, public data**: FDOT traffic counts, Florida DOR parcels, Census ACS and Overture Places. Every score comes with an explainable factor-by-factor breakdown and user-adjustable weights. The backend is typed Python (FastAPI + Strawberry GraphQL on PostGIS). The frontend is React + TypeScript + Apollo Client + MapLibre, and map geometry ships as PMTiles vector tiles.

_Screenshot/GIF and demo URL: added in M6._

## Architecture

_Diagram added in M7 ([docs/architecture.md](docs/architecture.md))._

### Why GraphQL for scores but vector tiles for geometry

_Written in M4/M5._

### What we deliberately didn't use, and why

_Written in M7: Java, Mapbox GL JS, Google Places, App Runner, NAT gateway, Graphene, scraping._

## Data sources

_Vintages and refresh cadence summarized here in M1; details in `docs/data-sources.md`._

## Cost

_Cost model and measured Lambda cold-start numbers in `docs/cost.md` (M7)._

## Local quick-start

Prerequisites: [uv](https://docs.astral.sh/uv/) 0.14, Node 24 + npm, and a Docker engine.

```sh
docker compose up -d db          # local PostGIS 18 / 3.6
uv sync                          # Python 3.13 workspace (uv installs Python if needed)
uv run pytest                    # unit + integration (Testcontainers needs Docker)
(cd apps/web && npm ci && npm test)
```

ETL (from M1) needs a free [Census API key](https://api.census.gov/data/key_signup.html) in `CENSUS_API_KEY`. See `.env.example`.

## Attributions and disclaimers

See [ATTRIBUTION.md](ATTRIBUTION.md). Candidate sites come from land-use codes and **do not indicate that a property is for sale or lease**. Scores are illustrative, not investment advice.

## How this was built

The architecture, data model, scoring method and architecture decision records ([docs/adr/](docs/adr/)) are the owner's. The implementation was pair-programmed with Claude Code, and every change was reviewed and tested.

## License

Not yet chosen. No license is granted until a `LICENSE` file is added.
