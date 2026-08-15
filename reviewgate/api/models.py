# -*- coding: utf-8 -*-
"""Pydantic request/response models for the API."""
from __future__ import annotations

from typing import List, Optional

try:
    from pydantic import BaseModel, Field
except ImportError:  # pragma: no cover
    class BaseModel:  # type: ignore
        def __init__(self, **kwargs):
            for k, v in kwargs.items():
                setattr(self, k, v)

    class Field:  # type: ignore
        def __init__(self, *args, **kwargs):
            pass


class ReviewRequest(BaseModel):
    diff: str = ""
    target: str = "PR"
    use_llm: bool = True


class FindingModel(BaseModel):
    rule_id: str = ""
    category: str = "quality"
    severity: str = "info"
    file: str = ""
    line: int = 0
    message: str = ""
    suggestion: str = ""


class ReviewResponse(BaseModel):
    target: str = ""
    provider: str = ""
    verdict: str = "approve"
    score: float = 100.0
    files: int = 0
    additions: int = 0
    deletions: int = 0
    findings: List[FindingModel] = []


class WebhookRequest(BaseModel):
    action: str = ""
    number: int = 0
    repository: Optional[dict] = None
    pull_request: Optional[dict] = None
