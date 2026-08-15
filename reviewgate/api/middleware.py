# -*- coding: utf-8 -*-
"""API middleware: request logging and API-key auth."""
from __future__ import annotations

import time

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse


class ApiKeyAuthMiddleware(BaseHTTPMiddleware):
    """Require X-API-Key when REVIEWGATE_API_KEY is set."""

    def __init__(self, app, api_key: str = ""):
        super().__init__(app)
        self.api_key = api_key

    async def dispatch(self, request: Request, call_next):
        if self.api_key:
            provided = request.headers.get("x-api-key", "")
            if provided != self.api_key:
                return JSONResponse({"detail": "invalid or missing api key"}, status_code=401)
        return await call_next(request)


class RequestLogMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = round((time.time() - start) * 1000, 2)
        response.headers["X-Process-Time-Ms"] = str(duration)
        return response
