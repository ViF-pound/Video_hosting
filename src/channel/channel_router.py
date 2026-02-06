import datetime
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.channel.shema import CreateChannel, Update
from src.models.channel_model import Channel
from src.models.user_model import User
from src.db import get_session
from src.get_current_user import get_current_user, get_current_channel


channel_router = APIRouter(prefix="/channel", tags=["Channel"])


@channel_router.post("/create")
async def create_channel(data: CreateChannel, user: User = Depends(get_current_user), session: AsyncSession = Depends(get_session)):

    if user.channel:
        raise HTTPException(status_code=403, detail="channel already created")

    channel_data = data.model_dump()

    channel_data["id"] = uuid.uuid4()
    channel_data["created_at"] = datetime.date.today()
    channel_data["user_id"] = user.id

    channel = Channel(**channel_data)

    session.add(channel)
    await session.commit()

    return {"status_code": 200, "detail": "channel created"}


@channel_router.get("/return/all")
async def return_all_channel(session: AsyncSession = Depends(get_session)):

    channels = await session.scalars(select(Channel))

    return channels.all()


@channel_router.get("/return/{id}")
async def return_channel(id: uuid.UUID, session: AsyncSession = Depends(get_session)):

    channel = await session.scalar(select(Channel).where(Channel.id == id))

    return channel

@channel_router.get("/return/my")
async def return_my_channel(channel: Channel = Depends(get_current_channel)):

    return channel


@channel_router.put("/update")
async def update_channel(data: Update, session: AsyncSession = Depends(get_session), channel: Channel = Depends(get_current_channel)):

    channel = await session.scalar(select(Channel).where(Channel.special_name == data.special_name))
    if channel:
        raise HTTPException(status_code=403, detail="special_name is busy")
    
    if data.name:
        channel.name = data.name
    
