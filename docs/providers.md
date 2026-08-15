# LLM Provider

reviewgate 通过统一接口接入模型。所有 OpenAI 兼容端点用同一个适配器。

## OpenAI 兼容（`OPENAI_COMPAT_BASES`）

| Provider | 默认 base_url | 默认模型 |
|---|---|---|
| openai | https://api.openai.com/v1 | gpt-4o-mini |
| deepseek | https://api.deepseek.com/v1 | deepseek-chat |
| qwen | https://dashscope.aliyuncs.com/compatible-mode/v1 | qwen-plus |
| kimi | https://api.moonshot.cn/v1 | moonshot-v1-8k |
| glm | https://open.bigmodel.cn/api/paas/v4 | glm-4-flash |
| vllm | http://localhost:8000/v1 | Llama-3.1-8B |
| gpt | https://api.openai.com/v1 | gpt-4o-mini |

## 原生适配器

- **anthropic** — Claude（Messages API）
- **gemini** — Google Gemini
- **ollama** — 本地 Ollama

## 离线 mock

`provider: mock` 完全离线，用确定性静态扫描代替模型，适合 CI 冒烟、单测、演示。

## 自定义端点

任何 OpenAI 兼容网关都可以：设置 `base_url` 指向你的网关即可。

```yaml
provider: openai
base_url: https://my-gateway.example.com/v1
api_key: "sk-..."
model: my-model
```
