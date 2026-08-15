# -*- coding: utf-8 -*-
"""List available static rules."""
from __future__ import annotations

from fastapi import APIRouter

from ...rules.registry import all_rules

router = APIRouter(tags=["rules"])


@router.get("/rules")
def rules():
    return [{"id": r.id, "category": r.category, "severity": r.severity,
             "message": r.message} for r in all_rules()]
