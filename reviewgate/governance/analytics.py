# -*- coding: utf-8 -*-
"""Trend analytics over time-series of governance metrics."""
from __future__ import annotations

from typing import Dict, List


class GovernanceAnalytics:
    """Computes trends and DORA-style signals from a metric history."""

    def __init__(self, window_days=30):
        self.window_days = window_days
        self.history: List[Dict] = []

    def record(self, snapshot: Dict) -> None:
        self.history.append(snapshot)
        cutoff = len(self.history) - self.window_days
        if cutoff > 0:
            self.history = self.history[cutoff:]

    def trend(self, key: str) -> str:
        """Return 'rising' / 'falling' / 'flat' for a numeric metric."""
        vals = [s.get(key) for s in self.history if isinstance(s.get(key), (int, float))]
        if len(vals) < 2:
            return "flat"
        delta = vals[-1] - vals[0]
        if delta > 0:
            return "rising"
        if delta < 0:
            return "falling"
        return "flat"

    def open_to_merge_ratio(self) -> float:
        vals = [s.get("open_to_merge_ratio") for s in self.history
                if isinstance(s.get("open_to_merge_ratio"), (int, float))]
        return vals[-1] if vals else 0.0

    def regime(self) -> str:
        """Classify team into review-led vs coding-led regime."""
        ratio = self.open_to_merge_ratio()
        if ratio > 1.2:
            return "coding-led"
        return "review-led"

    def dora_summary(self) -> Dict:
        return {
            "regime": self.regime(),
            "open_to_merge_ratio": self.open_to_merge_ratio(),
            "ratio_trend": self.trend("open_to_merge_ratio"),
            "avg_merge_latency_hours": self.trend("avg_merge_latency_hours"),
        }
