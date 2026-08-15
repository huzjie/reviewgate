# -*- coding: utf-8 -*-
"""Flag suspicious magic numbers in code (lightweight heuristic)."""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_NUM_RE = re.compile(r"(?:^|[^0-9])(4096|8192|16384|65536|86400|100000|99999)(?:$|[^0-9])")


class MagicNumberRule(Rule):
    id = "quality.magic_number"
    category = "quality"
    severity = "info"
    message = "Magic number"

    def check(self, fdiff):
        out = []
        for line, content in added_lines(fdiff):
            if _NUM_RE.search(content) and "=" not in content.split("#")[0]:
                out.append(self._find(
                    fdiff, line, "Magic number used inline",
                    suggestion="Extract a named constant.", snippet=content.strip(),
                    severity="info", confidence=0.6))
        return out


MAGIC_NUMBER = MagicNumberRule()
