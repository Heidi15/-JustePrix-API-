# app/Http/Controllers/auth_controller.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.Actions.auth.LoginAction import LoginAction
from app.Actions.auth.RegisterAction import RegisterAction
from app.core.database import get_db
from app.DTOs.PlayerDTO import PlayerResponse, RegisterDTO, TokenResponse
from app.Storage.PlayerRepository import PlayerRepository

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=PlayerResponse, status_code=201)
def register(dto: RegisterDTO, db: Session = Depends(get_db)):
    try:
        return RegisterAction(PlayerRepository(db)).execute(dto)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/login", response_model=TokenResponse)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    from app.DTOs.PlayerDTO import LoginDTO
    try:
        return LoginAction(PlayerRepository(db)).execute(
            LoginDTO(username=form.username, password=form.password)
        )
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
