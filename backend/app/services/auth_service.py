from app.core.security import hash_password
from app.models.user import User


async def register_user(user: User):
    user.password = hash_password(user.password)

    return {
        "message": "User registered successfully",
        "user": {
            "name": user.name,
            "email": user.email,
        },
    }