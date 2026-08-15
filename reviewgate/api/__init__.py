# -*- coding: utf-8 -*-
"""FastAPI control plane for reviewgate.

Requires the `api` extra:  pip install reviewgate[api]
"""
from .app import create_app

__all__ = ["create_app"]
