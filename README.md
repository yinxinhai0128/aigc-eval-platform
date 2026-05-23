# AIGC 内容评测平台

让 AI 互相评分的平台——输入写作主题，多个模型同时写文章，用 ContentForge 给每篇打分，**数据说话，高下立判**。

## 工作原理

```
输入写作主题
    ↓
多个 AI 模型同时写文章（DeepSeek / GPT 等）
    ↓
ContentForge 全面评测每篇文章
  ├─ 文本统计（字数、关键词、句子数）
  ├─ 可读性评分（句子长度、难词比例）
  ├─ 情感分析（积极/消极/波动性）
  └─ 风格合规检测（AI 模式、口语化程度）
    ↓
并排对比 → 排名 → 谁写得好一目了然
```

## 评测维度

| 维度 | 权重 | 说明 |
|------|------|------|
| 可读性 | 40% | 句子长度、难词比、长句比例 |
| 风格合规 | 30% | 是否符合头条号风格、AI 模式检测 |
| 情感明确度 | 20% | 是否有明确的情感倾向（非中性） |
| 内容长度 | 10% | 是否达到足够篇幅 |

## 快速开始

### 1. 配置 API Key

推荐用 DeepSeek（国内可用）。如果有 RAG 项目的 .env 文件，直接复制：

```bash
cp ../rag-knowledge-base/.env .env
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行

```bash
streamlit run app/app.py
```

### 试试这些主题

- AI 工具推荐：我用过最好用的 3 个
- 副业心得：上班族做闲鱼能赚多少
- 跨境电商选品：新手别碰的 3 个坑
- 小红书文案：平价护肤品推荐

## 项目结构

```
aigc-eval-platform/
├── src/
│   ├── config.py        # API Key 和模型列表
│   ├── generators.py     # 多模型内容生成
│   ├── evaluator.py      # ContentForge 评测引擎
│   └── comparison.py     # 对比编排
├── app/
│   └── app.py           # Streamlit 对比界面
└── .env                 # API Key
```

## 技术栈

- **ContentForge** — 内容分析引擎（文本统计、可读性、情感、风格）
- **DeepSeek / OpenAI** — 文章生成
- **Streamlit** — Web 界面
