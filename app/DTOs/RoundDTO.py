# app/DTOs/RoundDTO.py
from app.Models.Round import RoundStatus
from pydantic import BaseModel


class CreateRoundDTO(BaseModel):
    item_id: str


class RoundResponse(BaseModel):
    id: str
    item_id: str
    status: RoundStatus
    winner_id: str | None
    winning_bid: float | None

    model_config = {"from_attributes": True}


class RoundResultResponse(BaseModel):
    round_id: str
    item_name: str
    real_price: float         # révélé uniquement après résolution
    winning_bid: float | None
    winner_username: str | None
    bids: list["BidResultDTO"]


class BidResultDTO(BaseModel):
    username: str
    amount: float
    gap_percent: float | None
    is_winner: bool
    points_earned: int
