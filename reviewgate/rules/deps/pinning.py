# -*- coding: utf-8 -*-
"""Flag unpinned / wildcard dependency versions."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_UNPINNED_RE = re.compile(r"(?i)(==[ \t]*[*]|>=[ \t]*[*]|\b(latest|master)\b|~[0-9]|[0-9]+[.]x)")


class PinningRule(Rule):
    id = "deps.pinning"
    category = "deps"
    severity = "medium"
    message = "Unpinned dependency"

    def check(self, fdiff):
        p = fdiff.path.lower()
        if not p.endswith(("requirements.txt", "pyproject.toml", "package.json",
                           "Pipfile", "setup.py", "setup.cfg")):
            return []
        out = []
        for line, content in added_lines(fdiff):
            if _UNPINNED_RE.search(content) and "poetry.lock" not in p:
                out.append(self._find(
                    fdiff, line, "Dependency not pinned to an exact version",
                    suggestion="Pin exact versions for reproducible builds.",
                    snippet=content.strip()))
        return out


PINNING = PinningRule()
