"""Smoke test: Testcontainers can start the same PostGIS image docker-compose uses."""

import psycopg
import pytest
from testcontainers.community.postgres import PostgresContainer

# Keep in step with docker-compose.yml and the RDS major (ADR-0001).
POSTGIS_IMAGE = "postgis/postgis:18-3.6"


@pytest.mark.integration
def test_postgis_extension_is_available() -> None:
    with (
        PostgresContainer(POSTGIS_IMAGE, driver=None) as pg,
        psycopg.connect(pg.get_connection_url()) as conn,
    ):
        conn.execute("CREATE EXTENSION IF NOT EXISTS postgis")
        row = conn.execute(
            "SELECT postgis_lib_version(), current_setting('server_version_num')"
        ).fetchone()
    assert row is not None
    postgis_version, server_version_num = row
    assert postgis_version.startswith("3.6")
    assert int(server_version_num) // 10000 == 18
