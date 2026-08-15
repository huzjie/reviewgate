# -*- coding: utf-8 -*-
"""FastAPI application factory."""
from __future__ import annotations

import os

from fastapi import FastAPI

from ..version import __version__
from .middleware import ApiKeyAuthMiddleware, RequestLogMiddleware
from .routers import governance, health, providers, reviews, rules, webhook


def create_app(config=None) -> FastAPI:
    app = FastAPI(
        title="reviewgate",
        description="AI-Powered Code Review & PR Governance Platform",
        version=__version__,
    )
    app.include_router(health.router)
    app.include_router(reviews.router)
    app.include_router(webhook.router)
    app.include_router(governance.router)
    app.include_router(rules.router)
    app.include_router(providers.router)

    api_key = os.environ.get("REVIEWGATE_API_KEY", "")
    app.add_middleware(RequestLogMiddleware)
    app.add_middleware(ApiKeyAuthMiddleware, api_key=api_key)
    return app


app = create_app()
