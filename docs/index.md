# reviewgate 文档

欢迎使用 reviewgate —— AI 代码审查与 PR 治理平台。

## 目录

| 文档 | 说明 |
|---|---|
| [快速开始](getting-started.md) | 安装、配置、第一次审查 |
| [架构](architecture.md) | 系统架构与数据流 |
| [配置](configuration.md) | 全部配置项与优先级 |
| [Provider](providers.md) | 支持的 LLM Provider |
| [规则](rules.md) | 19 条静态规则详解 |
| [审查引擎](review-engine.md) | 审查流水线原理 |
| [治理](governance.md) | PR 瓶颈治理与分析 |
| [报告](reports.md) | JSON/MD/HTML/SARIF 报告 |
| [API 参考](api-reference.md) | FastAPI 接口 |
| [CLI 参考](cli-reference.md) | 命令行用法 |
| [Web 控制台](web-console.md) | React 前端 |
| [Webhook](webhooks.md) | GitHub Webhook 接入 |
| [部署](deployment.md) | Docker/docker-compose |
| [Kubernetes](kubernetes.md) | K8s/Helm |
| [安全](security.md) | 安全策略与最佳实践 |
| [贡献](contributing.md) | 如何贡献 |
| [FAQ](faq.md) | 常见问题 |
| [术语表](glossary.md) | 术语解释 |

## 核心概念

reviewgate 解决的是「AI 时代代码审查瓶颈」：AI 生成代码的速度远超人类审查速度。它把审查拆成两条互补路径：

1. **静态规则**（确定性、零成本）—— 19 条规则扫出确定性问题
2. **LLM 审查**（语义理解、需要模型）—— 分块审查，发现「看起来对但实际错」的问题

两者合并后统一打分、裁决、出报告。
