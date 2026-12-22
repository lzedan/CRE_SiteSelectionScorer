from fastapi.testclient import TestClient

from cre_sites_api.app import create_app

client = TestClient(create_app())


def test_healthz() -> None:
    response = client.get("/api/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_graphql_answers_a_query() -> None:
    response = client.post("/graphql", json={"query": "{ apiVersion }"})
    assert response.status_code == 200
    assert response.json() == {"data": {"apiVersion": "0.0.0"}}
