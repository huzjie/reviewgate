# -*- coding: utf-8 -*-
"""Detect TODO/FIXME/HACK/XXX markers."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_TODO_RE = re.compile(r"(?i)\b(TODO|FIXME|HACK|XXX|WORKAROUND)\b")


class TodoRule(Rule):
    id = "quality.todo"
    category = "quality"
    severity = "info"
    message = "TODO marker"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _TODO_RE.search(content):
                out.append(self._find(
                    fdiff, line, "TODO/FIXME marker left in code",
                    suggestion="Track in an issue tracker.", snippet=content.strip(),
                    severity="info", confidence=0.8))
        return out


TODO = TodoRule()
