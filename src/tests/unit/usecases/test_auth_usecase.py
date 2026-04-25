from datetime import datetime, timezone
from unittest.mock import MagicMock

import pytest
from jose import jwt

from app.config import Settings
from app.exceptions import AuthError
from app.models import User
from app.usecases.auth_usecase import AuthUsecase


def _make_usecase(settings: Settings, user: User | None = None) -> AuthUsecase:
    mock_repo = MagicMock()
    mock_repo.get_user_by_email.return_value = user
    return AuthUsecase(mock_repo, settings)


def _make_user(password: str = "password123") -> User:
    user = MagicMock(spec=User)
    user.id = 1
    user.password = AuthUsecase._hash_password(password)
    return user


def test_login_user_not_found(settings: Settings):
    usecase = _make_usecase(settings, user=None)
    with pytest.raises(AuthError):
        usecase.login(MagicMock(email="a@example.com", password="pass"))


def test_login_wrong_password(settings: Settings):
    user = _make_user(password="correct")
    usecase = _make_usecase(settings, user=user)
    with pytest.raises(AuthError):
        usecase.login(MagicMock(email="a@example.com", password="wrong"))


def test_login_returns_token(settings: Settings):
    user = _make_user(password="password123")
    usecase = _make_usecase(settings, user=user)
    result = usecase.login(MagicMock(email="a@example.com", password="password123"))
    assert result.access_token


def test_login_token_contains_user_id(settings: Settings):
    user = _make_user()
    usecase = _make_usecase(settings, user=user)
    result = usecase.login(MagicMock(email="a@example.com", password="password123"))
    payload = jwt.decode(
        result.access_token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]
    )
    assert payload["sub"] == str(user.id)


def test_login_token_expire(settings: Settings):
    user = _make_user()
    usecase = _make_usecase(settings, user=user)
    before = datetime.now(timezone.utc)
    result = usecase.login(MagicMock(email="a@example.com", password="password123"))
    payload = jwt.decode(
        result.access_token, settings.jwt_secret, algorithms=[settings.jwt_algorithm]
    )
    expire = datetime.fromtimestamp(payload["exp"], tz=timezone.utc)
    expected = before.replace(second=0, microsecond=0)
    actual = expire.replace(second=0, microsecond=0)
    assert actual >= expected
    assert (expire - before).seconds <= settings.jwt_expire_minutes * 60
