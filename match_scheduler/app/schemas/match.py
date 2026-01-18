from pydantic import BaseModel
from datetime import datetime

class MatchCreate(BaseModel):
    location: str
    date_time: datetime
    max_players: int
