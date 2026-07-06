from fastapi import APIRouter

from app.models.user import User
from app.schemas.auth import UserLogin
from app.services.auth_service import login_user, register_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
async def register(user: User):
    return await register_user(user)
@router.post("/login")
async def login(user: UserLogin):
    return await login_user(user.email, user.password)