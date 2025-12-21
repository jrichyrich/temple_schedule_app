from datetime import date, datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, ConfigDict

class AppointmentType(str, Enum):
    PROXY_BAPTISM = "PROXY_BAPTISM"
    PROXY_INITIATORY = "PROXY_INITIATORY"
    PROXY_ENDOWMENT = "PROXY_ENDOWMENT"
    PROXY_SEALING = "PROXY_SEALING"
    LIVING_INITIATORY = "LIVING_INITIATORY"
    LIVING_ENDOWMENT = "LIVING_ENDOWMENT"
    LIVING_SEALING = "LIVING_SEALING"
    # Add others as discovered

class Temple(BaseModel):
    id: int
    orgId: str
    name: str
    
    model_config = ConfigDict(from_attributes=True)

class Session(BaseModel):
    sessionId: str
    templeOrgId: str
    appointmentType: AppointmentType
    sessionDate: date
    startTime: datetime
    endTime: Optional[datetime] = None
    remainingSeats: int
    
class Guest(BaseModel):
    guestId: Optional[str] = None
    name: str
    gender: str  # MALE, FEMALE
    
class ReservationRequest(BaseModel):
    sessionId: str
    guests: List[Guest]
