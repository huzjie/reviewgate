# -*- coding: utf-8 -*-
"""Detect overlong lines."""
from __future__ import annotations

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

MAX_LINE = 120


class LineLengthRule(Rule):
    id = "style.line_length"
    category = "style"
    severity = "info"
    message = "Line too long"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if len(content) > MAX_LINE and "http" not in content:
                out.append(self._find(
                    fdiff, line, "Line exceeds " + str(MAX_LINE) + " chars",
                    suggestion="Wrap the line.", severity="info", confidence=0.7))
        return out


LINE_LENGTH = LineLengthRule()
