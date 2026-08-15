# -*- coding: utf-8 -*-
"""Shared fixtures."""
from __future__ import annotations

import pytest

from reviewgate.schema import FileDiff, Hunk


SAMPLE_DIFF = """diff --git a/app.py b/app.py
new file mode 100644
--- /dev/null
+++ b/app.py
@@ -0,0 +1,4 @@
+import os
+
+def run(user_input):
+    password = "hunter2"
+    return os.system("echo " + user_input)
"""


SECRET_DIFF = """diff --git a/config.py b/config.py
--- a/config.py
+++ b/config.py
@@ -1,3 +1,4 @@
+API_KEY = "ghp_123456789012345678901234567890123456"
+TODO: fix this later
"""


def make_fdiff(path="a.py", added=("x = 1",), start=1):
    hunk = Hunk(header="@@ -0,0 +1,%d @@" % len(added),
                new_start=start, new_count=len(added),
                lines=["+" + ln for ln in added])
    return FileDiff(old_path="", new_path=path, new_file=True,
                    hunks=[hunk], additions=len(added))
