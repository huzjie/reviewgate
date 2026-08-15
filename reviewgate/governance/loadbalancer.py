# -*- coding: utf-8 -*-
"""Review load balancing — assign reviewers to spread PR load evenly."""
from __future__ import annotations

from typing import Dict, List


def assign_reviewers(prs, reviewers: List[str], max_per_reviewer=3) -> Dict:
    """Assign reviewers to PRs, balancing load.

    Returns a dict mapping pr_number -> list of reviewer names.
    """
    loads = {r: 0 for r in reviewers}
    assignments = {}
    for pr in prs:
        # skip if already has requested reviewers
        if pr.requested_reviewers:
            assignments[pr.number] = list(pr.requested_reviewers)
            continue
        # pick the least-loaded reviewers (up to 2)
        ranked = sorted(reviewers, key=lambda r: loads.get(r, 0))
        chosen = [r for r in ranked if loads.get(r, 0) < max_per_reviewer][:2]
        if not chosen:
            chosen = [min(reviewers, key=lambda r: loads.get(r, 0))]
        for r in chosen:
            loads[r] = loads.get(r, 0) + 1
        assignments[pr.number] = chosen
    return assignments
