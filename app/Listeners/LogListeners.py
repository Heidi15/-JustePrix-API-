# app/Listeners/LogListener.py
import logging
from app.Events.GameEvents import GameEvents, bus

logger = logging.getLogger("justeprix")


class LogListener:
    @staticmethod
    def register() -> None:
        bus.on(GameEvents.PLAYER_REGISTERED, lambda p: logger.info(f"[Event] Joueur inscrit : {p}"))
        bus.on(GameEvents.PLAYER_LOGGED_IN,  lambda p: logger.info(f"[Event] Connexion : {p}"))
        bus.on(GameEvents.ITEM_CREATED,      lambda i: logger.info(f"[Event] Article créé : {i}"))
        bus.on(GameEvents.ROUND_CREATED,     lambda r: logger.info(f"[Event] Manche créée : {r}"))
        bus.on(GameEvents.ROUND_STARTED,     lambda r: logger.info(f"[Event] Manche démarrée : {r}"))
        bus.on(GameEvents.BID_PLACED,        lambda b: logger.info(f"[Event] Enchère placée : {b}"))
        bus.on(GameEvents.ROUND_RESOLVED,    lambda r: logger.info(f"[Event] Manche résolue : {r}"))
