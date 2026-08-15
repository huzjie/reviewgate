# -*- coding: utf-8 -*-
from reviewgate.core.chunker import chunk_diff
from reviewgate.core.differ import parse_diff


def test_chunk_small():
    diff = "diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1 +1 @@\n-old\n+new\n"
    files = parse_diff(diff)
    chunks = chunk_diff(files, max_lines=2000)
    assert len(chunks) == 1
    assert "a.py" in chunks[0]
