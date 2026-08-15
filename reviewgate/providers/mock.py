# -*- coding: utf-8 -*-
"""Offline mock provider — deterministic static findings (no network)."""
from __future__ import annotations

import json
import re

from ..schema import Finding
from ..utils.secrets import scan_line
from .base import ChatMessage, LLMProvider

_TODO_RE = re.compile(r"(?i)\b(TODO|FIXME|HACK|XXX)\b")
_BARE_EXCEPT_RE = re.compile(r"^[ \t]*except[ \t]*:")
_SKIP_RE = re.compile(r"(?i)([.]skip[(]|it[.]skip|test[.]skip|xdescribe|xit[(]|@pytest[.]mark[.]skip|t[.]skip)")


class MockProvider(LLMProvider):
    """Deterministic offline reviewer — scans the diff for well-known smells."""

    name = "mock"

    def complete(self, messages, *, max_tokens=2048, temperature=0.1, json_mode=False):
        chunk = "\n".join(m.content for m in messages if m.role == "user")
        findings = self._scan(chunk)
        return json.dumps([f.to_dict() for f in findings], ensure_ascii=False)

    def _scan(self, chunk):
        findings = []
        lines = chunk.splitlines()
        for idx, line in enumerate(lines, start=1):
            for name, val in scan_line(line):
                findings.append(Finding(
                    rule_id="security.secrets", category="security", severity="critical",
                    line=idx, message="Hardcoded secret detected: " + name,
                    suggestion="Move the secret to an environment variable or secret manager.",
                    snippet=line.strip(), confidence=0.95, source="static",
                ))
            if _TODO_RE.search(line):
                findings.append(Finding(
                    rule_id="quality.todo", category="quality", severity="low",
                    line=idx, message="TODO/FIXME marker left in code",
                    suggestion="Track it or resolve it before merge.", snippet=line.strip(),
                ))
            if _BARE_EXCEPT_RE.match(line):
                findings.append(Finding(
                    rule_id="quality.error_handling", category="quality", severity="medium",
                    line=idx, message="Bare `except:` swallows all exceptions",
                    suggestion="Catch a specific exception type.", snippet=line.strip(),
                ))
            if _SKIP_RE.search(line):
                findings.append(Finding(
                    rule_id="testing.ci_gaming", category="testing", severity="high",
                    line=idx, message="Test skip marker introduced",
                    suggestion="Avoid weakening the test suite; fix or remove the test.",
                    snippet=line.strip(), confidence=0.9,
                ))
        return findings
