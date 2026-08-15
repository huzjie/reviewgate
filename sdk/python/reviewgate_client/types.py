# -*- coding: utf-8 -*-
"""Client-side types (mirror the API response models)."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Finding:
    rule_id: str = ""
    category: str = "quality"
    severity: str = "info"
    file: str = ""
    line: int = 0
    message: str = ""
    suggestion: str = ""

    @classmethod
    def from_dict(cls, d):
        return cls(**{k: d.get(k, "") for k in
                      ("rule_id", "category", "severity", "file", "message", "suggestion")}
                   ) if d else cls()


@dataclass
class ReviewResult:
    target: str = ""
    provider: str = ""
    verdict: str = "approve"
    score: float = 100.0
    files: int = 0
    additions: int = 0
    deletions: int = 0
    findings: List[Finding] = field(default_factory=list)

    @classmethod
    def from_dict(cls, d):
        r = cls(
            target=d.get("target", ""), provider=d.get("provider", ""),
            verdict=d.get("verdict", "approve"), score=d.get("score", 100.0),
            files=d.get("files", 0), additions=d.get("additions", 0),
            deletions=d.get("deletions", 0),
        )
        r.findings = [Finding.from_dict(f) for f in d.get("findings", [])]
        return r
