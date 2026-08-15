# -*- coding: utf-8 -*-
"""Detect hardcoded passwords/credentials in config-ish contexts."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_CRED_RE = re.compile(r"(?i)(password|passwd|pwd|secret|credential|token)[ \t]*[:=][ \t]*[^ \t]")
_SAFE_RE = re.compile(r"(?i)(example|placeholder|changeme|<[^>]+>)")


class HardcodedCredsRule(Rule):
    id = "security.hardcoded_creds"
    category = "security"
    severity = "critical"
    message = "Hardcoded credential"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _CRED_RE.search(content) and not _SAFE_RE.search(content):
                out.append(self._find(
                    fdiff, line, "Hardcoded credential in source",
                    suggestion="Use environment variables / secrets manager.",
                    snippet=content.strip()))
        return out


HARDCODED_CREDS = HardcodedCredsRule()
