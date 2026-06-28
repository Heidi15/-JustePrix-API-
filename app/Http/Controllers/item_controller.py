# app/Http/Controllers/item_controller.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.Actions.item.CreateItemAction import CreateItemAction
from app.Actions.item.FetchItemsAction import FetchItemsAction
from app.core.database import get_db
from app.core.security import decode_token
from app.DTOs.ItemDTO import CreateItemDTO, ItemAdminResponse, ItemPublicResponse
from app.Storage.ItemRepository import ItemRepository

router = APIRouter(prefix="/items", tags=["Items"])
oauth2 = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_player_id(token: str = Depends(oauth2)) -> str:
    try:
        return decode_token(token)["sub"]
    except (ValueError, KeyError):
        raise HTTPException(status_code=401, detail="Non authentifié")


@router.post("/", response_model=ItemAdminResponse, status_code=201)
def add_item(
    dto: CreateItemDTO,
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    try:
        return CreateItemAction(ItemRepository(db)).execute(dto)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[ItemPublicResponse])
def list_items(
    category: str | None = None,
    db: Session = Depends(get_db),
    _: str = Depends(get_player_id),
):
    return FetchItemsAction(ItemRepository(db)).execute(category)
