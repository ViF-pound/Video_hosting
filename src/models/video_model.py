import datetime
import uuid

from typing import TYPE_CHECKING
from sqlalchemy import Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db import Base
from src.models.channel_model import Channel
from src.models.user_model import User


class Video(Base):
    __tablename__ = "video_table"

    id:Mapped[uuid.UUID] = mapped_column(primary_key=True)

    name:Mapped[str]
    description:Mapped[str]
    likes:Mapped[int] = mapped_column(default=0)
    dislikes:Mapped[int] = mapped_column(default=0)
    created_at:Mapped[datetime.date] = mapped_column(Date)
    file_name:Mapped[str] = mapped_column(unique=True)

    channel_id:Mapped[uuid.UUID] = mapped_column(ForeignKey("channel_table.id", ondelete="CASCADE"))
    channel:Mapped["Channel"] = relationship(back_populates="videos", uselist=False)

    users_liked:Mapped[list["User"]] = relationship(secondary="liked_video_table", back_populates="liked_video", uselist=True)