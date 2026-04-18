from datetime import datetime, timedelta, timezone

from fastapi import Depends
from jose import jwt
from passlib.context import CryptContext

from ..config import Settings, get_settings
from ..exceptions import AuthError
from ..repositories.user_repositories import UserRepository, get_user_repository
from ..schemas.user import LoginRequest, TokenResponse, UserCreate, UserResponse

_crypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthUsecase:
    def __init__(self, user_repositories: UserRepository, settings: Settings):

        self._user_repositories = user_repositories
        self._settings = settings

    @staticmethod
    def _hash_password(plain: str) -> str:
        return _crypt_context.hash(plain)

    @staticmethod
    def _verify_password(plain: str, hashed: str) -> bool:
        return _crypt_context.verify(plain, hashed)

    def _create_token(self, user_id: int) -> str:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=self._settings.jwt_expire_minutes
        )
        return jwt.encode(
            {"sub": str(user_id), "exp": expire},
            self._settings.jwt_secret,
            algorithm=self._settings.jwt_algorithm,
        )

    def register(self, data: UserCreate) -> UserResponse:
        user = self._user_repositories.create_user(
            name=data.name,
            email=data.email,
            hashed_password=self._hash_password(data.password),
        )
        return UserResponse.model_validate(user)

    def login(self, data: LoginRequest) -> TokenResponse:
        user = self._user_repositories.get_user_by_email(data.email)
        if user is None or not self._verify_password(data.password, user.password):
            raise AuthError("Invalid email or password")
        return TokenResponse(access_token=self._create_token(user.id))


def get_auth_usecase(
    settings: Settings = Depends(get_settings),
    user_repository: UserRepository = Depends(get_user_repository),
) -> AuthUsecase:
    return AuthUsecase(user_repository, settings)
