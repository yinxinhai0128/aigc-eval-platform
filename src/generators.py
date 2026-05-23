"""
内容生成器——调用不同 LLM 生成文章。

每个模型都调同一个 API 格式（OpenAI 兼容），
只是 base_url 和 model 不同。
"""

from typing import List, Dict
from openai import OpenAI

from src.config import AVAILABLE_MODELS

# 统一的写作提示词
WRITER_PROMPT = """你是一个自媒体写作助手。请根据下面的主题写一篇文章。

要求：
1. 口语化、像朋友聊天
2. 有具体案例和个人观点
3. 长短句交错
4. 字数 500 字左右
5. 用中文写

主题：{topic}"""


def generate_from_model(model_config: Dict, topic: str) -> Dict:
    """
    调用指定模型生成文章。

    参数:
        model_config: {"name": "模型名", "api_key": "...", "base_url": "...", "model_id": "..."}
        topic: 写作主题

    返回:
        {"model": "模型名", "content": "生成的文章", "error": None} 或 {"error": "..."}
    """
    try:
        client = OpenAI(
            api_key=model_config["api_key"],
            base_url=model_config["base_url"],
        )

        response = client.chat.completions.create(
            model=model_config["model_id"],
            messages=[{"role": "user", "content": WRITER_PROMPT.format(topic=topic)}],
            temperature=0.7,
            max_tokens=2000,
        )

        content = response.choices[0].message.content
        return {
            "model": model_config["name"],
            "model_id": model_config["model_id"],
            "content": content,
            "error": None,
        }
    except Exception as e:
        return {
            "model": model_config["name"],
            "model_id": model_config["model_id"],
            "content": "",
            "error": str(e),
        }


def generate_all(topic: str) -> List[Dict]:
    """
    用所有可用模型生成文章，做对比。

    参数:
        topic: 写作主题

    返回:
        [{"model": "DeepSeek-V3", "content": "...", "error": None}, ...]
    """
    results = []
    for model in AVAILABLE_MODELS:
        print(f"  🤖 调用 {model['name']} 生成中...")
        result = generate_from_model(model, topic)
        if result["error"]:
            print(f"     ❌ {result['error']}")
        else:
            print(f"     ✅ 生成 {len(result['content'])} 字符")
        results.append(result)
    return results
