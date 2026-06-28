.PHONY: dev up down build prod test lint migrate shell clean

dev:         ; docker compose up --build
up:          ; docker compose up -d
down:        ; docker compose down
build:       ; docker compose -f docker-compose.prod.yml build
prod:        ; docker compose -f docker-compose.prod.yml up -d
test:        ; docker compose run --rm app pytest tests/ -v --cov=app
lint:        ; docker compose run --rm app ruff check app/ tests/
migrate:     ; docker compose run --rm app alembic upgrade head
migration:   ; docker compose run --rm app alembic revision --autogenerate -m "$(name)"
shell:       ; docker compose run --rm app bash
clean:       ; docker compose down -v --remove-orphans
