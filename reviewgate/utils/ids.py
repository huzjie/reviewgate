# -*- coding: utf-8 -*-
"""Identifier generation."""
from __future__ import annotations

import time
import uuid


def short_id(prefix: str = "") -> str:
    u = uuid.uuid4().hex[:12]
    return f"{prefix}-{u}" if prefix else u


def timestamp() -> str:
    import datetime
    return datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def unix_ts() -> int:
    return int(time.time())
