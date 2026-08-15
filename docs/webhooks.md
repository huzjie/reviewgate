# Webhook

reviewgate 支持 GitHub webhook（带 HMAC-SHA256 签名校验）。

## 配置

1. 在 GitHub 仓库 → Settings → Webhooks → Add webhook
2. Payload URL：`https://<你的域名>/webhook/github`
3. Content type：`application/json`
4. Secret：与 `REVIEWGATE_WEBHOOK_SECRET` 一致
5. 勾选 `Pull requests` 事件

## 签名校验

请求头 `X-Hub-Signature-256` 与 body 的 HMAC-SHA256 比对，不匹配返回 401。

## 事件

当前处理 `pull_request` / `pull_request_target`。收到事件后可接入 `ReviewEngine` 自动审查并在 PR 上评论（通过 `git/github.py::comment`）。
