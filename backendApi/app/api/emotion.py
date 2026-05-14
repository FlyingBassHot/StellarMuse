from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.emotion import (
    EmotionCreateRequest,
    EmotionCreateResponse,
    EmotionListResponse,
    EmotionLikeRequest,
    EmotionDetailResponse,
    MyEmotionsResponse,
)
from app.services.emotion_service import (
    create_emotion,
    get_emotion_list,
    like_emotion,
    get_emotion_detail,
    get_user_emotions,
)
from app.utils.auth import get_current_user_id

router = APIRouter(prefix="/api/emotion", tags=["情绪"])


@router.post("/create", response_model=EmotionCreateResponse)
async def create(
    request: EmotionCreateRequest,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """发布情绪：传入文本内容，返回 AI 分析结果"""
    result = await create_emotion(db, user_id, request.content, request.tag)
    return EmotionCreateResponse(**result)


@router.get("/list", response_model=EmotionListResponse)
async def emotion_list(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=50, description="每页条数"),
    db: Session = Depends(get_db),
):
    """情绪广场列表（无需登录）"""
    result = get_emotion_list(db, page, page_size)
    return EmotionListResponse(**result)


@router.post("/like")
async def like(
    request: EmotionLikeRequest,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """点赞/取消点赞情绪"""
    result = like_emotion(db, user_id, request.emotion_id)
    return result


@router.get("/detail/{emotion_id}", response_model=EmotionDetailResponse)
async def detail(
    emotion_id: int,
    db: Session = Depends(get_db),
):
    """情绪详情（无需登录）"""
    result = get_emotion_detail(db, emotion_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="情绪不存在",
        )
    return EmotionDetailResponse(**result)


@router.get("/my", response_model=MyEmotionsResponse)
async def my_emotions(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=50, description="每页条数"),
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    """我的情绪记录 + 统计数据"""
    result = get_user_emotions(db, user_id, page, page_size)
    return MyEmotionsResponse(**result)
