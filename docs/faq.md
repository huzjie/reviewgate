# FAQ

**Q: 内核真的零依赖吗？**
A: 是。`core`/`rules`/`providers`/`git`/`governance`/`report` 只用标准库，`mock` 模式离线可跑。FastAPI 控制面是可选 extra。

**Q: 没有 API Key 能用吗？**
A: 能。`provider: mock` 完全离线，跑静态规则。

**Q: 支持自托管模型吗？**
A: 支持。`vllm`（OpenAI 兼容）或 `ollama` 原生适配器。

**Q: 如何接入我的 GitLab？**
A: `git.platform: gitlab` + `git.token`，`base_url` 填你的 GitLab 实例。

**Q: 审查一个超大 PR 会超 token 吗？**
A: 不会。`chunker.py` 按 `chunk_lines` 分块，逐块审查后聚合。

**Q: 能自动在 PR 上评论吗？**
A: 能。`review.auto_comment: true` + Git 平台 token，通过 `git/github.py::comment` 发评论。
