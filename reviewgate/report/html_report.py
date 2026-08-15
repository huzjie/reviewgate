# -*- coding: utf-8 -*-
"""Self-contained HTML report renderer."""
from __future__ import annotations

from .base import sort_findings
from .templates import HTML_TEMPLATE


def render(result) -> str:
    rows = []
    for f in sort_findings(result.findings):
        rows.append(
            "<tr>"
            "<td class='sev sev-" + f.severity + "'>" + f.severity + "</td>"
            "<td>" + f.category + "</td>"
            "<td>" + f.file + ":" + str(f.line) + "</td>"
            "<td>" + (f.message or "") + "</td>"
            "<td>" + (f.suggestion or "") + "</td>"
            "</tr>"
        )
    body = HTML_TEMPLATE
    body = body.replace("{{TARGET}}", str(result.target))
    body = body.replace("{{VERDICT}}", str(result.verdict))
    body = body.replace("{{SCORE}}", str(result.score))
    body = body.replace("{{FILES}}", str(result.files))
    body = body.replace("{{ADD}}", str(result.additions))
    body = body.replace("{{DEL}}", str(result.deletions))
    body = body.replace("{{COUNT}}", str(len(result.findings)))
    body = body.replace("{{ROWS}}", "\n".join(rows))
    return body
