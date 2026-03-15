import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.db import get_session
from src.models.video_model import Video
from src.get_current_user import get_current_id
from src.models.user_model import User
from src.models.reaction_video_model import ReactionVideo


client_router = APIRouter(prefix="/client", tags=["Client"])


@client_router.get("/return/likes")
async def return_likes(user_id: int = Depends(get_current_id), session: AsyncSession = Depends(get_session)):

    likes_video = await session.scalars(select(ReactionVideo).where(ReactionVideo.user_id == user_id, ReactionVideo.reaction == 1))

    return likes_video.all()


@client_router.post("/video/reaction")
async def reaction_video(video_id: uuid.UUID, reaction: bool, user_id: int = Depends(get_current_id), session: AsyncSession = Depends(get_session)):

    video = await session.scalar(select(Video).where(Video.id == video_id))

    if reaction == True:

        like_video = {
            "user_id": user_id,
            "video_id": video.id,
            "reaction": 1
        }

        video.likes += 1
    
    else:

        like_video = {
            "user_id": user_id,
            "video_id": video.id,
            "reaction": -1
        }

        video.dislikes += 1

    like = ReactionVideo(**like_video)
    
    session.add(like)
    await session.commit()