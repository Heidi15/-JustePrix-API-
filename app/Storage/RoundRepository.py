# app/Storage/RoundRepository.py
from sqlalchemy.orm import Session
from app.Models.Round import Round, RoundStatus


class RoundRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_by_id(self, round_id: str) -> Round | None:
        return self.db.query(Round).filter(Round.id == round_id).first()

    def find_open(self) -> list[Round]:
        return (
            self.db.query(Round)
            .filter(Round.status.in_([RoundStatus.WAITING, RoundStatus.BIDDING]))
            .all()
        )

    def find_resolved(self, limit: int = 20) -> list[Round]:
        return (
            self.db.query(Round)
            .filter(Round.status == RoundStatus.RESOLVED)
            .order_by(Round.resolved_at.desc())
            .limit(limit)
            .all()
        )

    def save(self, round_: Round) -> Round:
        self.db.add(round_)
        self.db.commit()
        self.db.refresh(round_)
        return round_
