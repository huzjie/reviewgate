# -*- coding: utf-8 -*-
"""Git platform abstraction."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

from ..schema import PRInfo


class GitPlatform(ABC):
    """Abstract interface to a Git hosting platform."""

    name = "base"

    @abstractmethod
    def get_pr_info(self, repo, number) -> PRInfo:
        """Fetch metadata for a PR."""

    @abstractmethod
    def get_pr_diff(self, repo, number) -> str:
        """Fetch the unified diff for a PR."""

    @abstractmethod
    def list_open_prs(self, repo, limit=100) -> List[PRInfo]:
        """List open PRs."""

    def comment(self, repo, number, body) -> None:
        """Post a review comment (optional; default no-op)."""
        return None

    def approve(self, repo, number) -> None:
        """Approve a PR (optional; default no-op)."""
        return None

    def request_changes(self, repo, number, body) -> None:
        """Request changes on a PR (optional; default no-op)."""
        return None
