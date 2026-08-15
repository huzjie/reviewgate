# -*- coding: utf-8 -*-
"""Flag obvious non-PEP8 naming (camelCase in Python)."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_CAMEL_RE = re.compile(r"^[ \t]*(def|class)?[ \t]*([a-z][a-z0-9]*[A-Z][A-Za-z0-9]*)[ \t]*[=(:]")


class NamingRule(Rule):
    id = "style.naming"
    category = "style"
    severity = "info"
    message = "Naming convention"

    def check(self, fdiff):
        if not fdiff.path.endswith(".py"):
            return []
        out = []
        for line, content in added_lines(fdiff):
            m = _CAMEL_RE.match(content)
            if m and m.group(1) != "class":
                out.append(self._find(
                    fdiff, line, "camelCase identifier in Python",
                    suggestion="Use snake_case per PEP 8.", snippet=content.strip(),
                    severity="info", confidence=0.5))
        return out


NAMING = NamingRule()
