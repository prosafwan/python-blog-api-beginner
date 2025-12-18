from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, or_
from app.models.user import User
from app.utils.auth import create_access_token, create_refresh_token
from fastapi import HTTPException
from app.utils.password import hash_password, verify_password
from passlib.exc import UnknownHashError

class AuthService:
    def __init__(self, db:AsyncSession):
        self.db = db

    async def login(self, username: str, password: str):
        result = await self.db.execute(select(User).filter(User.username == username))
        user = result.scalar_one_or_none()
        if not user:
           raise HTTPException(status_code=401, detail="Invalid credentials")
        
        try:
           is_valid = verify_password(password, user.password)
        except UnknownHashError:
           raise HTTPException(
            status_code=401,
            detail="Password is not hashed. Please reset your password."
          )
        
        if not is_valid:
         raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

        # if user is None or not verify_password(password, user.password):
        #     raise HTTPException(
        #         status_code=401,
        #         detail="Invalid username or password"
        #     )
        return self._generate_token(user)
    

    async def register_user(self, user):
        result = await self.db.execute(
            select(User).where(
                or_(User.username == user.username, User.email == user.email)
            )
        )
        existing_user = result.scalar_one_or_none()
        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Username or email already registered"
            )
        new_user = User(
            username=user.username,
            email=user.email,
            password=hash_password(user.password),
            is_active=True,
            is_verified=False
        )
        self.db.add(new_user)
        await self.db.commit()
        await self.db.refresh(new_user)
        # return self.new_user
        return self._generate_token(new_user)
    

    def _generate_token(self, user: User):
        access_token = create_access_token({"sub": str(user.id)})
        refresh_token = create_refresh_token({"sub": str(user.id)})
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "is_active": user.is_active,
            "is_verified": user.is_verified,
        }
        # Placeholder for token generation logic
        # return f"token_for_user_{user_id}"


    # def authenticate(self, username, password):
    #     user = self.user_repository.get_user_by_username(username)
    #     if user and user.check_password(password):
    #         token = self.token_service.generate_token(user.id)
    #         return token
    #     return None