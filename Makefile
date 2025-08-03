# Database commands
init-db:
	uv run alembic init migrations

create-migration:
	uv run alembic revision --autogenerate -m "$(message)"

migrate:
	uv run alembic upgrade head

rollback:
	uv run alembic downgrade -1

# Development commands
install:
	uv sync

test:
	uv run pytest

lint:
	uv run ruff check

format:
	uv run ruff format
	uv run ruff check --fix

dev:
	uv run uvicorn app.main:app --reload

# Database management
db-reset:
	rm -f dev.db
	uv run alembic upgrade head