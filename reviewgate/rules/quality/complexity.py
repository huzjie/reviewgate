# -*- coding: utf-8 -*-
"""Heuristic complexity checks (long functions, compound conditions)."""
from __future__ import annotations

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines


class ComplexityRule(Rule):
    id = "quality.complexity"
    category = "quality"
    severity = "low"
    message = "High complexity indicator"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if len(content.rstrip()) > 200:
                out.append(self._find(
                    fdiff, line, "Line exceeds 200 chars — hard to review/maintain",
                    suggestion="Break into smaller expressions.", snippet=content[:80] + "..."))
            s = content.lstrip()
            if s.startswith("if ") and " and " in content and " or " in content:
                out.append(self._find(
                    fdiff, line, "Compound boolean condition",
                    suggestion="Extract a named predicate.", snippet=content.strip()))
        return out


COMPLEXITY = ComplexityRule()
