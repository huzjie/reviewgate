# -*- coding: utf-8 -*-
from reviewgate.core.scorer import score_findings, verdict_for
from reviewgate.schema import Finding


def test_no_findings():
    assert score_findings([]) == 100.0


def test_critical_penalty():
    f = Finding(severity="critical", confidence=1.0)
    assert score_findings([f]) == 60.0


def test_verdicts():
    assert verdict_for(100, 0, 0) == "approve"
    assert verdict_for(80, 0, 0) == "comment"
    assert verdict_for(60, 0, 0) == "request_changes"
    assert verdict_for(100, 1, 0) == "request_changes"
    assert verdict_for(100, 0, 1) == "request_changes"
