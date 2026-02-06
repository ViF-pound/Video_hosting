import datetime

from typing import TYPE_CHECKING
from sqlalchemy import Date
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db import Base
if TYPE_CHECKING:
    from src.models.channel_model import Channel
    from src.models.video_model import Video


class User(Base):
    __tablename__ = "user_table"

    id:Mapped[int] = mapped_column(primary_key=True)

    user_name:Mapped[str]
    email:Mapped[str] = mapped_column(unique=True)
    number:Mapped[str] = mapped_column(unique=True)
    password:Mapped[bytes]
    created_at:Mapped[datetime.date] = mapped_column(Date)
    admin:Mapped[bool] = mapped_column(default=False)

    channel:Mapped["Channel"] = relationship(back_populates="user", uselist=False)

    liked_video:Mapped[list["Video"]] = relationship(secondary="liked_video_table", back_populates="users_liked", uselist=True)