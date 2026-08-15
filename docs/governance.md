# PR 治理

reviewgate 的治理层回答「团队是不是已经被 AI 产出的 PR 淹没了」。

## 核心指标（`compute_metrics`）

| 指标 | 说明 |
|---|---|
| open_count | 打开的 PR 数 |
| merged_count | 已合并 PR 数 |
| **open_to_merge_ratio** | 打开/合并比，>1 说明积压 |
| avg_merge_latency_hours | 平均合并延迟 |
| review_load_by_author | 各作者的 PR 负载 |
| stale_prs | 超过 7 天无活动的 PR |

## 编码主导 vs 审查主导

- `open_to_merge_ratio` 稳定接近 1 → **审查主导**（健康）
- 比例持续上升 → **编码主导**（积压，需增加审查容量）

## 五高收益检查点（对标 GitHub）

| 检查点 | reviewgate 实现 |
|---|---|
| CI 作弊 | `testing.ci_gaming` 规则 |
| 重复造轮子 | `quality.duplication` + LLM 审查 |
| 幻觉式正确 | LLM 审查（语义级） |
| Agent 幽灵 PR | `stale_prs` + 治理巡检 |
| 未消毒输入 | `security.xss` / `command_injection` + LLM |

## 巡检（Sweeper）

```python
from reviewgate.git.factory import create_platform
from reviewgate.governance.sweeper import Sweeper

sweeper = Sweeper(platform, repos=["owner/repo"])
report = sweeper.sweep()   # 每个 open PR 的 verdict/score + 指标
```

## 负载均衡（`assign_reviewers`）

按当前负载把 PR 分配给审查者，避免单点过载。

## 策略（`evaluate_policies`）

内置策略：`no-critical`、`score>=70`、`no-ci-gaming`。
