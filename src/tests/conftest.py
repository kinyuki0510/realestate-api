import os
import subprocess

import pytest
from dotenv import dotenv_values

# app import前に環境変数をテスト用に差し替える
_test_env = dotenv_values(".env.test")
os.environ.update(_test_env)

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def migrate():
    subprocess.run(["uv", "run", "alembic", "downgrade", "base"], cwd="app", check=True)
    subprocess.run(["uv", "run", "alembic", "upgrade", "head"], cwd="app", check=True)
    yield
    subprocess.run(["uv", "run", "alembic", "downgrade", "base"], cwd="app", check=True)


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
