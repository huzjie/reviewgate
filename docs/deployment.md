# 部署

## Docker

```bash
docker build -t reviewgate:latest .
docker run -p 8000:8000 \
  -e REVIEWGATE_PROVIDER=deepseek \
  -e REVIEWGATE_API_KEY=sk-... \
  reviewgate:latest
```

## docker-compose

```bash
cp config.example.yaml config.yaml
docker compose up -d
```

## 生产建议

- 通过环境变量注入密钥，不要把 `api_key` 写进镜像
- 挂载 `reports/` 目录持久化报告
- 使用反向代理终止 TLS
