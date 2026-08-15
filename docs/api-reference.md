# API 参考

启动：`reviewgate serve --port 8000`。Swagger：`/docs`。

## 端点

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | /healthz | 健康检查 |
| GET | /readyz | 就绪检查 |
| GET | /version | 版本 |
| POST | /review | 审查 diff |
| GET | /rules | 列出规则 |
| GET | /providers | 列出 Provider |
| GET | /governance/metrics | 治理指标 |
| POST | /governance/policies | 策略评估 |
| POST | /webhook/github | GitHub webhook |

## POST /review

```json
{
  "diff": "diff --git ...",
  "target": "my-pr",
  "use_llm": true
}
```

响应：

```json
{
  "target": "my-pr",
  "verdict": "request_changes",
  "score": 72.5,
  "files": 3,
  "findings": [ { "rule_id": "...", "severity": "high", "file": "...", "line": 10, "message": "..." } ]
}
```

## 鉴权

设置 `REVIEWGATE_API_KEY` 后，所有请求需带 `X-API-Key` 头。
