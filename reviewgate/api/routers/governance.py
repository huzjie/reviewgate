# -*- coding: utf-8 -*-
"""Governance analytics endpoints."""
from __future__ import annotations

from fastapi import APIRouter, Depends

from ...governance.analytics import GovernanceAnalytics
from ...governance.metrics import compute_metrics
from ...governance.policy import evaluate_policies
from ...git.factory import create_platform
from ..deps import get_config, get_engine
from ..models import ReviewRequest

router = APIRouter(tags=["governance"])


@router.get("/governance/metrics")
def metrics(repos: str = "", config=Depends(get_config)):
    platform = create_platform(config)
    if not repos:
        return {"error": "provide repos as comma-separated query param"}
    all_prs = []
    for repo in repos.split(","):
        repo = repo.strip()
        if not repo:
            continue
        try:
            all_prs.extend(platform.list_open_prs(repo))
        except Exception as e:  # noqa: BLE001
            return {"error": str(e)}
    return compute_metrics(all_prs)


@router.post("/governance/policies")
def policies(req: ReviewRequest, engine=Depends(get_engine)):
    result = engine.review_diff(req.diff, target=req.target, use_llm=False)
    return evaluate_policies(result)
