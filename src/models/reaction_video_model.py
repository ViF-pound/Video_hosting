import uuid

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey

from src.db import Base


class ReactionVideo(Base):
    __tablename__ = "reaction_video_table"

    user_id:Mapped[int] = mapped_column(ForeignKey("user_table.id", ondelete="CASCADE"), primary_key=True)
    video_id:Mapped[uuid.UUID] = mapped_column(ForeignKey("video_table.id", ondelete="CASCADE"), primary_key=True)
    reaction:Mapped[int]