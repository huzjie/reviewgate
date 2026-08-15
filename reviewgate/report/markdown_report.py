# -*- coding: utf-8 -*-
"""Markdown report renderer."""
from __future__ import annotations

from .base import sort_findings

_EMOJI = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🔵", "info": "⚪"}
_VERDICT = {"approve": "✅ Approve", "comment": "💬 Comment", "request_changes": "❌ Request Changes"}


def render(result) -> str:
    lines = []
    lines.append("# Review Report")
    lines.append("")
    lines.append("- **Target**: " + str(result.target))
    lines.append("- **Provider**: " + str(result.provider))
    lines.append("- **Verdict**: " + _VERDICT.get(result.verdict, result.verdict))
    lines.append("- **Score**: " + str(result.score) + "/100")
    lines.append("- **Files**: " + str(result.files) + " (+" + str(result.additions)
                 + "/-" + str(result.deletions) + ")")
    lines.append("- **Findings**: " + str(len(result.findings)))
    if result.summary:
        lines.append("")
        lines.append("> " + result.summary)
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    if not result.findings:
        lines.append("No findings. 🎉")
        return "\n".join(lines)
    lines.append("| Severity | Category | File | Line | Message |")
    lines.append("|---|---|---|---|---|")
    for f in sort_findings(result.findings):
        lines.append("| " + _EMOJI.get(f.severity, "⚪") + " " + f.severity
                     + " | " + f.category + " | " + str(f.file) + ":" + str(f.line)
                     + " | " + str(f.line) + " | " + (f.message or "").replace("|", "/") + " |")
    return "\n".join(lines)
