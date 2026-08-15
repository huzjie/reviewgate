# -*- coding: utf-8 -*-
"""PR bottleneck metrics: review latency, merge latency, load distribution."""
from __future__ import annotations

from datetime import datetime
from typing import Dict, List

from ..schema import PRInfo


def _parse_dt(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def _hours_between(a, b):
    if not a or not b:
        return None
    delta = (b - a).total_seconds() / 3600.0
    return round(delta, 2)


def compute_metrics(prs: List[PRInfo], merged: List[PRInfo] = None) -> Dict:
    """Compute governance metrics over a set of PRs.

    Returns a dict with:
      - open_count, merged_count
      - open_to_merge_ratio  (key signal: >1 means coding-led regime)
      - avg_review_latency_hours (time-to-first-review proxy)
      - avg_merge_latency_hours
      - review_load_by_author (open PRs per author)
      - stale_prs (no activity > 7 days)
    """
    now = datetime.now()
    open_prs = [p for p in prs if p.state == "open"]
    merged_prs = merged or [p for p in prs if p.state in ("merged", "closed")]

    # review load by author (open PRs)
    load = {}
    for p in open_prs:
        load[p.author] = load.get(p.author, 0) + 1

    # stale PRs (no update > 7 days)
    stale = []
    for p in open_prs:
        dt = _parse_dt(p.updated_at)
        if dt is not None and (now - dt.replace(tzinfo=None)).days > 7:
            stale.append(p.number)

    # merge latency (open -> close time)
    merge_latencies = []
    for p in merged_prs:
        created = _parse_dt(p.created_at)
        closed = _parse_dt(p.updated_at)
        h = _hours_between(created, closed)
        if h is not None and h >= 0:
            merge_latencies.append(h)

    open_count = len(open_prs)
    merged_count = len(merged_prs)
    ratio = round(open_count / merged_count, 2) if merged_count else None

    return {
        "open_count": open_count,
        "merged_count": merged_count,
        "open_to_merge_ratio": ratio,
        "avg_merge_latency_hours": round(sum(merge_latencies) / len(merge_latencies), 2)
        if merge_latencies else None,
        "review_load_by_author": load,
        "stale_prs": stale,
        "stale_count": len(stale),
    }
