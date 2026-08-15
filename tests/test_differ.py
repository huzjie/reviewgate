# -*- coding: utf-8 -*-
from reviewgate.core.differ import parse_diff


def test_parse_single_file():
    diff = """diff --git a/app.py b/app.py
--- a/app.py
+++ b/app.py
@@ -1,2 +1,3 @@
 context
+added line
-another removed
"""
    files = parse_diff(diff)
    assert len(files) == 1
    f = files[0]
    assert f.new_path == "app.py"
    assert f.additions == 1
    assert f.deletions == 1


def test_parse_empty():
    assert parse_diff("") == []
    assert parse_diff(None) == []
