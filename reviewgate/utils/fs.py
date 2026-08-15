# -*- coding: utf-8 -*-
"""Filesystem helpers: discovery and ignore-pattern matching."""
from __future__ import annotations

import fnmatch
import os
from pathlib import Path
from typing import Iterable, List

DEFAULT_IGNORES = [
    ".git", ".hg", ".svn", "__pycache__", "*.pyc", "*.pyo",
    "node_modules", ".venv", "venv", "env", "dist", "build",
    ".idea", ".vscode", "*.min.js", "*.min.css", "*.map",
    "*.lock", "package-lock.json", "yarn.lock", "pnpm-lock.yaml",
    "*.zip", "*.tar", "*.gz", "*.png", "*.jpg", "*.jpeg", "*.gif",
    "*.ico", "*.woff", "*.woff2", "*.ttf", "*.eot", "*.pdf", "*.bin",
]

_CODE_EXTS = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java",
    ".c", ".h", ".cpp", ".cc", ".hpp", ".cs", ".rb", ".php", ".swift",
    ".kt", ".scala", ".sh", ".bash", ".sql", ".html", ".css", ".scss",
    ".vue", ".json", ".yaml", ".yml", ".toml", ".tf", ".md",
}


def is_code_file(path):
    return os.path.splitext(path)[1].lower() in _CODE_EXTS


def is_ignored(path, ignores=DEFAULT_IGNORES):
    p = path.replace("\\", "/")
    for pat in ignores:
        if fnmatch.fnmatch(p, pat) or fnmatch.fnmatch(os.path.basename(p), pat):
            return True
    return False


def walk_files(root, ignores=DEFAULT_IGNORES):
    """Recursively list non-ignored files under root (relative paths)."""
    root = os.path.abspath(root)
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not is_ignored(d, ignores)]
        for fn in filenames:
            rel = os.path.relpath(os.path.join(dirpath, fn), root)
            if is_ignored(rel, ignores):
                continue
            out.append(rel.replace("\\", "/"))
    return sorted(out)


def read_file(root, rel):
    return Path(root, rel).read_text(encoding="utf-8", errors="replace")
