import inspect
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.requests import Request
from fastapi.responses import JSONResponse

from . import config
from .clients import anthropic_client
from .repositories import session_manager
from .exceptions import AppError, AuthError, DuplicateEmailError
from .routers import user_router as user
from .routers import api
from .routers import auth_router as auth
from .routers import summary_router as summary

_SINGLETONS = [
    obj
    for module in [config, anthropic_client, session_manager]
    for _, obj in inspect.getmembers(module)
    if callable(obj) and hasattr(obj, "cache_info")
]

_STATUS_MAP: dict[type[AppError], int] = {
    DuplicateEmailError: 409,
    AuthError: 401,
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up...")
    for fn in _SINGLETONS:
        fn()
    yield
    print("Shutting down...")


app = FastAPI(lifespan=lifespan)


@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    status_code = _STATUS_MAP.get(type(exc), 400)
    return JSONResponse(status_code=status_code, content={"detail": str(exc)})


@app.exception_handler(Exception)
async def unknown_error_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


app.include_router(api.router, prefix="/api")
app.include_router(user.router, prefix="/api")
app.include_router(auth.router, prefix="/api/auth")
app.include_router(summary.router, prefix="/api")
