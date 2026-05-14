from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置，自动从 .env 文件加载"""

    # ---- 数据库 ----
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = ""
    DB_NAME: str = "stellar_muse"

    # ---- JWT ----
    JWT_SECRET: str = "change-me-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 43200  # 30 天

    # ---- 微信小程序 ----
    WECHAT_APPID: str = ""
    WECHAT_SECRET: str = ""

    # ---- AI (OpenAI 兼容接口) ----
    AI_API_KEY: str = ""
    AI_API_BASE: str = "https://api.deepseek.com/v1"
    AI_MODEL: str = "deepseek-chat"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
