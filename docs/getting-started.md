# 快速开始

## 1. 环境要求

- Python 3.9+
- （可选）Node.js 20+ 用于 Web 控制台
- （可选）Docker

## 2. 安装

```bash
git clone https://github.com/huzjie/reviewgate.git
cd reviewgate

# 核心（零依赖）
pip install -e .

# 完整（含 FastAPI）
pip install -e ".[full]"
```

## 3. 配置

```bash
cp config.example.yaml config.yaml
```

编辑 `config.yaml`，关键项：

```yaml
provider: deepseek        # 换成你的 provider
api_key: "sk-..."         # 你的 API Key
model: deepseek-chat
```

或使用环境变量：

```bash
export REVIEWGATE_PROVIDER=deepseek
export REVIEWGATE_API_KEY=sk-...
```

## 4. 第一次审查（离线，无需 API Key）

```bash
reviewgate doctor
reviewgate rules
reviewgate review --diff-file /path/to/example.diff
```

## 5. 启动控制面

```bash
reviewgate serve --port 8000
```

打开 http://localhost:8000/docs 查看 API 文档。

## 6. 生成 SARIF 上传到 GitHub Code Scanning

```bash
reviewgate review --diff-file example.diff --format sarif --output report.sarif
```
