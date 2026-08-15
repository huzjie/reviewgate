# 安全

## reviewgate 自身的安全

- 发现的密钥只存在内存中的 finding message/snippet，不落盘
- Webhook 带 HMAC-SHA256 签名校验
- API 支持 `X-API-Key` 鉴权
- 内核零依赖，攻击面小

## 审查时的安全建议

- 不要把包含敏感代码片段的报告提交到公开仓库
- SARIF 上传到 GitHub Code Scanning 前确认脱敏
- `api_key` 一律用环境变量或密钥管理器

## 漏洞上报

见 [SECURITY.md](../SECURITY.md)。
