# -*- coding: utf-8 -*-
"""Governance policies — declarative rules applied to review results."""
from __future__ import annotations

from typing import Dict, List


class Policy:
    """A single governance policy."""

    def __init__(self, id, description, check_fn):
        self.id = id
        self.description = description
        self.check_fn = check_fn

    def evaluate(self, result) -> Dict:
        ok, detail = self.check_fn(result)
        return {"policy": self.id, "passed": ok, "detail": detail}


def _no_critical(result):
    has = any(f.severity == "critical" for f in result.findings)
    return (not has), ("critical findings: " + str(sum(1 for f in result.findings if f.severity == "critical")))


def _score_floor(result):
    ok = result.score >= 70
    return ok, "score=" + str(result.score)


def _ci_gaming_clean(result):
    gaming = [f for f in result.findings if f.rule_id == "testing.ci_gaming"]
    return (not gaming), "ci_gaming findings: " + str(len(gaming))


POLICY_REGISTRY: List[Policy] = [
    Policy("no-critical", "No critical-severity findings", _no_critical),
    Policy("score>=70", "Quality score at least 70", _score_floor),
    Policy("no-ci-gaming", "No CI-gaming (weakened tests)", _ci_gaming_clean),
]


def evaluate_policies(result) -> List[Dict]:
    return [p.evaluate(result) for p in POLICY_REGISTRY]
