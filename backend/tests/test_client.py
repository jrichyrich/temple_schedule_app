import pytest
from unittest.mock import AsyncMock, patch
from datetime import date
from backend.app.client import TempleClient
from backend.app.models import AppointmentType

@pytest.mark.asyncio
async def test_get_sessions():
    mock_response = {
        "sessionInfo": [
            {
                "sessionId": "123",
                "startTime": "2024-01-01T10:00:00",
                "availableSeats": 5
            }
        ]
    }
    
    with patch("httpx.AsyncClient.post", new_callable=AsyncMock) as mock_post:
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = mock_response
        
        client = TempleClient(session_cookies={"id": "test"})
        sessions = await client.get_sessions(1, AppointmentType.PROXY_BAPTISM, date(2024, 1, 1))
        
        assert len(sessions) == 1
        assert sessions[0].sessionId == "123"
        assert sessions[0].remainingSeats == 5
        
        # Verify payload
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        assert kwargs['json']['templeOrgId'] == 1
        assert kwargs['json']['appointmentType'] == "PROXY_BAPTISM"
