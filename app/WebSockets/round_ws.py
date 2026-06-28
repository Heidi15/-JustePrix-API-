# app/WebSockets/round_ws.py
"""
WebSocket pour recevoir en temps réel :
- Confirmation de placement d'enchère
- Révélation du prix et du gagnant
"""
import json
from fastapi import WebSocket, WebSocketDisconnect


class RoundConnectionManager:
    def __init__(self):
        self.rounds: dict[str, list[WebSocket]] = {}

    async def connect(self, round_id: str, ws: WebSocket) -> None:
        await ws.accept()
        self.rounds.setdefault(round_id, []).append(ws)

    def disconnect(self, round_id: str, ws: WebSocket) -> None:
        connections = self.rounds.get(round_id, [])
        if ws in connections:
            connections.remove(ws)

    async def broadcast(self, round_id: str, message: dict) -> None:
        for ws in list(self.rounds.get(round_id, [])):
            try:
                await ws.send_text(json.dumps(message))
            except Exception:
                pass

    async def broadcast_bid(self, round_id: str, username: str) -> None:
        await self.broadcast(round_id, {
            "event": "bid_placed",
            "message": f"{username} a placé une enchère !",
        })

    async def broadcast_result(self, round_id: str, result: dict) -> None:
        await self.broadcast(round_id, {
            "event": "round_resolved",
            "data": result,
        })


manager = RoundConnectionManager()


async def round_ws_endpoint(round_id: str, ws: WebSocket):
    await manager.connect(round_id, ws)
    await manager.broadcast(round_id, {
        "event": "player_connected",
        "round_id": round_id,
    })
    try:
        while True:
            await ws.receive_text()  # garder la connexion ouverte
    except WebSocketDisconnect:
        manager.disconnect(round_id, ws)
