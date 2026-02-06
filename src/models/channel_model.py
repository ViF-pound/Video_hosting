import datetime
import uuid

from typing import TYPE_CHECKING
from sqlalchemy import Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db import Base
if TYPE_CHECKING:
    from src.models.user_model import User
    from src.models.video_model import Video


class Channel(Base):
    __tablename__ = "channel_table"

    id:Mapped[uuid.UUID] = mapped_column(primary_key=True)

    name:Mapped[str]
    special_name:Mapped[str] = mapped_column(unique=True)
    description:Mapped[str]
    created_at:Mapped[datetime.date] = mapped_column(Date)

    user_id:Mapped[int] = mapped_column(ForeignKey("user_table.id", ondelete="CASCADE"))
    user:Mapped["User"] = relationship(back_populates="channel")

    videos:Mapped["Video"] = relationship(back_populates="channel", uselist=True)

