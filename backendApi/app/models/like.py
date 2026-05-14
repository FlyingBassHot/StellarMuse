from sqlalchemy import Column, Integer, DateTime, func, UniqueConstraint
from app.database import Base


class Like(Base):
    """点赞表 - 用户对情绪的点赞记录"""

    __tablename__ = "likes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, comment="点赞用户 ID")
    emotion_id = Column(Integer, nullable=False, comment="被点赞情绪 ID")
    create_time = Column(DateTime, server_default=func.now(), comment="点赞时间")

    __table_args__ = (
        UniqueConstraint("user_id", "emotion_id", name="uq_user_emotion"),
    )
