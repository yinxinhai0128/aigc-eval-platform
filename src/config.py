"""配置——管理 API Key 和模型列表。"""

import os
from dotenv import load_dotenv

load_dotenv()


def get_llm_settings():
    """获取 LLM 设置，优先 DeepSeek。"""
    deepseek_key = os.getenv("DEEPSEEK_API_KEY")
    if deepseek_key and "sk-your" not in deepseek_key:
        return {
            "api_key": deepseek_key,
            "base_url": "https://api.deepseek.com/v1",
            "model": "deepseek-chat",
        }
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and "sk-your" not in openai_key:
        return {
            "api_key": openai_key,
            "base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
            "model": "gpt-4o-mini",
        }
    raise ValueError("没找到 API Key！请配置 .env 文件。")


# 可用模型列表（用于对比）
AVAILABLE_MODELS = [
    {
        "name": "DeepSeek-V3",
        "api_key": os.getenv("DEEPSEEK_API_KEY"),
        "base_url": "https://api.deepseek.com/v1",
        "model_id": "deepseek-chat",
    },
]

# 如果有 OpenAI Key 也加上
if os.getenv("OPENAI_API_KEY") and "sk-your" not in os.getenv("OPENAI_API_KEY", ""):
    AVAILABLE_MODELS.append({
        "name": "GPT-4o-mini",
        "api_key": os.getenv("OPENAI_API_KEY"),
        "base_url": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        "model_id": "gpt-4o-mini",
    })
