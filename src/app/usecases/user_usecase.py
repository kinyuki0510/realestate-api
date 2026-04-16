from ..repositories import user_repositories
from ..schemas.user import UserCreate, UserResponse


def get_user_by_id(user_id: int) -> UserResponse | None:
    user = user_repositories.get_user_by_id(user_id)
    if user is None:
        return None
    return UserResponse.model_validate(user)


def get_user_by_email(email: str) -> UserResponse | None:
    user = user_repositories.get_user_by_email(email)
    if user is None:
        return None
    return UserResponse.model_validate(user)


def create_user(data: UserCreate) -> UserResponse:
    user = user_repositories.create_user(
        name=data.name,
        email=data.email,
        password=data.password,
    )
    return UserResponse.model_validate(user)
