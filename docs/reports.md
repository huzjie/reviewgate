# 报告

reviewgate 支持四种报告格式。

## JSON

结构化，适合程序消费。

```bash
reviewgate review --diff-file x.diff --format json
```

## Markdown

适合贴在 PR 评论 / 聊天工具。

```bash
reviewgate review --diff-file x.diff --format markdown
```

## HTML

自包含单文件，适合浏览器查看。

```bash
reviewgate review --diff-file x.diff --format html --output report.html
```

## SARIF

可上传 GitHub Code Scanning。

```bash
reviewgate review --diff-file x.diff --format sarif --output report.sarif
```

## 编程方式

```python
from reviewgate.report.renderer import render_report, write_report

html = render_report(result, "html")
write_report(result, "reports/review.html", "html")
```
