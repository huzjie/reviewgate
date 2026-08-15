# -*- coding: utf-8 -*-
from reviewgate.core.aggregator import aggregate
from reviewgate.schema import ReviewResult, Finding


def test_dedup():
    a = ReviewResult(findings=[Finding(rule_id="x", file="a", line=1, message="m")])
    b = ReviewResult(findings=[Finding(rule_id="x", file="a", line=1, message="m")])
    merged = aggregate([a, b], target="t")
    assert len(merged.findings) == 1


def test_merge_sums():
    a = ReviewResult(files=1, additions=5, deletions=2)
    b = ReviewResult(files=2, additions=3, deletions=1)
    merged = aggregate([a, b])
    assert merged.files == 3
    assert merged.additions == 8
    assert merged.deletions == 3
