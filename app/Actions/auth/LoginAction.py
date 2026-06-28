# app/Actions/auth/LoginAction.py
from app.core.security import create_access_token, verify_password
from app.DTOs.PlayerDTO import LoginDTO, TokenResponse
from app.Events.GameEvents import GameEvents, bus
from app.Storage.PlayerRepository import PlayerRepository


class LoginAction:
    def __init__(self, repo: PlayerRepository):
        self.repo = repo

    def execute(self, dto: LoginDTO) -> TokenResponse:
        player = self.repo.find_by_username(dto.username)
        if not player or not verify_password(dto.password, player.hashed_password):
            raise ValueError("Identifiants incorrects")

        token = create_access_token({"sub": player.id, "username": player.username})
        bus.emit(GameEvents.PLAYER_LOGGED_IN, player.username)
        return TokenResponse(access_token=token)
