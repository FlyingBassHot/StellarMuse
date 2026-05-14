from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base


class User(Base):
    """用户表 - 微信登录后创建"""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    openid = Column(String(128), unique=True, nullable=False, index=True, comment="微信 openid")
    nickname = Column(String(64), nullable=False, default="", comment="用户昵称")
    avatar = Column(String(512), nullable=False, default="", comment="头像 URL")
    create_time = Column(DateTime, server_default=func.now(), comment="创建时间")
