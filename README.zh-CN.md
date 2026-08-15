# reviewgate — AI 代码审查与 PR 治理平台

AI 编码智能体没有消除软件交付的瓶颈，而是把瓶颈**从「写代码」转移到了「审代码」**。

`reviewgate` 是让团队跟得上 AI 产出速度的**审查与治理层**：多维 AI 代码审查 + PR 瓶颈治理 + 可插拔 LLM/Git 平台 + 四种报告 + 零依赖内核。

- **19 条静态规则**（含「CI 作弊」检测）
- **LLM 审查**（OpenAI 兼容 + Anthropic/Gemini/Ollama/mock）
- **PR 治理**（审查延迟、合并延迟、负载分布、打开/合并比、DORA 趋势）
- **FastAPI 控制面 + React 控制台 + Python/TS SDK**
- **Docker / K8s / Helm / CI + CodeQL**

快速开始：

```bash
pip install -e .                 # 核心零依赖
reviewgate doctor
reviewgate review --diff-file example.diff
reviewgate serve --port 8000     # 需 pip install -e ".[full]"
```

详见 [README.md](README.md) 与 [docs/](docs/index.md)。
