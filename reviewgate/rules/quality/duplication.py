# -*- coding: utf-8 -*-
"""Detect duplicated added lines within a file (copy-paste smell)."""
from __future__ import annotations

from collections import Counter

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines


class DuplicationRule(Rule):
    id = "quality.duplication"
    category = "quality"
    severity = "low"
    message = "Duplicated code line"

    def check(self, fdiff):
        out = []
        counts = Counter(c.strip() for _, c in added_lines(fdiff) if len(c.strip()) > 8)
        dupes = {c for c, n in counts.items() if n >= 3}
        for line, content in added_lines(fdiff):
            if content.strip() in dupes:
                out.append(self._find(
                    fdiff, line, "Repeated identical line (>= 3x)",
                    suggestion="Extract a helper and deduplicate.", snippet=content.strip()))
        return out


DUPLICATION = DuplicationRule()
