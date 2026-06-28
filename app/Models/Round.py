# app/Models/Round.py
from datetime import datetime, timezone
from enum import Enum as PyEnum
from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class RoundStatus(str, PyEnum):
    WAITING  = "waiting"   # En attente de joueurs
    BIDDING  = "bidding"   # Phase d'enchères en cours
    RESOLVED = "resolved"  # Résolu — prix révélé


class Round(Base):
    __tablename__ = "rounds"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    item_id: Mapped[str] = mapped_column(String, ForeignKey("items.id"))
    status: Mapped[RoundStatus] = mapped_column(
        Enum(RoundStatus), default=RoundStatus.WAITING
    )
    winner_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("players.id"), nullable=True
    )
    winning_bid: Mapped[float | None] = mapped_column(nullable=True)

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    resolved_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )

    item: Mapped["Item"] = relationship("Item")
    winner: Mapped["Player"] = relationship("Player", foreign_keys=[winner_id])
    bids: Mapped[list["Bid"]] = relationship("Bid", back_populates="round")
