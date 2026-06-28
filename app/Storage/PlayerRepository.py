# app/Storage/PlayerRepository.py
from sqlalchemy.orm import Session
from app.Models.Player import Player


class PlayerRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_by_id(self, player_id: str) -> Player | None:
        return self.db.query(Player).filter(Player.id == player_id).first()

    def find_by_username(self, username: str) -> Player | None:
        return self.db.query(Player).filter(Player.username == username).first()

    def find_by_email(self, email: str) -> Player | None:
        return self.db.query(Player).filter(Player.email == email).first()

    def find_top(self, limit: int = 10) -> list[Player]:
        return (
            self.db.query(Player)
            .order_by(Player.total_points.desc())
            .limit(limit)
            .all()
        )

    def save(self, player: Player) -> Player:
        self.db.add(player)
        self.db.commit()
        self.db.refresh(player)
        return player
