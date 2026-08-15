# -*- coding: utf-8 -*-
"""Detect shell command construction from untrusted input."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_CMD_RE = re.compile(
    r"(os[.]system[(]|subprocess[.](call|run|Popen)[(]|shell[ \t]*=[ \t]*True|"
    r"eval[(]|exec[(]|child_process[.]exec[(])",
)


class CommandInjectionRule(Rule):
    id = "security.command_injection"
    category = "security"
    severity = "critical"
    message = "Potential command injection"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _CMD_RE.search(content):
                out.append(self._find(
                    fdiff, line, "Shell/eval sink with untrusted input",
                    suggestion="Use subprocess with arg lists (no shell), or shlex.quote.",
                    snippet=content.strip()))
        return out


COMMAND_INJECTION = CommandInjectionRule()
