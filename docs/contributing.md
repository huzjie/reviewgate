# 贡献

见根目录 [CONTRIBUTING.md](../CONTRIBUTING.md) 与 [AGENTS.md](../AGENTS.md)。

快速摘要：

1. 内核保持零依赖（新依赖只进 `[full]`/`[api]` extras）
2. 新规则需配套测试
3. 提交前 `python -m compileall -q reviewgate && python -m pytest`
