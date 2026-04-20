SHELL := /bin/bash

init:
	@if [ ! -f app/pyproject.toml ]; then \
		uv init --project app; \
	fi
	uv add --project app --no-group test alembic sqlalchemy psycopg2-binary python-jose passlib pydantic-settings anthropic
	@if [ ! -d app/migration ]; then cd app && uv run alembic init migration; fi

run:
	@[ -n "$(env)" ] || { echo "Usage: make run env=.env.poc"; exit 1; }
	set -a; source $(env); set +a; cd app && uv run uvicorn app.main:app --reload

test_init:
	uv add --project app --group test pytest pytest-asyncio httpx

test_run:
	cd app && uv run pytest ../tests; code=$$?; [ $$code -eq 5 ] && exit 0 || exit $$code

lint:
	uv run --project app --with ruff ruff check app tests $(if $(fix),--fix,)

format:
	uv run --project app --with ruff ruff format $(if $(file),$(file),app tests)

typecheck:
	uv run --project app --with mypy mypy app tests --explicit-package-bases --ignore-missing-imports
	#uv run --project app --with mypy mypy app tests --explicit-package-bases

check: lint format typecheck

db_migrate:
	@[ -n "$(msg)" ] || { echo "Usage: make db_migrate msg=\"your message\""; exit 1; }
	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic revision --autogenerate -m "$(msg)"
	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic upgrade head

db_revision:
	@[ -n "$(msg)" ] || { echo "Usage: make db_revision msg=\"your message\""; exit 1; }
	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic revision -m "$(msg)"

db_upgrade:
	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic upgrade head

db_stamp:
	@[ -n "$(rev)" ] || { echo "Usage: make db_stamp rev=<revision>"; exit 1; }
	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic stamp $(rev)

db_reload:
	@[ -n "$(env)" ] || { echo "Usage: make db_reload env=.env.poc"; exit 1; }
	set -a; source $(env); set +a; bash reload.sh

db_backup:
	@[ -n "$(env)" ] || { echo "Usage: make db_backup env=.env.poc"; exit 1; }
	set -a; source $(env); set +a; \
	docker compose exec db pg_dump --clean --if-exists -U $$POSTGRES_USER $$POSTGRES_DB > backup_$(shell date +%Y%m%d_%H%M%S).sql
	@echo "Backup saved."

db_restore:
	@[ -n "$(env)" ] || { echo "Usage: make db_restore env=.env.poc file=backup_xxx.sql"; exit 1; }
	@[ -n "$(file)" ] || { echo "Usage: make db_restore env=.env.poc file=backup_xxx.sql"; exit 1; }
	set -a; source $(env); set +a; \
	docker compose exec -T db psql -U $$POSTGRES_USER $$POSTGRES_DB < $(file)

# db_squash: 本番初回リリース直前に1回だけ使用。それ以降は封印。
# db_squash:
# 	@[ -n "$(msg)" ] || { echo "Usage: make db_squash msg=\"initial\" env=.env.poc"; exit 1; }
# 	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic downgrade base
# 	find app/migration/versions -name "*.py" -not -name "__init__.py" -delete
# 	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic revision --autogenerate -m "$(msg)"
# 	set -a; source $(or $(env),.env.poc); set +a; cd app && uv run alembic upgrade head
