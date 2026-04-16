SHELL := /bin/bash

init:
	@if [ ! -f app/pyproject.toml ]; then \
		uv init --project app; \
	fi
	uv add --project app --no-group test alembic sqlalchemy psycopg2-binary python-jose passlib pydantic-settings
	@if [ ! -d app/migration ]; then cd app && uv run alembic init migration; fi

test_init:
	uv add --project app --group test pytest pytest-asyncio httpx

test_run:
	cd app && uv run pytest ../tests

db_migrate:
	@[ -n "$(msg)" ] || { echo "Usage: make db_migrate msg=\"your message\""; exit 1; }
	cd app && uv run alembic revision --autogenerate -m "$(msg)"
	cd app && uv run alembic upgrade head

db_revision:
	@[ -n "$(msg)" ] || { echo "Usage: make db_revision msg=\"your message\""; exit 1; }
	cd app && uv run alembic revision -m "$(msg)"

db_upgrade:
	cd app && uv run alembic upgrade head

db_reload:
	@[ -n "$(env)" ] || { echo "Usage: make db_reload env=.env.poc"; exit 1; }
	set -a; source $(env); set +a; bash reload.sh
