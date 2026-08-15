# -*- coding: utf-8 -*-
"""Local git repository adapter (uses the `git` CLI)."""
from __future__ import annotations

from typing import List

from ..schema import PRInfo
from ..utils.git_ops import diff_unified, repo_root, run_git
from .base import GitPlatform


class LocalGitPlatform(GitPlatform):
    name = "local"

    def __init__(self, repo_dir="."):
        self.repo_dir = repo_dir

    def get_pr_info(self, repo, number):
        return PRInfo(number=number, title="local", base_branch="", head_branch="")

    def get_pr_diff(self, repo, number=0, base="HEAD~1", head="HEAD"):
        return diff_unified(self.repo_dir, base, head)

    def list_open_prs(self, repo, limit=100):
        return []

    def current_branch(self):
        return run_git(["rev-parse", "--abbrev-ref", "HEAD"], cwd=self.repo_dir).strip()

    def root(self):
        return repo_root(self.repo_dir)
