# app/Models/Bid.py
from datetime import datetime, timezone
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class Bid(Base):
    __tablename__ = "bids"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    round_id: Mapped[str] = mapped_column(String, ForeignKey("rounds.id"))
    player_id: Mapped[str] = mapped_column(String, ForeignKey("players.id"))

    amount: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    # Écart avec le vrai prix en % (calculé après résolution)
    gap_percent: Mapped[float | None] = mapped_column(nullable=True)
    is_winner: Mapped[bool] = mapped_column(Boolean, default=False)
    points_earned: Mapped[int] = mapped_column(Integer, default=0)

    placed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )

    round: Mapped["Round"] = relationship("Round", back_populates="bids")
    player: Mapped["Player"] = relationship("Player", back_populates="bids")
