# -*- coding: utf-8 -*-
"""Health / readiness endpoints."""
from __future__ import annotations

from fastapi import APIRouter

from ..version import __version__

router = APIRouter(tags=["health"])


@router.get("/healthz")
def healthz():
    return {"status": "ok", "version": __version__}


@router.get("/readyz")
def readyz():
    return {"status": "ready"}


@router.get("/version")
def version():
    return {"version": __version__, "prog": "reviewgate"}
