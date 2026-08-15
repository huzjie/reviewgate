# Changelog

## [0.1.0] — 2026-08-15

### Added
- Core review pipeline (differ → chunker → static rules → LLM review → aggregate → score/verdict)
- 19 static rules across 6 categories (incl. CI-gaming detection)
- LLM providers: mock, OpenAI-compatible (OpenAI/DeepSeek/Qwen/Kimi/GLM/vLLM/GPT), Anthropic, Gemini, Ollama
- Git platform adapters: local, GitHub, GitLab, Bitbucket
- PR governance: metrics, analytics, sweeper, load balancer, notifier, policies
- Report renderers: JSON, Markdown, HTML, SARIF
- FastAPI control plane (18 routes) + GitHub webhook (HMAC)
- CLI (`reviewgate`) with review/serve/rules/providers/doctor/sweep
- React web console + Python/TypeScript SDKs
- Docker, docker-compose, Kubernetes, Helm, CI, CodeQL
- Documentation set under `docs/`
