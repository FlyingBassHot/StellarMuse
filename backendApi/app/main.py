from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.api.user import router as user_router
from app.api.emotion import router as emotion_router

# 启动时自动建表（生产环境建议用 Alembic 迁移）
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="星绪 API",
    description="匿名情绪社交后端 — 情绪发布 / AI 分析 / 广场 / 个人记录",
    version="1.0.0",
)

# CORS — 开发阶段允许所有来源
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(user_router)
app.include_router(emotion_router)


@app.get("/")
async def root():
    return {"message": "星绪 API 运行中", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "ok"}
