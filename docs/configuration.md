# 配置

reviewgate 使用 `config.yaml`（默认）或环境变量。配置优先级：**环境变量 > config.yaml > 默认值**。

## 完整配置项

| 键 | 默认 | 说明 |
|---|---|---|
| `provider` | mock | LLM Provider 名称 |
| `api_key` | "" | LLM API Key |
| `base_url` | "" | 覆盖 Provider 默认 base_url |
| `model` | "" | 覆盖默认模型 |
| `max_tokens` | 2048 | 单次 LLM 最大输出 token |
| `temperature` | 0.1 | 采样温度（审查建议低） |
| `chunk_lines` | 2000 | 每个 chunk 的最大行数 |
| `rules.enabled` | [] | 启用的规则 id（空=全部） |
| `rules.categories` | [] | 启用的分类（空=全部） |
| `rules.severity_min` | low | 最低严重度 |
| `git.platform` | local | local/github/gitlab/bitbucket |
| `git.token` | "" | Git 平台 token |
| `git.base_url` | "" | 自托管 API URL |
| `git.repo_dir` | . | local 平台的仓库目录 |
| `output` | reports | 报告输出目录 |
| `webhook_secret` | "" | GitHub webhook 签名密钥 |
| `review.fail_on` | critical | 裁决门槛 |

## 环境变量

| 变量 | 对应配置 |
|---|---|
| `REVIEWGATE_PROVIDER` | provider |
| `REVIEWGATE_API_KEY` | api_key |
| `REVIEWGATE_BASE_URL` | base_url |
| `REVIEWGATE_MODEL` | model |
| `REVIEWGATE_WEBHOOK_SECRET` | webhook_secret |
| `REVIEWGATE_API_KEY` | API 鉴权密钥 |
| `GITHUB_TOKEN` | git.token |
