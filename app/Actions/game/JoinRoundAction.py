# app/Actions/game/JoinRoundAction.py
from datetime import datetime, timezone
from app.DTOs.RoundDTO import RoundResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.Round import RoundStatus
from app.Storage.RoundRepository import RoundRepository


class JoinRoundAction:
    """Rejoindre une manche en attente — démarre la phase d'enchères."""

    def __init__(self, repo: RoundRepository):
        self.repo = repo

    def execute(self, round_id: str) -> RoundResponse:
        round_ = self.repo.find_by_id(round_id)
        if not round_:
            raise ValueError("Manche introuvable")
        if round_.status == RoundStatus.RESOLVED:
            raise ValueError("Cette manche est déjà terminée")

        # Passer en phase d'enchères si encore en attente
        if round_.status == RoundStatus.WAITING:
            round_.status = RoundStatus.BIDDING
            round_.started_at = datetime.now(timezone.utc)
            self.repo.save(round_)
            bus.emit(GameEvents.ROUND_STARTED, round_.id)

        return RoundResponse.model_validate(round_)
