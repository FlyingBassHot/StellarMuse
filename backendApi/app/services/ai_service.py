import json
import httpx
from app.config import settings

AI_PROMPT_TEMPLATE = """你是一个专业的心理咨询师。请分析以下用户发布的情绪文本，并返回JSON格式的分析结果。

要求：
1. emotion: 用1-3个词概括情绪类型（如：焦虑、喜悦、平静、悲伤、愤怒、迷茫等）
2. color: 为该情绪推荐一个HEX颜色代码（温暖色系 #FF6B6B，冷静色系 #5B8FF9，中性色系 #888888）
3. summary: 用1-2句话对该情绪进行温暖的总结和共情回应，控制在50字以内

用户情绪文本：
{content}

请严格按以下JSON格式返回，不要包含其他内容：
{{"emotion": "情绪类型", "color": "#HEX颜色", "summary": "共情总结"}}"""


async def analyze_emotion(content: str) -> dict:
    """调用 OpenAI 兼容接口分析情绪文本，返回结构化结果"""
    prompt = AI_PROMPT_TEMPLATE.format(content=content)

    headers = {"Content-Type": "application/json"}
    # Ollama 等本地模型无需 API Key，仅当配置了 Key 时才发送 Authorization
    if settings.AI_API_KEY:
        headers["Authorization"] = f"Bearer {settings.AI_API_KEY}"

    payload = {
        "model": settings.AI_MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
        "max_tokens": 200,
    }

    async with httpx.AsyncClient(timeout=60.0) as client:
        resp = await client.post(
            f"{settings.AI_API_BASE}/chat/completions",
            headers=headers,
            json=payload,
        )
        resp.raise_for_status()
        data = resp.json()

    ai_text = data["choices"][0]["message"]["content"].strip()

    # AI 可能用 markdown 代码块包裹 JSON，做容错处理
    if ai_text.startswith("```"):
        parts = ai_text.split("\n")
        ai_text = "\n".join(parts[1:])
        if ai_text.endswith("```"):
            ai_text = ai_text[:-3].strip()

    result = json.loads(ai_text)
    return {
        "emotion": result.get("emotion", ""),
        "color": result.get("color", "#888888"),
        "summary": result.get("summary", ""),
    }
