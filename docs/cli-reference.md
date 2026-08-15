# CLI 参考

## 全局

```bash
reviewgate [--config config.yaml] <command> [options]
reviewgate --version
```

## review — 审查 diff

```bash
reviewgate review --diff "..."                 # 内联 diff
reviewgate review --diff-file example.diff     # 从文件读
reviewgate review                               # 从 stdin 读
reviewgate review --target "PR #123" --format html --output r.html
reviewgate review --no-llm                     # 只跑静态规则
```

## rules / providers

```bash
reviewgate rules       # 列出 19 条规则
reviewgate providers   # 列出 Provider
```

## serve — 控制面

```bash
reviewgate serve --host 0.0.0.0 --port 8000
```

## doctor — 环境自检

```bash
reviewgate doctor
```

## sweep — 治理巡检

```bash
reviewgate sweep --repos "owner/repo1,owner/repo2"
```
