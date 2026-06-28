# 💰 JustePrix API

Jeu du Juste Prix multijoueur — FastAPI + PostgreSQL + WebSocket.

## Règle du jeu

- Un article est affiché **sans son prix**
- Chaque joueur propose **une enchère**
- Gagnant = **plus proche sans dépasser** le vrai prix
- Si tout le monde dépasse → le plus proche gagne quand même
- Points : 🥇 Victoire (+100) | 🎯 < 5% d'écart (+50) | ✅ Participation (+10)

## Flux de jeu


## Démarrage

```bash
cp .env.example .env
make dev
# → http://localhost:8000/docs

---

## Architecture

```mermaid
flowchart TD
    Client -->|REST JWT| Controller
    Client -->|WebSocket| WS[round_ws\ntemps réel]
    Controller --> Action
    Action --> Storage[(PostgreSQL\nItems·Rounds·Bids)]
    Action --> Winner[Algorithme\nJuste Prix]
    Winner -->|Plus proche\nsans dépasser| Result[Gagnant + Points]
    Action --> Bus[EventBus]
    Bus --> Listener[LogListener]
