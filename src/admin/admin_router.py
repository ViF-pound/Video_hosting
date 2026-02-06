import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.get_current_user import get_current_user
from src.models.user_model import User
from src.db import get_session
from src.models.channel_model import Channel
from src.models.video_model import Video


admin_router = APIRouter(prefix="/admin", tags=["Admin"])


async def user_admin(user: User = Depends(get_current_user)):

    if user.admin == False:
        raise HTTPException(status_code=403, detail="you are not an admin")


@admin_router.post("/get")
async def get_admin(id_user: int, session: AsyncSession = Depends(get_session)):

    user = await session.scalar(select(User).where(User.id == id_user))
    user.admin = True

    await session.commit()
    await session.refresh(user)

    return {"status_code": 200, "detail": "admin given"}


@admin_router.get("/user/get/all")
async def get_users(session: AsyncSession = Depends(get_session)):

    user_admin()

    users = await session.scalars(select(User))

    return users.all()


@admin_router.delete("/user/delete/{id}")
async def user_delete(user_id: int, session: AsyncSession = Depends(get_session)):

    user_admin()

    user = session.scalar(select(User).where(User.id == user_id))

    await session.delete(user)

    return {"status_code": 200, "detail": "user deleted"}


@admin_router.delete("/channel/delete/{id}")
async def channel_delete(channel_id: uuid.UUID, session: AsyncSession = Depends(get_session)):

    user_admin()

    channel = session.scalar(select(Channel).where(Channel.id == channel_id))

    await session.delete(channel)

    return {"status_code": 200, "detail": "channel deleted"}


@admin_router.delete("/video/delete/{id}")
async def video_delete(video_id: uuid.UUID, session: AsyncSession = Depends(get_session)):

    user_admin()

    video = session.scalar(select(Video).where(Video.id == video_id))

    await session.delete(video)

    return {"status_code": 200, "detail": "video deleted"}
