from fastapi import APIRouter, Depends
from app.schemas.user import UserResponse, UserCreate, UserUpdate
from app.services.user_service import create_user,get_users, get_user_by_id, delete_user_by_id, update_user_by_id, patch_user_by_id
from app.core.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.common import APIResponse


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=APIResponse[UserResponse])
async def users(db: AsyncSession = Depends(get_db)):
    # return await get_users(db)
    users = await get_users(db)

    # user_items = [
    #     UserResponse.model_validate(user)
    #     for user in users
    # ]
    # print("users",user_items)
    return APIResponse(
        status="success",
        message="Users fetched successfully",
        code=200,
        items=users,
    )

@router.get("/{user_id}", response_model=APIResponse[UserResponse])
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await get_user_by_id(db, user_id)
    return APIResponse(
        status="success",
        message="User fetched successfully",
        code=200,
        items=[UserResponse.model_validate(user)]
    )

@router.post("/", response_model=UserResponse)
async def create(user:UserCreate, db: AsyncSession = Depends(get_db)):
    return await create_user(db, user)

@router.put("/{user_id}", response_model=APIResponse[UserResponse])
async def update_user(user_id: int, user: UserUpdate, db: AsyncSession = Depends(get_db)):
    existing_user = await update_user_by_id(db, user_id, user)
    return APIResponse(
        status="success",
        message="User updated successfully",
        code=200,
        items=[UserResponse.model_validate(existing_user)]
    )

@router.patch("/{user_id}", response_model=APIResponse[UserResponse])
async def partial_update_user(user_id: int, user: UserUpdate, db: AsyncSession = Depends(get_db)):
    existing_user = await patch_user_by_id(db, user_id, user)
    return APIResponse(
        status="success",
        message="User partially updated successfully",
        code=200,
        items=[UserResponse.model_validate(existing_user)]
    )


@router.delete("/{user_id}", response_model=APIResponse[UserResponse])
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await delete_user_by_id(db, user_id)
    return APIResponse(
        status="success",
        message="User deleted successfully",
        code=200,
        items=[UserResponse.model_validate(user)]
    )