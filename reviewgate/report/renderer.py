# -*- coding: utf-8 -*-
"""Report renderer dispatcher."""
from __future__ import annotations

from pathlib import Path

from ..exceptions import ReportError
from . import json_report, markdown_report, html_report, sarif_report

SUPPORTED_FORMATS = ("json", "md", "markdown", "html", "sarif")

_RENDERERS = {
    "json": json_report.render,
    "md": markdown_report.render,
    "markdown": markdown_report.render,
    "html": html_report.render,
    "sarif": sarif_report.render,
}


def render_report(result, fmt: str = "markdown") -> str:
    key = fmt.lower()
    if key not in _RENDERERS:
        raise ReportError("unsupported format: " + fmt + " (supported: "
                          + ", ".join(SUPPORTED_FORMATS) + ")")
    return _RENDERERS[key](result)


def write_report(result, path: str, fmt: str = "markdown") -> str:
    content = render_report(result, fmt)
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return str(p)
