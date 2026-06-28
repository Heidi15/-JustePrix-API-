# app/Storage/BidRepository.py
from sqlalchemy.orm import Session
from app.Models.Bid import Bid


class BidRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_by_round(self, round_id: str) -> list[Bid]:
        return self.db.query(Bid).filter(Bid.round_id == round_id).all()

    def find_by_player_and_round(self, player_id: str, round_id: str) -> Bid | None:
        return (
            self.db.query(Bid)
            .filter(Bid.player_id == player_id, Bid.round_id == round_id)
            .first()
        )

    def save(self, bid: Bid) -> Bid:
        self.db.add(bid)
        self.db.commit()
        self.db.refresh(bid)
        return bid

    def save_all(self, bids: list[Bid]) -> None:
        for bid in bids:
            self.db.add(bid)
        self.db.commit()
