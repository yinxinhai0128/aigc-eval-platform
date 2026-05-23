"""
内容评测器——用 ContentForge 给文章打分。

评测维度：
1. 文本统计（字数、关键词、词频）
2. 可读性评分（句子长度、难词比例等）
3. 情感分析（积极/消极/中性）
4. 风格合规检测（是否符合头条号风格）
"""

import sys
import os

# ── 直接导入 ContentForge 源码 ──
CONTENT_FORGE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "content-forge", "src")
if CONTENT_FORGE_PATH not in sys.path:
    sys.path.insert(0, CONTENT_FORGE_PATH)

from content_forge.analyzer import ContentAnalyzer
from content_forge.text_stats import compute_text_stats
from content_forge.readability import score_readability
from content_forge.sentiment import analyze_sentiment
from content_forge.style_checker import check_style

analyzer = ContentAnalyzer()


def evaluate_article(content: str) -> dict:
    """
    对一篇文章做全面评测。

    返回:
        {
            "text_stats": {汉字数, 句子数, 关键词...},
            "readability": {总分, 级别, 子维度...},
            "sentiment": {情感分, 标签...},
            "style": {风格分, 问题列表...},
            "overall_score": 综合分(0-100)
        }
    """
    if not content or len(content.strip()) < 10:
        return {"error": "文章内容太短，无法评测"}

    # ── 文本统计 ──
    stats = compute_text_stats(content)
    text_stats = {
        "汉字数": stats.chinese_char_count,
        "总字符": stats.char_count,
        "句子数": stats.sentence_count,
        "段落数": stats.paragraph_count,
        "平均句长": round(stats.avg_sentence_length, 1),
        "关键词": [kw for kw, _ in stats.top_keywords[:5]],
    }

    # ── 可读性 ──
    readability = score_readability(content)
    read_info = {
        "总分": readability.overall,
        "级别": readability.level,
        "平均句长(字)": round(readability.avg_sentence_chars, 1),
        "难词比": round(readability.complex_word_ratio, 3),
        "长句比": round(readability.long_sentence_ratio, 3),
    }

    # ── 情感分析 ──
    sentiment = analyze_sentiment(content)
    sent_info = {
        "情感分": round(sentiment.overall_polarity, 3),
        "标签": sentiment.polarity_label,
        "波动性": round(sentiment.emotional_volatility, 3),
    }

    # ── 风格检测 ──
    style = check_style(content)
    violations = [r.message for r in style.rule_results if not r.passed]
    style_info = {
        "风格分": style.score,
        "违规数": len(violations),
        "违规详情": violations[:5],
        "AI模式匹配": [f"{cat}({match})" for cat, match, _ in style.ai_pattern_matches[:5]],
    }

    # ── 综合评分（加权平均） ──
    # 可读性占 40%，风格占 30%，情感明确度占 20%，长度分 10%
    length_score = min(100, (text_stats["汉字数"] / 300) * 100)
    overall = (
        readability.overall * 0.4
        + style.score * 0.3
        + (1 - abs(sentiment.overall_polarity - 0.5) * 2) * 100 * 0.2  # 越接近 0 或 1 越好
        + length_score * 0.1
    )

    return {
        "text_stats": text_stats,
        "readability": read_info,
        "sentiment": sent_info,
        "style": style_info,
        "overall_score": round(overall, 1),
    }
