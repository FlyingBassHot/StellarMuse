from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserLoginRequest, UserLoginResponse
from app.services.user_service import wechat_login

router = APIRouter(prefix="/api/user", tags=["用户"])


@router.post("/login", response_model=UserLoginResponse)
async def login(request: UserLoginRequest, db: Session = Depends(get_db)):
    """微信登录：传入临时 code，返回 JWT token 和用户信息"""
    result = await wechat_login(db, request.code)
    return UserLoginResponse(token=result["token"], user=result["user"])
