from fastapi import APIRouter, Depends, HTTPException

from ..dependencies.auth import get_current_user
from ..schemas.user import UserResponse
from ..usecases.user_usecase import UserUsecase, get_user_usecase

router = APIRouter()


@router.get("/users/{user_id}")
async def get_user(
    user_id: int,
    current_user: UserResponse = Depends(get_current_user),
    user_usecase: UserUsecase = Depends(get_user_usecase),
) -> UserResponse:
    user = user_usecase.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/users")
async def get_user_by_email(
    email: str,
    current_user: UserResponse = Depends(get_current_user),
    user_usecase: UserUsecase = Depends(get_user_usecase),
) -> UserResponse:
    user = user_usecase.get_user_by_email(email)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user
