# -*- coding: utf-8 -*-
"""Thin subprocess wrapper around the local `git` CLI (stdlib-only)."""
from __future__ import annotations

import subprocess
from typing import List, Optional

from ..exceptions import GitError


def run_git(args: List[str], cwd: Optional[str] = None, check: bool = True) -> str:
    try:
        out = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True,
            text=True, encoding="utf-8", errors="replace",
        )
    except FileNotFoundError as e:
        raise GitError("git executable not found on PATH") from e
    if check and out.returncode != 0:
        raise GitError(out.stderr.strip() or "git " + " ".join(args) + " failed")
    return out.stdout


def diff_unified(cwd=None, base="HEAD~1", head="HEAD"):
    """Return a unified diff between two refs."""
    return run_git(["diff", base + "..." + head, "--", "."], cwd=cwd, check=False).strip()


def diff_working(cwd=None):
    """Return the working-tree diff (unstaged + staged)."""
    return run_git(["diff", "HEAD", "--", "."], cwd=cwd, check=False).strip()


def changed_files(cwd=None, base="HEAD~1", head="HEAD"):
    out = run_git(["diff", "--name-only", base + "..." + head], cwd=cwd, check=False)
    return [ln.strip() for ln in out.splitlines() if ln.strip()]


def repo_root(cwd=None):
    return run_git(["rev-parse", "--show-toplevel"], cwd=cwd).strip()
