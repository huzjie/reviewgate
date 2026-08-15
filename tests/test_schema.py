# -*- coding: utf-8 -*-
from reviewgate.schema import Finding, ReviewResult, FileDiff


def test_finding_to_dict():
    f = Finding(rule_id="x.y", severity="high", file="a.py", line=3, message="m")
    d = f.to_dict()
    assert d["rule_id"] == "x.y"
    assert d["severity"] == "high"


def test_review_result_to_dict():
    r = ReviewResult(target="pr", findings=[Finding(rule_id="a")])
    d = r.to_dict()
    assert d["target"] == "pr"
    assert len(d["findings"]) == 1


def test_file_diff_language():
    f = FileDiff(new_path="src/app.py")
    assert f.language == "python"


def test_file_diff_unified_text():
    f = FileDiff(old_path="a", new_path="b")
    assert f.unified_text().startswith("diff --git a/a b/b")
