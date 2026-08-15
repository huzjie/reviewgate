# 架构

## 总览

```
 git diff / PR diff
        │
        ▼
   ┌──────────────┐     ┌─────────────────┐
   │    differ    │────▶│     chunker      │
   │ 解析 unified  │     │ 大 diff 分块     │
   └──────────────┘     └───────┬─────────┘
                                 │ chunks
        ┌────────────────────────┼───────────────────┐
        ▼                        ▼                   ▼
  ┌─────────────┐        ┌──────────────┐    ┌──────────────┐
  │ static rules │        │ LLM provider │    │  LLM provider │
  │ (19 条规则)   │        │   chunk 1    │    │   chunk N     │
  └─────────────┘        └──────────────┘    └──────────────┘
        │                        │                   │
        └────────────┬───────────┴───────────────────┘
                     ▼
              ┌──────────────┐
              │  aggregator  │  去重、合并 findings
              └──────────────┘
                     ▼
              ┌──────────────┐
              │    scorer    │  0-100 分
              └──────────────┘
                     ▼
              ┌──────────────┐
              │   verdict    │  approve/comment/request_changes
              └──────────────┘
                     ▼
              ┌──────────────┐
              │   reports    │  json/md/html/sarif
              └──────────────┘
```

## 模块

| 模块 | 职责 |
|---|---|
| `core/differ.py` | 解析 unified diff 为 `FileDiff` |
| `core/chunker.py` | 大 diff 按行数分块，避免超 token |
| `core/analyzer.py` | 只跑静态规则的轻量分析器 |
| `core/engine.py` | 端到端编排：解析→分块→静态+LLM→聚合 |
| `core/aggregator.py` | 合并多个 ReviewResult，去重 |
| `core/scorer.py` | 按严重度权重算分 |
| `core/prompts.py` | LLM 审查提示词模板 |
| `rules/` | 六类静态规则 |
| `providers/` | LLM Provider |
| `git/` | Git 平台适配器 |
| `governance/` | PR 治理 |
| `report/` | 报告渲染 |
| `api/` | FastAPI 控制面 |
| `cli.py` | 命令行 |

## 设计原则

1. **内核零依赖**：`core`、`rules`、`providers`、`git`、`governance`、`report` 全部只依赖标准库，`mock` 模式离线可跑。
2. **可插拔**：Provider、Git 平台、规则、报告格式都通过注册表/工厂扩展。
3. **确定性优先**：静态规则先行，LLM 兜底语义判断。
4. **审查可审计**：每条 finding 带 rule_id、file、line、confidence、source（static/llm）。
