# -*- coding: utf-8 -*-
from reviewgate.governance.metrics import compute_metrics
from reviewgate.governance.analytics import GovernanceAnalytics
from reviewgate.governance.policy import evaluate_policies
from reviewgate.governance.loadbalancer import assign_reviewers
from reviewgate.schema import PRInfo, ReviewResult, Finding


def test_metrics_ratio():
    prs = [PRInfo(number=i, state="open", author="a") for i in range(3)]
    merged = [PRInfo(number=i, state="merged", author="a") for i in range(1)]
    m = compute_metrics(prs, merged)
    assert m["open_count"] == 3
    assert m["open_to_merge_ratio"] == 3.0


def test_analytics_regime():
    a = GovernanceAnalytics()
    a.record({"open_to_merge_ratio": 1.0})
    a.record({"open_to_merge_ratio": 1.5})
    assert a.regime() == "coding-led"


def test_policies():
    r = ReviewResult(findings=[Finding(severity="critical")])
    results = evaluate_policies(r)
    assert any(p["policy"] == "no-critical" and p["passed"] is False for p in results)


def test_loadbalancer():
    prs = [PRInfo(number=1), PRInfo(number=2), PRInfo(number=3)]
    assignments = assign_reviewers(prs, ["alice", "bob"])
    assert set(assignments.keys()) == {1, 2, 3}
