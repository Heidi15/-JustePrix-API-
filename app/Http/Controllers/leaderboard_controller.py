# app/Http/Controllers/leaderboard_controller.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.DTOs.PlayerDTO import LeaderboardEntry
from app.Storage.PlayerRepository import PlayerRepository

router = APIRouter(prefix="/leaderboard", tags=["Leaderboard"])


@router.get("/", response_model=list[LeaderboardEntry])
def get_leaderboard(limit: int = 10, db: Session = Depends(get_db)):
    players = PlayerRepository(db).find_top(limit)
    return [
        LeaderboardEntry(
            rank=i + 1,
            username=p.username,
            total_points=p.total_points,
            rounds_won=p.rounds_won,
            best_streak=p.best_streak,
        )
        for i, p in enumerate(players)
    ]
