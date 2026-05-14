from pydantic import BaseModel
from typing import Optional


class EmotionCreateRequest(BaseModel):
    """发布情绪请求"""
    content: str
    tag: Optional[str] = None  # 用户选择的心情标签


class EmotionCreateResponse(BaseModel):
    """发布情绪响应（含 AI 分析结果）"""
    id: int
    content: str
    tag: Optional[str] = None
    emotion_type: str
    emotion_color: str
    ai_summary: str
    like_count: int
    create_time: str

    class Config:
        from_attributes = True


class EmotionListItem(BaseModel):
    """广场列表中的情绪条目"""
    id: int
    content: str
    tag: Optional[str] = None
    emotion_type: str
    emotion_color: str
    ai_summary: str
    like_count: int
    create_time: str

    class Config:
        from_attributes = True


class EmotionListResponse(BaseModel):
    """广场列表响应"""
    items: list[EmotionListItem]
    total: int
    page: int
    page_size: int


class EmotionLikeRequest(BaseModel):
    """点赞请求"""
    emotion_id: int


class EmotionDetailResponse(BaseModel):
    """情绪详情响应"""
    id: int
    content: str
    tag: Optional[str] = None
    emotion_type: str
    emotion_color: str
    ai_summary: str
    like_count: int
    create_time: str

    class Config:
        from_attributes = True


class EmotionStats(BaseModel):
    """情绪统计数据"""
    total_emotions: int
    emotion_distribution: dict[str, int]
    top_emotion: str


class MyEmotionsResponse(BaseModel):
    """我的情绪列表 + 统计"""
    items: list[EmotionListItem]
    total: int
    page: int
    page_size: int
    stats: EmotionStats
