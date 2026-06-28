# app/Actions/game/PlaceBidAction.py
import uuid
from app.DTOs.BidDTO import PlaceBidDTO, BidResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.Bid import Bid
from app.Models.Round import RoundStatus
from app.Storage.BidRepository import BidRepository
from app.Storage.RoundRepository import RoundRepository


class PlaceBidAction:
    """Un joueur place son enchère sur la manche en cours."""

    def __init__(self, bid_repo: BidRepository, round_repo: RoundRepository):
        self.bid_repo = bid_repo
        self.round_repo = round_repo

    def execute(self, dto: PlaceBidDTO, player_id: str, round_id: str) -> BidResponse:
        round_ = self.round_repo.find_by_id(round_id)
        if not round_:
            raise ValueError("Manche introuvable")
        if round_.status != RoundStatus.BIDDING:
            raise ValueError("Les enchères ne sont pas ouvertes pour cette manche")

        # Un joueur ne peut enchérir qu'une seule fois
        existing = self.bid_repo.find_by_player_and_round(player_id, round_id)
        if existing:
            raise ValueError("Vous avez déjà placé une enchère pour cette manche")

        bid = Bid(
            id=str(uuid.uuid4()),
            round_id=round_id,
            player_id=player_id,
            amount=dto.amount,
        )
        saved = self.bid_repo.save(bid)

        bus.emit(GameEvents.BID_PLACED, {
            "player_id": player_id,
            "round_id": round_id,
            "amount": float(dto.amount),
        })

        return BidResponse.model_validate(saved)
