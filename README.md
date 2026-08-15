# reviewgate — AI-Powered Code Review & PR Governance Platform

[![License](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![CI](https://github.com/huzjie/reviewgate/actions/workflows/ci.yml/badge.svg)](https://github.com/huzjie/reviewgate/actions)
[![code style: stdlib](https://img.shields.io/badge/core-stdlib--only-brightgreen.svg)](#)

> **AI coding agents didn't remove the bottleneck in software delivery. They moved it from writing code to *reviewing* it.**
> `reviewgate` is the review & governance layer that keeps up.

---

## 为什么现在需要 reviewgate（热点背景）

2026 年的行业数据第一次给「AI 代码审查瓶颈」画出了精确的形状：

| 指标（2026 中位数） | 变化 |
|---|---|
| 人均 Epic 完成量（Faros AI，22,000 开发者） | **+66%** |
| 人均任务吞吐 | **+33.7%** |
| **代码审查耗时** | **+441.5%** ⚠️ |
| 人均 Bug 数 | **+54%** |
| 代码 Churn（两周内被重写的代码） | **+861%** |
| 无人审查直接合并的 PR | **+31.3%** |

LinearB 对 810 万个 PR 的基准显示：**AI 参与的 PR 平均大 2.5 倍、等待审查时间长约 5 倍**。GitHub 的审查遥测则发现：Agent 写的 PR 平均携带更多技术债，却被人类审查者**更轻易地放行**——因为 AI 代码「看起来太完整了」。GitHub 给这种现象起了个名字：**hallucinated correctness**（幻觉式正确）。

`reviewgate` 就是针对这个瓶颈的独立实现：**把审查从「逐行阅读」变成「结构化、可量化、可治理」的流水线**，并覆盖 GitHub 提出的五个高收益检查点（CI 作弊、重复造轮子、幻觉式正确、Agent 幽灵 PR、未消毒的输入）。

---

## reviewgate 是什么

一个**跨平台、可插拔、企业级**的代码审查与 PR 治理平台：

- **AI 多维代码审查**：安全 / 质量 / 风格 / 测试 / 依赖 / 性能，六个维度
- **PR 瓶颈治理**：审查延迟、合并延迟、负载分布、PR 打开/合并比、自动巡检
- **可插拔 LLM**：OpenAI 兼容协议一键接入 DeepSeek / Qwen / Kimi / GLM / vLLM / GPT，另有 Anthropic / Gemini / Ollama 专用适配器 + 离线 Mock
- **可插拔 Git 平台**：GitHub / GitLab / Bitbucket / 本地 git
- **四种报告**：JSON / Markdown / HTML / SARIF（可直接上传 GitHub Code Scanning）
- **零依赖内核**：核心审查引擎纯标准库，`mock` 模式完全离线可跑，填上 API Key 即连真实模型

一句话：**模型（大脑）+ reviewgate（审查与治理的身体）= 跟得上 AI 产出速度的工程团队**。

---

## 核心能力

- 🛡️ **19 条静态规则**：密钥泄漏、SQL 注入、XSS、路径穿越、命令注入、硬编码凭据、复杂度、重复代码、裸 except、TODO、驼峰命名、尾随空白、超长行、**CI 作弊**（跳过测试/放松阈值）、测试缺失、依赖未锁定、已知漏洞依赖、N+1 查询
- 🧠 **LLM 审查**：分块（chunk）审查大 diff，结构化的 JSON findings，容错解析模型输出
- 📊 **评分与裁决**：0-100 质量分 + approve / comment / request_changes 三态裁决
- 🏛️ **PR 治理**：审查/合并延迟、负载分布、stale PR、打开/合并比（识别「编码主导」vs「审查主导」团队）、DORA 风格趋势、审查负载均衡
- 🔌 **控制面**：FastAPI（18 条路由）+ GitHub Webhook（HMAC 签名校验）+ API Key 鉴权
- 🖥️ **Web 控制台**（React 深色主题）+ **CLI**（review/serve/rules/providers/doctor/sweep）+ **双语言 SDK**（Python + TypeScript）
- ☸️ **部署**：Docker 多阶段 / docker-compose / K8s / Helm / GitHub Actions CI + CodeQL
- 📚 **完整文档**：架构、快速开始、配置、规则、审查引擎、治理、报告、API、CLI、Webhook、部署

---

## 架构

```
                    ┌─────────────────────────────────────────────┐
                    │              reviewgate                     │
                    └─────────────────────────────────────────────┘
  git diff / PR ──▶ │  differ ─▶ chunker ─▶ [static rules]        │
                    │                 └─────▶ [LLM provider]       │
                    │                         (openai/anthropic/… )│
                    │  aggregate ─▶ scorer ─▶ verdict + findings  │
                    └───────┬─────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        ▼                   ▼                   ▼
   reports             FastAPI API         governance
  (json/md/html/sarif)  + webhook          (metrics/analytics/
                                            loadbalancer/notifier)
```

模块结构：

- `reviewgate/core/` — diff 解析、分块、评分、聚合、审查引擎、提示词、静态分析器
- `reviewgate/rules/` — 六类 19 条静态规则（security/quality/style/testing/deps/performance）
- `reviewgate/providers/` — LLM Provider（mock/openai 兼容/anthropic/gemini/ollama）
- `reviewgate/git/` — Git 平台适配器（local/github/gitlab/bitbucket）
- `reviewgate/governance/` — 瓶颈指标、趋势、巡检、负载均衡、通知、策略
- `reviewgate/report/` — JSON/Markdown/HTML/SARIF 渲染器
- `reviewgate/api/` — FastAPI 控制面 + Webhook
- `reviewgate/cli.py` — 命令行

---

## 快速开始

### 1. 安装

```bash
git clone https://github.com/huzjie/reviewgate.git
cd reviewgate

pip install -e .            # 核心零依赖，mock 模式直接跑
# 或带 API：
pip install -e ".[full]"
```

### 2. 配置

```bash
cp config.example.yaml config.yaml
# 编辑 config.yaml：把 provider 从 mock 改成 deepseek 等，填入 api_key
```

（或者用环境变量：`REVIEWGATE_PROVIDER` / `REVIEWGATE_API_KEY` / `REVIEWGATE_MODEL`）

### 3. 跑一次审查（离线 mock）

```bash
reviewgate doctor                    # 检查环境
reviewgate rules                     # 列出 19 条静态规则
reviewgate review --diff "..."       # 审查一段 diff
reviewgate review --diff-file example.diff --format markdown
reviewgate review --diff-file example.diff --format sarif --output report.sarif
```

### 4. 启动控制面

```bash
reviewgate serve --port 8000         # 需要 pip install -e ".[full]"
# 打开 http://localhost:8000/docs 查看 Swagger
```

### 5. Web 控制台

```bash
cd web && npm install && npm run dev
# 打开 http://localhost:5173
```

---

## 用法示例

### CLI：审查一段 diff

```bash
echo 'diff --git a/app.py b/app.py
--- a/app.py
+++ b/app.py
@@ -1,5 +1,6 @@
 def run(user_input):
-    return os.system("echo " + user_input)
+    password = "hunter2"
+    return os.system("echo " + user_input)' | reviewgate review
```

输出（Markdown）：

```
# Review Report
- Verdict: ❌ Request Changes
- Score: 40/100
- Findings: 2
| 🔴 critical | security | app.py:3 | Hardcoded credential |
| 🔴 critical | security | app.py:4 | Shell/eval sink ... |
```

### Python SDK

```python
from reviewgate.core.engine import ReviewEngine
from reviewgate.config import load_config

cfg = load_config("config.yaml")       # provider=mock 即可离线
engine = ReviewEngine(config=cfg)
result = engine.review_diff(diff_text, target="my-pr")
print(result.verdict, result.score, len(result.findings))
```

### Governance 巡检

```python
from reviewgate.git.factory import create_platform
from reviewgate.governance.sweeper import Sweeper

platform = create_platform(cfg)          # platform=github + token
sweeper = Sweeper(platform, repos=["owner/repo1", "owner/repo2"])
report = sweeper.sweep()                 # 每个 open PR 的 verdict/score + 瓶颈指标
```

---

## 规则目录（19 条）

| 分类 | 规则 | 严重度 |
|---|---|---|
| security | 硬编码密钥（AWS/GitHub/OpenAI/Slack/私钥/JWT…） | critical |
| security | SQL 注入（字符串拼接 SQL） | high |
| security | XSS（innerHTML / v-html / document.write） | high |
| security | 路径穿越（`../`、输入拼接路径） | high |
| security | 命令注入（os.system / shell=True / eval） | critical |
| security | 硬编码凭据（password/token=） | critical |
| quality | 复杂度（超长行、复合条件） | low |
| quality | 重复代码（同一行 ≥3 次） | low |
| quality | 裸 except | medium |
| quality | 魔法数字 | info |
| quality | TODO/FIXME | info |
| style | 命名（Python 驼峰） | info |
| style | 格式化（尾随空白/Tab） | info |
| style | 行超长 | info |
| testing | **CI 作弊**（skip/noqa/放松阈值） | high |
| testing | 测试缺失 | info |
| deps | 依赖未锁定 | medium |
| deps | 已知漏洞依赖 | high |
| performance | N+1 查询 | medium |

---

## 部署

```bash
# Docker
docker build -t reviewgate:latest .
docker run -p 8000:8000 reviewgate:latest

# docker-compose
docker compose up -d

# Kubernetes
kubectl apply -f deploy/k8s/

# Helm
helm install reviewgate deploy/helm/reviewgate
```

---

## 文档

完整文档见 [`docs/`](docs/index.md)：架构、快速开始、配置、Provider、规则、审查引擎、治理、报告、API 参考、CLI 参考、Web 控制台、Webhook、部署、Kubernetes、安全、FAQ。

---

## License

[Apache-2.0](LICENSE)

> 免责声明：本项目为独立实现，未与任何模型/平台厂商绑定。静态规则为启发式，仅供审查辅助，不构成安全审计结论。
