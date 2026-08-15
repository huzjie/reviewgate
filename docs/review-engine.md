# 审查引擎

## 流水线

1. **parse**（`differ.py`）：把 unified diff 解析为 `FileDiff` 列表
2. **chunk**（`chunker.py`）：按 `chunk_lines`（默认 2000 行）分块
3. **static**（`analyzer.py` + `rules/`）：19 条规则扫出确定性问题
4. **llm**（`providers/`）：每个 chunk 交给模型审查，返回结构化 JSON findings
5. **aggregate**（`aggregator.py`）：合并去重（rule_id+file+line+message）
6. **score**（`scorer.py`）：按严重度加权扣分
7. **verdict**（`scorer.py`）：approve / comment / request_changes

## 评分

| 严重度 | 权重 |
|---|---|
| critical | 40 |
| high | 20 |
| medium | 8 |
| low | 2 |
| info | 0 |

`score = max(0, 100 - Σ(weight × confidence))`

## 裁决

- 有 critical 或 high → `request_changes`
- score < 70 → `request_changes`
- score < 90 → `comment`
- 否则 → `approve`

## Finding 结构

每条 finding：`rule_id`、`category`、`severity`、`file`、`line`、`message`、`suggestion`、`snippet`、`confidence`、`source`（static/llm）。
