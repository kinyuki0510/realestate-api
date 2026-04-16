import os
from datetime import datetime, timedelta, timezone

from jose import jwt
from passlib.context import CryptContext

from ..exceptions import AuthError
from ..repositories import user_repositories
from ..schemas.user import LoginRequest, TokenResponse, UserCreate, UserResponse

_crypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

_SECRET = os.environ["JWT_SECRET"]
_ALGORITHM = os.environ.get("JWT_ALGORITHM", "HS256")
_EXPIRE_MINUTES = int(os.environ.get("JWT_EXPIRE_MINUTES", "60"))


def _hash_password(plain: str) -> str:
    return _crypt_context.hash(plain)


def _verify_password(plain: str, hashed: str) -> bool:
    return _crypt_context.verify(plain, hashed)


def _create_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=_EXPIRE_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": expire}, _SECRET, algorithm=_ALGORITHM)


def register(data: UserCreate) -> UserResponse:
    user = user_repositories.create_user(
        name=data.name,
        email=data.email,
        hashed_password=_hash_password(data.password),
    )
    return UserResponse.model_validate(user)


def login(data: LoginRequest) -> TokenResponse:
    user = user_repositories.get_user_by_email(data.email)
    if user is None or not _verify_password(data.password, user.password):
        raise AuthError("Invalid email or password")
    return TokenResponse(access_token=_create_token(user.id))
