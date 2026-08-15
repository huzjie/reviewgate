# -*- coding: utf-8 -*-
"""Detect path-traversal risks (unchecked user input in paths)."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines


class PathTraversalRule(Rule):
    id = "security.path_traversal"
    category = "security"
    severity = "high"
    message = "Potential path traversal"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            has_dotdot = "../" in content or "..\\" in content
            has_join_with_input = ("os.path.join" in content or "path.join" in content) and \
                re.search(r"(request|params|input|user|filename|upload)", content, re.I)
            if has_dotdot or has_join_with_input:
                out.append(self._find(
                    fdiff, line, "Unvalidated path built from input",
                    suggestion="Resolve against a safe root and reject '..' segments.",
                    snippet=content.strip()))
        return out


PATH_TRAVERSAL = PathTraversalRule()
