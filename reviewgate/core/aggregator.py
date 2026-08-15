# -*- coding: utf-8 -*-
"""Merge per-chunk review outputs into a single ReviewResult."""
from __future__ import annotations

from typing import List

from ..schema import Finding, ReviewResult
from .scorer import score_findings, verdict_for


def aggregate(results: List[ReviewResult], target: str = "", provider: str = "mock") -> ReviewResult:
    """Merge chunk results, deduplicate findings, recompute score/verdict."""
    if not results:
        return ReviewResult(target=target, provider=provider)

    seen = set()
    findings: List[Finding] = []
    files = additions = deletions = 0
    summaries: List[str] = []

    for r in results:
        files += r.files
        additions += r.additions
        deletions += r.deletions
        if r.summary:
            summaries.append(r.summary)
        for f in r.findings:
            key = (f.rule_id, f.file, f.line, f.message[:80])
            if key in seen:
                continue
            seen.add(key)
            findings.append(f)

    score = score_findings(findings)
    critical = sum(1 for f in findings if f.severity == "critical")
    high = sum(1 for f in findings if f.severity == "high")
    verdict = verdict_for(score, critical, high)

    return ReviewResult(
        target=target or (results[0].target if results else ""),
        provider=provider,
        files=files,
        additions=additions,
        deletions=deletions,
        findings=findings,
        score=score,
        verdict=verdict,
        summary="\n\n".join(summaries),
    )
