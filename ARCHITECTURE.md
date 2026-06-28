juste-prix/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── security.py
│   │   └── redis.py
│   ├── Models/
│   │   ├── Player.py
│   │   ├── Item.py
│   │   ├── Round.py
│   │   └── Bid.py
│   ├── DTOs/
│   │   ├── PlayerDTO.py
│   │   ├── ItemDTO.py
│   │   ├── RoundDTO.py
│   │   └── BidDTO.py
│   ├── Actions/
│   │   ├── auth/
│   │   │   ├── RegisterAction.py
│   │   │   └── LoginAction.py
│   │   ├── item/
│   │   │   ├── CreateItemAction.py
│   │   │   └── FetchItemsAction.py
│   │   └── game/
│   │       ├── CreateRoundAction.py
│   │       ├── JoinRoundAction.py
│   │       ├── PlaceBidAction.py
│   │       └── ResolveRoundAction.py
│   ├── Http/
│   │   └── Controllers/
│   │       ├── auth_controller.py
│   │       ├── item_controller.py
│   │       ├── round_controller.py
│   │       └── leaderboard_controller.py
│   ├── WebSockets/
│   │   └── round_ws.py
│   ├── Events/
│   │   └── GameEvents.py
│   ├── Listeners/
│   │   └── LogListener.py
│   ├── Providers/
│   │   └── EventServiceProvider.py
│   └── Storage/
│       ├── PlayerRepository.py
│       ├── ItemRepository.py
│       ├── RoundRepository.py
│       └── BidRepository.py
├── devops/
│   ├── docker/
│   │   ├── Dockerfile
│   │   ├── Dockerfile.prod
│   │   └── nginx/
│   │       └── nginx.conf
│   └── scripts/
│       └── entrypoint.sh
├── migrations/
│   └── env.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_item.py
│   └── test_round.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── docker-compose.yml
├── docker-compose.prod.yml
├── .env.example
├── alembic.ini
├── requirements.txt
├── requirements.dev.txt
├── Makefile
└── README.md
