from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.db.database import database
from app.models.user import User


async def register_user(user: User):
    existing_user = await database.users.find_one({"email": user.email})

    if existing_user:
        return {"message": "Email already registered"}

    user.password = hash_password(user.password)

    await database.users.insert_one(user.model_dump())

    return {
        "message": "User registered successfully",
        "user": {
            "name": user.name,
            "email": user.email,
        },
    }


async def login_user(email: str, password: str):
    user = await database.users.find_one({"email": email})

    if not user:
        return {"message": "Invalid email or password"}

    if not verify_password(password, user["password"]):
        return {"message": "Invalid email or password"}

    token = create_access_token({"sub": user["email"]})

    return {
        "access_token": token,
        "token_type": "bearer",
    }