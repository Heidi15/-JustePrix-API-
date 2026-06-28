# app/DTOs/BidDTO.py
from pydantic import BaseModel, field_validator


class PlaceBidDTO(BaseModel):
    amount: float

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v: float) -> float:
        if v <= 0:
            raise ValueError("L'enchère doit être supérieure à 0 €")
        return round(v, 2)


class BidResponse(BaseModel):
    id: str
    round_id: str
    player_id: str
    amount: float

    model_config = {"from_attributes": True}
