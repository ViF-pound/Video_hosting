import uuid

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

from src.db import Base
from src.models.user_model import User
from src.models.video_model import Video


class LikedVideo(Base):
    __tablename__ = "liked_video_table"

    user_id:Mapped[int] = mapped_column(ForeignKey("user_table.id", ondelete="CASCADE"), primary_key=True)
    user:Mapped["User"] = relationship(uselist=False)

    video_id:Mapped[uuid.UUID] = mapped_column(ForeignKey("video_table.id", ondelete="CASCADE"), primary_key=True)
    video:Mapped["Video"] = relationship(uselist=False)