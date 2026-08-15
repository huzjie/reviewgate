# -*- coding: utf-8 -*-
"""Detect trailing whitespace and tab indentation."""
from __future__ import annotations

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines


class FormattingRule(Rule):
    id = "style.formatting"
    category = "style"
    severity = "info"
    message = "Formatting issue"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if content != content.rstrip():
                out.append(self._find(
                    fdiff, line, "Trailing whitespace",
                    suggestion="Trim trailing whitespace.", severity="info", confidence=0.9))
            if content.startswith("\t"):
                out.append(self._find(
                    fdiff, line, "Tab indentation",
                    suggestion="Use spaces.", severity="info", confidence=0.9))
        return out


FORMATTING = FormattingRule()
