from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True)
    location = Column(String, nullable=False)
    date_time = Column(DateTime, nullable=False)
    max_players = Column(Integer, nullable=False)
