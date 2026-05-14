from sqlalchemy import Column, Integer, String, Text, DateTime, func
from app.database import Base


class Emotion(Base):
    """情绪表 - 用户发布的情绪记录"""

    __tablename__ = "emotions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True, comment="发布用户 ID")
    content = Column(Text, nullable=False, comment="情绪文本内容")
    tag = Column(String(32), nullable=True, comment="用户选择的心情标签")
    emotion_type = Column(String(32), nullable=False, default="", comment="AI 分析的情绪类型")
    emotion_color = Column(String(16), nullable=False, default="#888888", comment="情绪颜色 HEX")
    ai_summary = Column(String(512), nullable=False, default="", comment="AI 情绪总结")
    like_count = Column(Integer, nullable=False, default=0, comment="点赞数")
    create_time = Column(DateTime, server_default=func.now(), comment="发布时间")
