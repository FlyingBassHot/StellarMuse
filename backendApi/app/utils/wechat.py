import httpx
from app.config import settings

WECHAT_API = "https://api.weixin.qq.com/sns/jscode2session"


async def get_wechat_openid(code: str) -> dict:
    """
    用微信临时 code 换取 openid 和 session_key
    文档: https://developers.weixin.qq.com/miniprogram/dev/api-backend/open-api/login/auth.code2Session.html
    """
    params = {
        "appid": settings.WECHAT_APPID,
        "secret": settings.WECHAT_SECRET,
        "js_code": code,
        "grant_type": "authorization_code",
    }
    async with httpx.AsyncClient() as client:
        resp = await client.get(WECHAT_API, params=params)
        resp.raise_for_status()
        data = resp.json()

    if "errcode" in data and data["errcode"] != 0:
        raise Exception(f"微信 API 错误 [{data['errcode']}]: {data.get('errmsg', '未知')}")

    return data  # { openid, session_key, unionid? }
