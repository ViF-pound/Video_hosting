import pathlib
import uuid
import aiofiles
import fastapi
import datetime
import json

from fastapi.responses import FileResponse
from fastapi import Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.video.shema import Upload
from src.db import get_session
from src.get_current_user import get_current_user, get_current_channel
from src.models.video_model import Video
from src.models.user_model import User
from src.models.channel_model import Channel


video_router = fastapi.APIRouter(prefix="/video", tags=["Video"])

UPLOAD_DIR = pathlib.Path("videos")
UPLOAD_DIR.mkdir(exist_ok=True)


@video_router.post("/upload")
async def upload_video(name: str, description: str, file: fastapi.UploadFile = fastapi.File(...), channel: Channel = Depends(get_current_channel), session: AsyncSession = Depends(get_session)):

    ext = pathlib.Path(file.filename).suffix.lower()
    if ext not in [".mp4"]:
        raise fastapi.HTTPException(status_code=400, detail="unsupported format")
    
    new_name = f"{uuid.uuid4()}{ext}"
    dist = UPLOAD_DIR / new_name

    video_data = {
        "id": uuid.uuid4(),
        "name": name,
        "description": description,
        "created_at": datetime.date.today(),
        "file_name": new_name,
        "channel_id": channel.id
    }

    video = Video(**video_data)
    
    session.add(video)
    await session.commit()

    async with aiofiles.open(dist,"wb") as f:
        while True:
            chunk = await file.read(1024*1034*1024) # 1 *1024 = 1кб *1024 = 1мб
            if not chunk:
                break
            await f.write(chunk)
        await file.close()

    return {"status_code": 200, "detail": "video upload", "data": video_data}


@video_router.get("/return/all")
async def return_all_video(session: AsyncSession = Depends(get_session)):

    videos = await session.scalars(select(Video))

    return videos.all()


@video_router.get("/return/{channel_id}")
async def return_all_video_channel(channel_id: uuid.UUID, session: AsyncSession = Depends(get_session)):

    videos = await session.scalars(select(Video).where(Video.channel_id == channel_id))

    return videos.all()


@video_router.get("/return/{id}")
async def return_video(id: uuid.UUID, session: AsyncSession = Depends(get_session)):

    video = await session.scalar(select(Video).where(Video.id == id))

    if not video:
        raise HTTPException(status_code=404, detail="not found")

    file = UPLOAD_DIR / video.file_name

    return FileResponse(file, media_type="video/mp4")


@video_router.delete("/delete")
async def delete_video(id: uuid.UUID, session: AsyncSession = Depends(get_session), user: User = Depends(get_current_user)):

    video = await session.scalar(select(Video).where(Video.id == id, Video.channel_id == user.channel.id))

    if not video:
        raise HTTPException(status_code=404, detail="not found")
    
    file_name = video.file_name
    
    await session.delete(video)
    await session.commit()

    file = UPLOAD_DIR / file_name

    file.unlink()

    return {"status": 200, "detail": "video deleted"}
