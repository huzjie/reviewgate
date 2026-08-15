# -*- coding: utf-8 -*-
"""Detect hardcoded secrets in added lines."""
from __future__ import annotations

from ...schema import FileDiff, Finding
from ...utils.secrets import scan_line
from ..base import Rule, added_lines


class SecretsRule(Rule):
    id = "security.secrets"
    category = "security"
    severity = "critical"
    message = "Hardcoded secret detected"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            for name, val in scan_line(content):
                out.append(self._find(
                    fdiff, line, "Hardcoded secret (" + name + ")",
                    suggestion="Move to an environment variable / secret manager and rotate.",
                    snippet=content.strip(), confidence=0.95))
        return out


SECRETS = SecretsRule()
