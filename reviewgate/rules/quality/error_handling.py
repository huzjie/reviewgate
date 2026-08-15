# -*- coding: utf-8 -*-
"""Detect bare except (swallowed exceptions)."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_BARE_RE = re.compile(r"^[ \t]*except[ \t]*:[ \t]*(#.*)?$")


class ErrorHandlingRule(Rule):
    id = "quality.error_handling"
    category = "quality"
    severity = "medium"
    message = "Poor exception handling"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _BARE_RE.match(content):
                out.append(self._find(
                    fdiff, line, "Bare `except:` swallows every exception",
                    suggestion="Catch specific exceptions.", snippet=content.strip()))
        return out


ERROR_HANDLING = ErrorHandlingRule()
