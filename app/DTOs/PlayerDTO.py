# app/DTOs/PlayerDTO.py
from pydantic import BaseModel, EmailStr


class RegisterDTO(BaseModel):
    username: str
    email: EmailStr
    password: str


class LoginDTO(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class PlayerResponse(BaseModel):
    id: str
    username: str
    total_points: int
    rounds_played: int
    rounds_won: int
    best_streak: int
    current_streak: int

    model_config = {"from_attributes": True}


class LeaderboardEntry(BaseModel):
    rank: int
    username: str
    total_points: int
    rounds_won: int
    best_streak: int
