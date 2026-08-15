# -*- coding: utf-8 -*-
"""Static analyzer — runs the rule set over parsed diffs."""
from __future__ import annotations

from ..rules.registry import get_rules
from ..rules.base import run_rules
from ..schema import Finding, ReviewResult
from .scorer import score_findings, verdict_for


class StaticAnalyzer:
    """Runs static rules and produces a partial ReviewResult."""

    def __init__(self, categories=None, enabled=None, severity_min="low"):
        self.rules = get_rules(categories, enabled, severity_min)

    def analyze(self, files, target=""):
        findings = run_rules(files, self.rules)
        additions = sum(f.additions for f in files)
        deletions = sum(f.deletions for f in files)
        score = score_findings(findings)
        critical = sum(1 for f in findings if f.severity == "critical")
        high = sum(1 for f in findings if f.severity == "high")
        verdict = verdict_for(score, critical, high)
        return ReviewResult(
            target=target, provider="static", files=len(files),
            additions=additions, deletions=deletions, findings=findings,
            score=score, verdict=verdict,
            summary="Static analysis: " + str(len(findings)) + " finding(s).",
        )
