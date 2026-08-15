# -*- coding: utf-8 -*-
"""Detect XSS-prone sinks (innerHTML / dangerouslySetInnerHTML)."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_XSS_RE = re.compile(
    r"(innerHTML[ \t]*=|dangerouslySetInnerHTML|document[.]write[(]|"
    r"insertAdjacentHTML[(]|v-html=|evaluate[(])",
)


class XssRule(Rule):
    id = "security.xss"
    category = "security"
    severity = "high"
    message = "XSS-prone sink detected"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _XSS_RE.search(content):
                out.append(self._find(
                    fdiff, line, "Unsanitized HTML sink (XSS risk)",
                    suggestion="Sanitize input or use a safe templating API.",
                    snippet=content.strip()))
        return out


XSS = XssRule()
