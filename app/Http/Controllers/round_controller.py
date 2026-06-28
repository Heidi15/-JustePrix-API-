# app/Http/Controllers/round_controller.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.Actions.game.CreateRoundAction import CreateRoundAction
from app.Actions.game.JoinRoundAction import JoinRoundAction
from app.Actions.game.PlaceBidAction import PlaceBidAction
from app.Actions.game.ResolveRoundAction import ResolveRoundAction
from app.core.database import get_db
from app.core.security import decode_token
from app.DTOs.BidDTO import BidResponse, PlaceBidDTO
from app.DTOs.RoundDTO import CreateRoundDTO, RoundResponse, RoundResultResponse
from app.Storage.BidRepository import BidRepository
from app.Storage.ItemRepository import ItemRepository
from app.Storage.PlayerRepository import PlayerRepository
from app.Storage.RoundRepository import RoundRepository

router = APIRouter(prefix="/rounds", tags=["Rounds"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_player_id(token: str = Depends(oauth2)) -> str:
    try:
        return decode_token(token)["sub"]
    except (ValueError, KeyError):
        raise HTTPException(status_code=401, detail="Non authentifié")


@router.post("/", response_model=RoundResponse, status_code=201)
def create_round(
    dto: CreateRoundDTO | None = None,
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    try:
        return CreateRoundAction(RoundRepository(db), ItemRepository(db)).execute(dto)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/open", response_model=list[RoundResponse])
def list_open_rounds(
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    return [RoundResponse.model_validate(r)
            for r in RoundRepository(db).find_open()]


@router.post("/{round_id}/join", response_model=RoundResponse)
def join_round(
    round_id: str,
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    try:
        return JoinRoundAction(RoundRepository(db)).execute(round_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/{round_id}/bid", response_model=BidResponse)
def place_bid(
    round_id: str,
    dto: PlaceBidDTO,
    db: Session = Depends(get_db),
    player_id: str = Depends(get_player_id),
):
    try:
        return PlaceBidAction(BidRepository(db), RoundRepository(db)).execute(
            dto, player_id, round_id
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/{round_id}/resolve", response_model=RoundResultResponse)
def resolve_round(
    round_id: str,
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    try:
        return ResolveRoundAction(
            RoundRepository(db), BidRepository(db), PlayerRepository(db)
        ).execute(round_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/history", response_model=list[RoundResponse])
def round_history(
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    return [RoundResponse.model_validate(r)
            for r in RoundRepository(db).find_resolved()]
