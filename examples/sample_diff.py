# -*- coding: utf-8 -*-
"""A sample diff used by the examples (contains deliberate smells)."""

SAMPLE_DIFF = """diff --git a/app.py b/app.py
new file mode 100644
--- /dev/null
+++ b/app.py
@@ -0,0 +1,8 @@
+import os
+import subprocess
+
+API_KEY = "sk-live-abcdefghijklmnopqrstuvwxyz"
+
+def run(user_input):
+    password = "hunter2"
+    query = "SELECT * FROM users WHERE id = " + user_input
+    return os.system("echo " + user_input)
"""
