from app.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException
from datetime import datetime
from app.utils.password import hash_password


async def get_users(db: AsyncSession):
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users

async def get_user_by_id(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

async def create_user(db: AsyncSession, user):
    print("user",user)
    result = await db.execute(
        select(User).where(User.email == user.email)
    )
    existing_user = result.scalar_one_or_none()

    if existing_user:
        raise HTTPException(
            status_code=400, 
            detail="Email already registered"
            )
    result2 = await db.execute(
        select(User).where(User.username == user.username)
    )

    existing_username = result2.scalar_one_or_none()

    if existing_username:
        raise HTTPException(
            status_code=400, 
            detail="Username already taken"
            )

    dob = datetime.strptime(user.date_of_birth, "%d/%m/%y").date()
    db_user = User(
        first_name=user.first_name,
        last_name=user.last_name,
        country=user.country,
        phone=user.phone,
        date_of_birth=dob,
        email=user.email,
        username=user.username,
        password=hash_password(user.password),
        is_active=user.is_active or True,
        is_verified=user.is_verified or False,
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def update_user_by_id(db: AsyncSession, user_id: int, user):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    existing_user = result.scalar_one_or_none()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    for var, value in vars(user).items():
        setattr(existing_user, var, value) if value else None

    await db.commit()
    await db.refresh(existing_user)
    return existing_user

async def patch_user_by_id(db: AsyncSession, user_id: int, user):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    existing_user = result.scalar_one_or_none()
    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if value is not None:
            setattr(existing_user, field, value)

    await db.commit()
    await db.refresh(existing_user)
    return existing_user

async def delete_user_by_id(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    await db.delete(user)
    await db.commit()
    return user