from fastapi import APIRouter, Depends, status

from ..schemas.user import LoginRequest, TokenResponse, UserCreate, UserResponse
from ..usecases.auth_usecase import AuthUsecase, get_auth_usecase

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(
    data: UserCreate, auth_usecase: AuthUsecase = Depends(get_auth_usecase)
) -> UserResponse:
    return auth_usecase.register(data)


@router.post("/login")
async def login(
    data: LoginRequest, auth_usecase: AuthUsecase = Depends(get_auth_usecase)
) -> TokenResponse:
    return auth_usecase.login(data)
