from datetime import date
from unittest.mock import patch

import httpx
import pytest

from backend.app.client import TempleClient
from backend.app.models import AppointmentType


@pytest.mark.asyncio
@pytest.mark.parametrize("wrapped", [True, False])
async def test_get_sessions(wrapped):
    rows = [{"sessionId": "123", "startTime": "2024-01-01T10:00:00", "availableSeats": 5}]
    client = TempleClient(session_cookies={"id": "test"})
    try:
        with patch.object(client.client, "post") as post:
            post.return_value = httpx.Response(
                200,
                request=httpx.Request("POST", "https://example.test"),
                json={"sessionInfo": rows} if wrapped else rows,
            )
            sessions = await client.get_sessions(1, AppointmentType.PROXY_BAPTISM, date(2024, 1, 1))
    finally:
        await client.close()

    assert len(sessions) == 1
    assert sessions[0].sessionId == "123"
    assert sessions[0].remainingSeats == 5
    post.assert_awaited_once_with(
        "/api/templeSchedule/getSessionInfo",
        json={
            "templeOrgId": 1,
            "appointmentType": "PROXY_BAPTISM",
            "sessionYear": 2024,
            "sessionMonth": 1,
            "sessionDay": 1,
            "days": 1,
        },
    )
