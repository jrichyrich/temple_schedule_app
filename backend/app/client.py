import logging
import httpx
from datetime import date, datetime
from typing import List, Optional, Dict, Any

from .models import Session, AppointmentType, Guest, Temple

logger = logging.getLogger(__name__)

class TempleClient:
    def __init__(self, session_cookies: Dict[str, str], base_url: str = "https://temple-scheduling.churchofjesuschrist.org"):
        self.base_url = base_url
        self.client = httpx.AsyncClient(
            base_url=self.base_url,
            cookies=session_cookies,
            headers={
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept": "application/json, text/plain, */*",
                "Content-Type": "application/json"
            },
            timeout=30.0
        )

    async def close(self):
        await self.client.aclose()

    async def get_temple_config(self, temple_id: int) -> Dict[str, Any]:
        """Fetch basic configuration for a temple."""
        # This endpoint is a guess based on traffic patterns, might need specific config endpoints
        # like /api/templeConfig/activeOnline/appointmentTypes/{id}
        response = await self.client.get(f"/api/templeConfig/activeOnline/appointmentTypes/{temple_id}")
        response.raise_for_status()
        return response.json()
    
    async def get_sessions(self, temple_id: int, appointment_type: AppointmentType, day: date) -> List[Session]:
        """
        Get sessions for a specific date. 
        Note: The API seems to require multiple steps or a specific daily endpoint.
        Based on traffic: POST /api/templeSchedule/getSessionInfo
        """
        payload = {
            "templeOrgId": temple_id,
            "appointmentType": appointment_type.value,
            "sessionYear": day.year,
            "sessionMonth": day.month,
            "sessionDay": day.day,
            "days": 1 # Requesting single day
        }
        
        response = await self.client.post("/api/templeSchedule/getSessionInfo", json=payload)
        response.raise_for_status()
        data = response.json()
        
        sessions = []
        # Parse response logic here - logic depends on actual response structure
        # Assuming a list of session objects under a key or root list
        session_list = data if isinstance(data, list) else data.get("sessionInfo", [])
        
        for item in session_list:
            # Logic to parse whatever the API returns into our Session model
            # This is speculative until we see real response data, but following the model
            sessions.append(Session(
                sessionId=str(item.get("sessionId", "unknown")),
                templeOrgId=str(temple_id),
                appointmentType=appointment_type,
                sessionDate=day,
                startTime=datetime.fromisoformat(item.get("startTime")) if item.get("startTime") else datetime.combine(day, datetime.min.time()),
                remainingSeats=item.get("availableSeats", 0)
            ))
            
        return sessions

    async def hold_visit(self, session_id: str, guests: List[Guest]) -> Dict[str, Any]:
        """Hold a spot for a session."""
        # /api/appointmentTimeHold/setHold
        
        guest_list = []
        for g in guests:
            guest_map = {
                "name": g.name,
                "gender": g.gender,
                # "memberId": ... if available
            }
            guest_list.append(guest_map)
            
        payload = {
            "sessionId": session_id,
            "guests": guest_list
        }
        
        response = await self.client.post("/api/appointmentTimeHold/setHold", json=payload)
        response.raise_for_status()
        return response.json()
