# app/Actions/game/ResolveRoundAction.py
"""
Résolution d'une manche — cœur du jeu Juste Prix.

Règle du juste prix :
  - Gagnant = enchère la plus proche du vrai prix SANS le dépasser
  - Si toutes les enchères dépassent → gagnant = plus proche quand même
  - En cas d'égalité → premier à avoir enchéri
"""
from datetime import datetime, timezone

from app.DTOs.RoundDTO import BidResultDTO, RoundResultResponse
from app.Events.GameEvents import GameEvents, bus
from app.Models.Bid import Bid
from app.Models.Round import RoundStatus
from app.Storage.BidRepository import BidRepository
from app.Storage.PlayerRepository import PlayerRepository
from app.Storage.RoundRepository import RoundRepository
from app.core.config import settings


def _gap_percent(bid_amount: float, real_price: float) -> float:
    """Écart en % entre l'enchère et le vrai prix."""
    return abs(bid_amount - real_price) / real_price * 100


def _find_winner(bids: list[Bid], real_price: float) -> Bid | None:
    if not bids:
        return None

    # 1. Enchères ≤ prix réel (sans dépasser)
    valid = [b for b in bids if float(b.amount) <= real_price]

    if valid:
        # Plus proche sans dépasser (plus grand ≤ prix)
        return max(valid, key=lambda b: float(b.amount))

    # 2. Toutes les enchères dépassent → plus proche quand même
    return min(bids, key=lambda b: abs(float(b.amount) - real_price))


def _compute_points(bid: Bid, is_winner: bool, real_price: float) -> int:
    if is_winner:
        return settings.POINTS_WIN
    gap = _gap_percent(float(bid.amount), real_price)
    if gap <= 5:
        return settings.POINTS_CLOSE
    return settings.POINTS_PARTICIPATE


class ResolveRoundAction:
    def __init__(
        self,
        round_repo: RoundRepository,
        bid_repo: BidRepository,
        player_repo: PlayerRepository,
    ):
        self.round_repo = round_repo
        self.bid_repo = bid_repo
        self.player_repo = player_repo

    def execute(self, round_id: str) -> RoundResultResponse:
        round_ = self.round_repo.find_by_id(round_id)
        if not round_:
            raise ValueError("Manche introuvable")
        if round_.status == RoundStatus.RESOLVED:
            raise ValueError("Cette manche est déjà résolue")
        if round_.status == RoundStatus.WAITING:
            raise ValueError("La manche n'a pas encore démarré")

        bids = self.bid_repo.find_by_round(round_id)
        real_price = float(round_.item.real_price)

        winner_bid = _find_winner(bids, real_price)

        results: list[BidResultDTO] = []

        for bid in bids:
            is_winner = winner_bid is not None and bid.id == winner_bid.id
            gap = _gap_percent(float(bid.amount), real_price)
            points = _compute_points(bid, is_winner, real_price)

            bid.gap_percent = gap
            bid.is_winner = is_winner
            bid.points_earned = points

            # Mise à jour des stats du joueur
            player = self.player_repo.find_by_id(bid.player_id)
            if player:
                player.total_points += points
                player.rounds_played += 1
                if is_winner:
                    player.rounds_won += 1
                    player.current_streak += 1
                    if player.current_streak > player.best_streak:
                        player.best_streak = player.current_streak
                else:
                    player.current_streak = 0
                self.player_repo.save(player)

                results.append(BidResultDTO(
                    username=player.username,
                    amount=float(bid.amount),
                    gap_percent=round(gap, 2),
                    is_winner=is_winner,
                    points_earned=points,
                ))

        self.bid_repo.save_all(bids)

        # Finaliser la manche
        round_.status = RoundStatus.RESOLVED
        round_.resolved_at = datetime.now(timezone.utc)
        round_.winner_id = winner_bid.player_id if winner_bid else None
        round_.winning_bid = float(winner_bid.amount) if winner_bid else None
        self.round_repo.save(round_)

        bus.emit(GameEvents.ROUND_RESOLVED, {
            "round_id": round_id,
            "real_price": real_price,
            "winner_id": round_.winner_id,
        })

        return RoundResultResponse(
            round_id=round_id,
            item_name=round_.item.name,
            real_price=real_price,
            winning_bid=round_.winning_bid,
            winner_username=round_.winner.username if round_.winner else None,
            bids=sorted(results, key=lambda b: b.gap_percent or 999),
        )
