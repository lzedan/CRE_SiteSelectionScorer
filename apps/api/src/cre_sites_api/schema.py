"""GraphQL schema. M0 placeholder; the real schema (brief §10) lands in M4."""

import strawberry


@strawberry.type
class Query:
    @strawberry.field
    async def api_version(self) -> str:
        from cre_sites_api import __version__

        return __version__


schema = strawberry.Schema(query=Query)
