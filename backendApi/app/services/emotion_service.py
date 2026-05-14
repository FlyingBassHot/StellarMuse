from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.models.emotion import Emotion
from app.models.like import Like
from app.services.ai_service import analyze_emotion


async def create_emotion(
    db: Session, user_id: int, content: str, tag: str | None = None
) -> dict:
    """发布情绪：调用 AI 分析 → 写入数据库 → 返回完整记录"""
    ai_result = await analyze_emotion(content)

    emotion = Emotion(
        user_id=user_id,
        content=content,
        tag=tag,
        emotion_type=ai_result["emotion"],
        emotion_color=ai_result["color"],
        ai_summary=ai_result["summary"],
        like_count=0,
    )
    db.add(emotion)
    db.commit()
    db.refresh(emotion)

    return _emotion_to_dict(emotion)


def get_emotion_list(
    db: Session, page: int = 1, page_size: int = 20
) -> dict:
    """广场列表：按时间倒序分页，不暴露用户身份"""
    query = db.query(Emotion).order_by(desc(Emotion.create_time))
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return {
        "items": [_emotion_to_dict(e) for e in items],
        "total": total,
        "page": page,
        "page_size": page_size,
    }


def like_emotion(db: Session, user_id: int, emotion_id: int) -> dict:
    """点赞/取消点赞：已赞则取消，未赞则新增"""
    existing = (
        db.query(Like)
        .filter(Like.user_id == user_id, Like.emotion_id == emotion_id)
        .first()
    )

    emotion = db.query(Emotion).filter(Emotion.id == emotion_id).first()
    if not emotion:
        return {"liked": False, "like_count": 0}

    if existing:
        db.delete(existing)
        emotion.like_count = max(0, emotion.like_count - 1)
        db.commit()
        return {"liked": False, "like_count": emotion.like_count}

    like = Like(user_id=user_id, emotion_id=emotion_id)
    db.add(like)
    emotion.like_count += 1
    db.commit()
    return {"liked": True, "like_count": emotion.like_count}


def get_emotion_detail(db: Session, emotion_id: int) -> dict | None:
    """情绪详情"""
    emotion = db.query(Emotion).filter(Emotion.id == emotion_id).first()
    if not emotion:
        return None
    return _emotion_to_dict(emotion)


def get_user_emotions(
    db: Session, user_id: int, page: int = 1, page_size: int = 20
) -> dict:
    """我的情绪：分页 + 统计数据（高频情绪、分布）"""
    query = (
        db.query(Emotion)
        .filter(Emotion.user_id == user_id)
        .order_by(desc(Emotion.create_time))
    )
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    # 全量统计（数据量小时可用，后续可改为 SQL 聚合）
    all_emotions = db.query(Emotion).filter(Emotion.user_id == user_id).all()
    emotion_stats: dict[str, int] = {}
    for e in all_emotions:
        emotion_stats[e.emotion_type] = emotion_stats.get(e.emotion_type, 0) + 1

    top_emotion = max(emotion_stats, key=emotion_stats.get) if emotion_stats else ""

    return {
        "items": [_emotion_to_dict(e) for e in items],
        "total": total,
        "page": page,
        "page_size": page_size,
        "stats": {
            "total_emotions": len(all_emotions),
            "emotion_distribution": emotion_stats,
            "top_emotion": top_emotion,
        },
    }


def _emotion_to_dict(emotion: Emotion) -> dict:
    """模型 → 字典（匿名化，不暴露 user_id）"""
    return {
        "id": emotion.id,
        "content": emotion.content,
        "tag": emotion.tag,
        "emotion_type": emotion.emotion_type,
        "emotion_color": emotion.emotion_color,
        "ai_summary": emotion.ai_summary,
        "like_count": emotion.like_count,
        "create_time": emotion.create_time.isoformat() if emotion.create_time else "",
    }
