# app/main.py
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket

from app.core.config import settings
from app.Http.Controllers import (
    auth_controller,
    item_controller,
    leaderboard_controller,
    round_controller,
)
from app.Providers.EventServiceProvider import EventServiceProvider
from app.WebSockets.round_ws import round_ws_endpoint

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(name)s - %(message)s",
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    EventServiceProvider.boot()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Jeu du Juste Prix multijoueur — enchères en temps réel",
    lifespan=lifespan,
)

app.include_router(auth_controller.router)
app.include_router(item_controller.router)
app.include_router(round_controller.router)
app.include_router(leaderboard_controller.router)


@app.websocket("/ws/round/{round_id}")
async def websocket_round(round_id: str, ws: WebSocket):
    await round_ws_endpoint(round_id, ws)


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok", "version": settings.APP_VERSION}
