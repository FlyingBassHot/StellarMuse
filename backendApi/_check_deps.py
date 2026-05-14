"""验证所有模块导入链"""
from app.config import settings
from app.database import Base, get_db
from app.models import User, Emotion, Like
from app.schemas.user import UserLoginRequest, UserLoginResponse, UserInfo
from app.schemas.emotion import (
    EmotionCreateRequest, EmotionCreateResponse,
    EmotionListItem, EmotionListResponse, EmotionLikeRequest,
    EmotionDetailResponse, EmotionStats, MyEmotionsResponse,
)
from app.utils.auth import create_access_token, decode_access_token, get_current_user_id

# 测试 JWT 生成/解码
token = create_access_token(1)
payload = decode_access_token(token)
assert payload["sub"] == "1", "JWT roundtrip failed"

print("All imports and JWT roundtrip OK")
