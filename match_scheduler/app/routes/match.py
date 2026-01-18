from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.match import Match
from app.models.match_player import MatchPlayer
from app.schemas.match import MatchCreate

router = APIRouter(prefix="/matches")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_match(match: MatchCreate, db: Session = Depends(get_db)):
    new_match = Match(**match.dict())
    db.add(new_match)
    db.commit()
    db.refresh(new_match)
    return new_match
