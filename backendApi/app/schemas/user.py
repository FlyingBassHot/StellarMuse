from pydantic import BaseModel


class UserLoginRequest(BaseModel):
    """微信登录请求"""
    code: str  # 微信 jscode2session 的临时 code


class UserInfo(BaseModel):
    """用户信息"""
    id: int
    nickname: str
    avatar: str

    class Config:
        from_attributes = True


class UserLoginResponse(BaseModel):
    """登录响应"""
    token: str
    user: UserInfo
