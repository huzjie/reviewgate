# -*- coding: utf-8 -*-
"""Detect string-concatenated SQL (potential SQL injection)."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_SQL_RE = re.compile(r"(?i)(select|insert|update|delete|create|drop|alter|merge)[^;]*[+]")


class SqlInjectionRule(Rule):
    id = "security.sql_injection"
    category = "security"
    severity = "high"
    message = "String-built SQL may allow injection"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _SQL_RE.search(content):
                out.append(self._find(
                    fdiff, line, "SQL built via string concatenation/interpolation",
                    suggestion="Use parameterized queries / an ORM.", snippet=content.strip()))
        return out


SQL_INJECTION = SqlInjectionRule()
