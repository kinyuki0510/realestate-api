import os
import subprocess

import pytest
from dotenv import dotenv_values

from app.config import Settings

# app import前に環境変数をテスト用に差し替える
_values = dotenv_values("../.env.test")
_test_env: dict[str, str] = {}
for k, v in _values.items():
    if v is not None:
        _test_env[k] = v
        
os.environ.update(_test_env)

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402
from app.repositories.session_manager import get_session_manager  # noqa: E402
from sqlalchemy import text  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def migrate():
    subprocess.run(["uv", "run", "alembic", "downgrade", "base"], cwd=".", check=True)
    subprocess.run(["uv", "run", "alembic", "upgrade", "head"], cwd=".", check=True)
    yield
    subprocess.run(["uv", "run", "alembic", "downgrade", "base"], cwd=".", check=True)


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture(autouse=True)
def cleanup_db():
    yield
    with get_session_manager().get_session() as session:
        session.execute(text("TRUNCATE TABLE users RESTART IDENTITY CASCADE"))


@pytest.fixture
def settings():
    return Settings()