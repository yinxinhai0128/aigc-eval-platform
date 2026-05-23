"""
Streamlit Web 界面——AIGC 内容评测平台。
并排对比不同 AI 模型的写作能力。
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import streamlit as st
from src.comparison import run_comparison

st.set_page_config(page_title="AIGC 内容评测平台", page_icon="📊", layout="wide")

st.title("📊 AIGC 内容评测平台")
st.markdown("""
输入一个写作主题，让多个 AI 模型同时写文章，
再用 ContentForge 给每篇文章打分——**谁写得好，数据说话。**
""")

# 写作主题输入
topic = st.text_input("✏️ 输入写作主题：", placeholder="例如：AI 工具推荐、副业心得、跨境电商选品技巧")

if topic and st.button("🚀 开始评测", type="primary"):
    with st.spinner("🤖 生成 + 评测中，需要 30 秒左右..."):
        result = run_comparison(topic)

    # ── 排名榜 ──
    st.header("🏆 排名")
    rank_cols = st.columns(len(result["results"]))
    for i, (col, res) in enumerate(zip(rank_cols, sorted(result["results"], key=lambda r: r["overall_score"], reverse=True))):
        medal = ["🥇", "🥈", "🥉"][i] if i < 3 else f"{i+1}."
        with col:
            score = res["overall_score"]
            color = "#1f77b4" if score >= 70 else "#ff7f0e" if score >= 50 else "#d62728"
            st.markdown(
                f"<div style='text-align:center; padding:15px; border:2px solid {color}; border-radius:10px;'>"
                f"<h2>{medal}</h2>"
                f"<h3>{res['model']}</h3>"
                f"<h1 style='color:{color}'>{score}</h1>"
                f"<p>综合评分</p>"
                f"</div>",
                unsafe_allow_html=True,
            )

    # ── 详细对比 ──
    st.header("📋 详细对比")

    for res in result["results"]:
        with st.expander(f"🔍 {res['model']} — {res['overall_score']} 分", expanded=True):
            eval_data = res["evaluation"]

            if "error" in eval_data:
                st.error(eval_data["error"])
                continue

            # 评分指标
            cols = st.columns(4)
            with cols[0]:
                r = eval_data["readability"]
                st.metric("可读性", f"{r['总分']}/100", help=f"均句长{r['平均句长(字)']}字 难词比{r['难词比']}")
            with cols[1]:
                s = eval_data["sentiment"]
                st.metric("情感倾向", s["标签"], help=f"情感分{s['情感分']}")
            with cols[2]:
                st.metric("汉字数", eval_data["text_stats"]["汉字数"])
            with cols[3]:
                sty = eval_data["style"]
                st.metric("风格合规", f"{sty['风格分']}/100", help=f"违规{sty['违规数']}处")

            # 生成的文章
            st.markdown("**生成的内容：**")
            st.text_area("", res["content"], height=200, key=res["model"])

    st.success("✅ 评测完成！")

else:
    st.info("👆 输入写作主题，点击按钮开始评测")

    # 示例
    st.markdown("### 试试这些主题")
    for t in ["AI 工具推荐：我用过最好用的 3 个", "副业心得：上班族做闲鱼能赚多少", "跨境电商选品：新手别碰的 3 个坑"]:
        st.markdown(f"- {t}")
