# -*- coding: utf-8 -*-
"""HTML template for the self-contained report."""
from __future__ import annotations

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>reviewgate report — {{TARGET}}</title>
<style>
:root { color-scheme: light; }
body { font-family: -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif;
       margin: 0; background: #f6f8fa; color: #24292f; }
header { background: #24292f; color: #fff; padding: 24px 32px; }
header h1 { margin: 0; font-size: 22px; }
.meta { display: flex; flex-wrap: wrap; gap: 16px; margin: 16px 0; }
.card { background: #fff; border: 1px solid #d0d7de; border-radius: 6px;
        padding: 16px 20px; min-width: 140px; }
.card .k { font-size: 12px; color: #57606a; text-transform: uppercase; }
.card .v { font-size: 24px; font-weight: 600; }
.verdict-approve .v { color: #1a7f37; }
.verdict-request_changes .v { color: #cf222e; }
main { padding: 24px 32px; }
table { width: 100%; border-collapse: collapse; background: #fff; }
th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid #d0d7de;
         font-size: 14px; vertical-align: top; }
th { background: #f6f8fa; position: sticky; top: 0; }
.sev { font-weight: 600; text-transform: uppercase; font-size: 12px; }
.sev-critical { color: #cf222e; }
.sev-high { color: #d1242f; }
.sev-medium { color: #9a6700; }
.sev-low { color: #0969da; }
.sev-info { color: #57606a; }
</style>
</head>
<body>
<header><h1>reviewgate · review report</h1></header>
<main>
<div class="meta">
  <div class="card"><div class="k">Target</div><div class="v">{{TARGET}}</div></div>
  <div class="card verdict-{{VERDICT}}"><div class="k">Verdict</div><div class="v">{{VERDICT}}</div></div>
  <div class="card"><div class="k">Score</div><div class="v">{{SCORE}}/100</div></div>
  <div class="card"><div class="k">Files</div><div class="v">{{FILES}}</div></div>
  <div class="card"><div class="k">+{{ADD}} / -{{DEL}}</div><div class="v">diff</div></div>
  <div class="card"><div class="k">Findings</div><div class="v">{{COUNT}}</div></div>
</div>
<table>
<thead><tr><th>Severity</th><th>Category</th><th>Location</th><th>Message</th><th>Suggestion</th></tr></thead>
<tbody>
{{ROWS}}
</tbody>
</table>
</main>
</body>
</html>"""
