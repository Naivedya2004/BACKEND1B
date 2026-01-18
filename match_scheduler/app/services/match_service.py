from sqlalchemy.orm import Session
from app.models.match_player import MatchPlayer

def join_match(db: Session, match_id: int, player_id: int, max_players: int):
    existing = db.query(MatchPlayer).filter_by(
        match_id=match_id,
        player_id=player_id
    ).first()

    if existing:
        raise Exception("Player already joined")

    count = db.query(MatchPlayer).filter_by(match_id=match_id).count()

    if count >= max_players:
        raise Exception("Match full")

    entry = MatchPlayer(match_id=match_id, player_id=player_id)
    db.add(entry)
    db.commit()
