# -*- coding: utf-8 -*-
"""Shared FastAPI dependencies (config, engine)."""
from __future__ import annotations

from functools import lru_cache

from ..config import load_config
from ..core.engine import ReviewEngine


@lru_cache(maxsize=1)
def get_config():
    return load_config("config.yaml")


def get_engine():
    return ReviewEngine(config=get_config())
