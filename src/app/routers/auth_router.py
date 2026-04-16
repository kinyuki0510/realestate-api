from fastapi import APIRouter, status

from ..schemas.user import LoginRequest, TokenResponse, UserCreate, UserResponse
from ..usecases import auth_usecase

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(data: UserCreate) -> UserResponse:
    return auth_usecase.register(data)


@router.post("/login")
async def login(data: LoginRequest) -> TokenResponse:
    return auth_usecase.login(data)
