# -*- coding: utf-8 -*-
"""Review endpoints."""
from __future__ import annotations

from fastapi import APIRouter, Depends

from ..deps import get_engine
from ..models import ReviewRequest, ReviewResponse

router = APIRouter(tags=["reviews"])


@router.post("/review", response_model=ReviewResponse)
def review(req: ReviewRequest, engine=Depends(get_engine)):
    result = engine.review_diff(req.diff, target=req.target, use_llm=req.use_llm)
    return ReviewResponse(
        target=result.target, provider=result.provider, verdict=result.verdict,
        score=result.score, files=result.files, additions=result.additions,
        deletions=result.deletions,
        findings=[f.to_dict() for f in result.findings],
    )
