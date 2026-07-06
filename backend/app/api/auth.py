from fastapi import APIRouter

from app.models.user import User
from app.services.auth_service import register_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
async def register(user: User):
    return await register_user(user)