# -*- coding: utf-8 -*-
"""Detect obvious N+1 / nested-query patterns in hot paths."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_N1_RE = re.compile(r"for[ \t]+.+[ \t]+in[ \t]+.+:$", re.IGNORECASE)


class HotPathRule(Rule):
    id = "performance.hot_path"
    category = "performance"
    severity = "info"
    message = "Potential N+1 pattern"

    def check(self, fdiff):
        out = []
        lines = added_lines(fdiff)
        for i, (line, content) in enumerate(lines):
            if _N1_RE.search(content):
                for j in range(i + 1, min(i + 5, len(lines))):
                    inner = lines[j][1]
                    if re.search(r"(query|find|get[(]|select|fetch|http|request|await)",
                                 inner, re.I) and inner[:1] in (" ", "\t"):
                        out.append(self._find(
                            fdiff, line, "Possible N+1 query inside a loop",
                            suggestion="Batch the query outside the loop.",
                            snippet=content.strip(), severity="medium", confidence=0.5))
                        break
        return out


HOT_PATH = HotPathRule()
