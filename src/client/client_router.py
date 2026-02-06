import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.db import get_session
from src.models.video_model import Video
from src.get_current_user import get_current_user
from src.models.user_model import User
from src.models.liked_video_model import LikedVideo


client_router = APIRouter(prefix="/client", tags=["Client"])


@client_router.get("/return/likes")
async def return_likes(session: AsyncSession = Depends(get_session)):

    likes_video = session.scalars()


@client_router.post("/video/like")
async def like_video(video_id: uuid.UUID, user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):

    video = await session.scalar(select(Video).where(Video.id == video_id))

    like_video = {
        "user_id": user.id,
        "video_id": video.id
    }

    like = LikedVideo(**like_video)

    video.likes += 1

    session.add(like)
    await session.commit()


@client_router.post("/video/dislike")
async def dislike_video(video_id: uuid.UUID, user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):

    video = session.scalar(select(Video).where(Video.id == video_id))