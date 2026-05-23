"""
对比引擎——生成 → 评测 → 对比 一站式完成。
"""

import sys
import io

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

from src.generators import generate_all
from src.evaluator import evaluate_article


def run_comparison(topic: str) -> dict:
    """
    针对一个主题，完整跑一遍"生成→评测→对比"流程。

    返回:
        {
            "topic": "写作主题",
            "results": [
                {
                    "model": "DeepSeek-V3",
                    "content": "全文...",
                    "preview": "前200字...",
                    "evaluation": {...评分数据...},
                },
                ...
            ],
            "ranking": ["DeepSeek-V3", ...],  # 按综合分排名
        }
    """
    print(f"\n📝 主题：{topic}")
    print("=" * 40)

    # ── 第1步：生成 ──
    print("\n🖊️ 生成文章...")
    generated = generate_all(topic)

    # ── 第2步：评测 ──
    print("\n📊 评测文章...")
    results = []
    for gen in generated:
        if gen["error"]:
            results.append({
                "model": gen["model"],
                "content": "",
                "preview": f"生成失败: {gen['error']}",
                "evaluation": {"error": gen["error"]},
                "overall_score": 0,
            })
            continue

        eval_result = evaluate_article(gen["content"])
        score = eval_result.get("overall_score", 0)
        preview = gen["content"][:200] + "..." if len(gen["content"]) > 200 else gen["content"]

        results.append({
            "model": gen["model"],
            "content": gen["content"],
            "preview": preview,
            "evaluation": eval_result,
            "overall_score": score,
        })
        print(f"  {gen['model']}: {score} 分")

    # ── 第3步：排名 ──
    ranking = sorted(results, key=lambda r: r["overall_score"], reverse=True)
    ranked_names = [r["model"] for r in ranking]

    print("\n" + "=" * 40)
    print("🏆 排名：")
    for i, r in enumerate(ranking, 1):
        print(f"  {i}. {r['model']} — {r['overall_score']} 分")

    return {
        "topic": topic,
        "results": results,
        "ranking": ranked_names,
    }
