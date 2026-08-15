# -*- coding: utf-8 -*-
"""Compute a 0-100 quality score from findings severity."""
from __future__ import annotations

from typing import List

from ..schema import Finding

_WEIGHT = {"critical": 40, "high": 20, "medium": 8, "low": 2, "info": 0}


def score_findings(findings: List[Finding]) -> float:
    if not findings:
        return 100.0
    penalty = 0.0
    for f in findings:
        w = _WEIGHT.get(f.severity, 1)
        penalty += w * min(f.confidence, 1.0)
    return round(max(0.0, 100.0 - penalty), 2)


def verdict_for(score: float, critical_count: int, high_count: int) -> str:
    if critical_count > 0:
        return "request_changes"
    if high_count > 0:
        return "request_changes"
    if score < 70:
        return "request_changes"
    if score < 90:
        return "comment"
    return "approve"
