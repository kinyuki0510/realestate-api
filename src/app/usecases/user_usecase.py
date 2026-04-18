from fastapi import Depends

from ..repositories.user_repositories import UserRepository, get_user_repository
from ..schemas.user import UserCreate, UserResponse


class UserUsecase:
    def __init__(self, user_repository: UserRepository = Depends(get_user_repository)):
        self._user_repository = user_repository

    def get_user_by_id(self, user_id: int) -> UserResponse | None:
        user = self._user_repository.get_user_by_id(user_id)
        if user is None:
            return None
        return UserResponse.model_validate(user)

    def get_user_by_email(self, email: str) -> UserResponse | None:
        user = self._user_repository.get_user_by_email(email)
        if user is None:
            return None
        return UserResponse.model_validate(user)

    def create_user(self, data: UserCreate) -> UserResponse:
        user = self._user_repository.create_user(
            name=data.name,
            email=data.email,
            hashed_password=data.password,
        )
        return UserResponse.model_validate(user)


def get_user_usecase(user_repository: UserRepository = Depends(get_user_repository)):
    return UserUsecase(user_repository)
