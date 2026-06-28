# app/Actions/auth/RegisterAction.py
import uuid
from app.core.security import hash_password
from app.DTOs.PlayerDTO import RegisterDTO, PlayerResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.Player import Player
from app.Storage.PlayerRepository import PlayerRepository


class RegisterAction:
    def __init__(self, repo: PlayerRepository):
        self.repo = repo

    def execute(self, dto: RegisterDTO) -> PlayerResponse:
        if self.repo.find_by_username(dto.username):
            raise ValueError("Ce pseudo est déjà pris")
        if self.repo.find_by_email(dto.email):
            raise ValueError("Cet email est déjà utilisé")

        player = Player(
            id=str(uuid.uuid4()),
            username=dto.username,
            email=dto.email,
            hashed_password=hash_password(dto.password),
        )
        saved = self.repo.save(player)
        bus.emit(GameEvents.PLAYER_REGISTERED, saved.username)
        return PlayerResponse.model_validate(saved)
