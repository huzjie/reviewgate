# -*- coding: utf-8 -*-
"""Periodic multi-repo sweep — surfaces all open PRs with risk flags."""
from __future__ import annotations

from typing import Dict, List

from ..git.base import GitPlatform
from ..core.engine import ReviewEngine
from .metrics import compute_metrics


class Sweeper:
    """Sweeps configured repos, reviews each open PR, and aggregates results."""

    def __init__(self, platform: GitPlatform, engine: ReviewEngine = None,
                 repos: List[str] = None):
        self.platform = platform
        self.engine = engine or ReviewEngine()
        self.repos = repos or []

    def sweep(self, limit_per_repo=50, use_llm=False) -> Dict:
        report = {"repos": {}, "summary": {}}
        all_prs = []
        for repo in self.repos:
            try:
                prs = self.platform.list_open_prs(repo, limit=limit_per_repo)
            except Exception as e:  # noqa: BLE001
                report["repos"][repo] = {"error": str(e), "prs": []}
                continue
            repo_results = []
            for pr in prs:
                try:
                    diff = self.platform.get_pr_diff(repo, pr.number)
                except Exception:  # noqa: BLE001
                    diff = ""
                result = self.engine.review_diff(diff, target=repo + "#" + str(pr.number),
                                                 use_llm=use_llm)
                repo_results.append({
                    "number": pr.number,
                    "title": pr.title,
                    "author": pr.author,
                    "verdict": result.verdict,
                    "score": result.score,
                    "findings_count": len(result.findings),
                })
            report["repos"][repo] = {
                "metrics": compute_metrics(prs),
                "prs": repo_results,
            }
            all_prs.extend(prs)
        report["summary"] = compute_metrics(all_prs)
        return report
