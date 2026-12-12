from unittest.mock import patch

from fastapi.testclient import TestClient

from backend.app import main


def test_startup_loads_temple_directory_and_shutdown_closes_client():
    with TestClient(main.app) as client:
        assert client.get("/health").json() == {"status": "ok"}
        response = client.get("/temples")
        assert response.status_code == 200
        assert {"name": "Payson Utah Temple", "id": 4007811, "orgId": "4007811"} in response.json()
        session = main.CLIENT.client
    assert session.is_closed
    assert main.CLIENT is None


def test_invalid_date_does_not_query_scheduling_service():
    with TestClient(main.app) as client, patch.object(main.CLIENT, "get_sessions") as get_sessions:
        response = client.get("/availability", params={"templeId": 1, "date": "invalid"})
        assert response.status_code == 400
        get_sessions.assert_not_awaited()
