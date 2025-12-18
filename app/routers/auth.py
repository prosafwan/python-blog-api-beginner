from fastapi import APIRouter
from app.schemas.auth import UserLogin
from app.core.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from app.models.user import User
from sqlalchemy import select
# from app.utils.auth import create_access_token
from app.services.auth_service import AuthService
from app.schemas.common import APIResponse
from app.schemas.auth import LoginResponse, UserSingup
from app.schemas.user import UserResponse
from app.core.dependencies import get_current_user
from fastapi import Form



router = router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/token")
async def login_token(
    username: str = Form(...),
    password: str = Form(...),
    db: AsyncSession = Depends(get_db),
):
    service = AuthService(db)
    token = await service.login(username, password)

    print("token",token["access_token"])
    # Return exactly what Swagger expects
    return {
        "access_token": token["access_token"],  # from your LoginResponse
        "token_type": "bearer"
    }

@router.post("/login", response_model=APIResponse[LoginResponse])  
async def login(user:UserLogin, db: AsyncSession = Depends(get_db)):
    service = AuthService(db)
    token = await service.login(user.username, user.password)
    return APIResponse(
        status="success",
        message="User login successfully",
        code=200,
        items=[token]
    )

    # print("user",user)
    # result = await db.execute(select(User).where(User.username == user.username))
    # db_user = result.scalar_one_or_none()
    # token = create_access_token({"user_id": db_user.id})
    # # db_user = await db.execute(
    # #     "SELECT * FROM users WHERE"
    # # )
    # return {
    #     "access_token": token,
    #     "token_type": "bearer",
    #     "user" : {
    #         "id": db_user.id,
    #         "username": db_user.username,
    #         "email": db_user.email,
    #     }
    # }

@router.post("/register", response_model=APIResponse[LoginResponse])
async def register(user:UserSingup, db: AsyncSession = Depends(get_db)):
    service = AuthService(db)
    user = await service.register_user(user)
    return APIResponse(
        status="success",
        message="User registered successfully",
        code=201,
        items=[user],
    )


@router.post("/logout")
async def logout():
    return {"message": "Logout endpoint"}

@router.post("/refresh-token")
async def refresh_token():  
    return {"message": "Refresh token endpoint"}


@router.post("/check-auth")
async def check_auth(db: AsyncSession = Depends(get_db),current_user: User = Depends(get_current_user)):
    return {"message": "Check auth endpoint"}