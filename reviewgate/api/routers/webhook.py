# -*- coding: utf-8 -*-
"""GitHub webhook endpoint with HMAC signature verification."""
from __future__ import annotations

import hashlib
import hmac
import os

from fastapi import APIRouter, Header, HTTPException, Request

from ..deps import get_engine

router = APIRouter(tags=["webhook"])


def _verify_signature(payload: bytes, signature: str, secret: str) -> bool:
    if not secret:
        return True
    if not signature:
        return False
    digest = hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()
    expected = "sha256=" + digest
    return hmac.compare_digest(expected, signature)


@router.post("/webhook/github")
async def github_webhook(request: Request,
                         x_hub_signature_256: str = Header(default=""),
                         x_github_event: str = Header(default="")):
    payload = await request.body()
    secret = os.environ.get("REVIEWGATE_WEBHOOK_SECRET", "")
    if not _verify_signature(payload, x_hub_signature_256, secret):
        raise HTTPException(status_code=401, detail="invalid signature")
    data = await request.json()
    event = x_github_event or data.get("action", "")
    action = data.get("action", "")
    pr = data.get("pull_request") or {}
    number = pr.get("number", data.get("number", 0))
    return {
        "event": event,
        "action": action,
        "number": number,
        "handled": event in ("pull_request", "pull_request_target"),
    }
