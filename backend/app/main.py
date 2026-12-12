from fastapi import FastAPI, HTTPException
from typing import List
import json
import os
from contextlib import asynccontextmanager

from .client import TempleClient
from .models import Temple, Session, AppointmentType

# Global dependencies
TEMPLES_DB: List[Temple] = []
CLIENT: TempleClient | None = None

def load_temples():
    global TEMPLES_DB
    file_path = os.path.join(os.path.dirname(__file__), "..", "data", "temples.json")
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            data = json.load(f)
            # The bundled directory stores the temple organization ID as "id".
            TEMPLES_DB = [
                Temple(**{"orgId": str(item["id"]), **item}) for item in data
            ]

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    load_temples()
    # Initialize client with dummy cookie or environment variable
    # In a real app, we'd probably handle auth per-request or via a master session
    cookies = {"session_id": os.getenv("TEMPLE_SESSION_ID", "dummy_cookie")}
    global CLIENT
    CLIENT = TempleClient(session_cookies=cookies)
    try:
        yield
    finally:
        await CLIENT.close()
        CLIENT = None

app = FastAPI(lifespan=lifespan)

@app.get("/temples", response_model=List[Temple])
def list_temples():
    return TEMPLES_DB

@app.get("/availability", response_model=List[Session])
async def get_availability(
    templeId: int, 
    date: str, 
    appointmentType: AppointmentType = AppointmentType.PROXY_BAPTISM
):
    from datetime import date as d
    try:
        session_date = d.fromisoformat(date)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")
        
    if not CLIENT:
        raise HTTPException(status_code=503, detail="Client not initialized")
        
    try:
        sessions = await CLIENT.get_sessions(templeId, appointmentType, session_date)
        return sessions
    except Exception as e:
        # Log error in real app
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "ok"}
