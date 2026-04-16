from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/hello")
async def hello():
    return {"message": "Hello, World!"}

