# app/Actions/game/CreateRoundAction.py
import uuid
from app.DTOs.RoundDTO import CreateRoundDTO, RoundResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.Round import Round
from app.Storage.ItemRepository import ItemRepository
from app.Storage.RoundRepository import RoundRepository


class CreateRoundAction:
    def __init__(self, round_repo: RoundRepository, item_repo: ItemRepository):
        self.round_repo = round_repo
        self.item_repo = item_repo

    def execute(self, dto: CreateRoundDTO | None = None) -> RoundResponse:
        # Si aucun item fourni → article aléatoire
        if dto and dto.item_id:
            item = self.item_repo.find_by_id(dto.item_id)
        else:
            item = self.item_repo.find_random()

        if not item:
            raise ValueError("Aucun article disponible")

        round_ = Round(
            id=str(uuid.uuid4()),
            item_id=item.id,
        )
        saved = self.round_repo.save(round_)
        bus.emit(GameEvents.ROUND_CREATED, saved.id)
        return RoundResponse.model_validate(saved)
