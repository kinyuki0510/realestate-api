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


@pytest.fixture
def settings():
    return Settings("../.env.test")