from sqlalchemy.orm import Session
from app.models.user import User
from app.utils.auth import create_access_token
from app.utils.wechat import get_wechat_openid


async def wechat_login(db: Session, code: str) -> dict:
    """微信登录：code → openid → 查找/创建用户 → 返回 JWT + 用户信息"""
    wx_data = await get_wechat_openid(code)
    openid = wx_data["openid"]

    user = db.query(User).filter(User.openid == openid).first()
    if not user:
        user = User(openid=openid, nickname="", avatar="")
        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token(user.id)

    return {
        "token": token,
        "user": {
            "id": user.id,
            "nickname": user.nickname,
            "avatar": user.avatar,
        },
    }
