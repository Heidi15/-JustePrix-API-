#!/bin/bash
set -e
echo "⏳ Attente PostgreSQL..."
until python -c "import psycopg2, os; psycopg2.connect(os.environ['DATABASE_URL'])" 2>/dev/null; do sleep 1; done
echo "✅ Migrations..."
alembic upgrade head
echo "💰 Démarrage JustePrix..."
exec "$@"
