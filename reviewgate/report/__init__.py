# -*- coding: utf-8 -*-
"""Report generation: JSON / Markdown / HTML / SARIF."""
from .renderer import render_report, SUPPORTED_FORMATS

__all__ = ["render_report", "SUPPORTED_FORMATS"]
