"""ASGI app factory. The same image runs locally, on Lambda (via LWA) and on Fargate."""

from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from cre_sites_api.schema import schema


def create_app() -> FastAPI:
    app = FastAPI(title="CRE site-selection scorer")

    @app.get("/api/healthz")
    async def healthz() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(GraphQLRouter(schema), prefix="/graphql")
    return app


app = create_app()
