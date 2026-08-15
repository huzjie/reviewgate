# -*- coding: utf-8 -*-
"""HTTP client for the reviewgate control plane (stdlib-only)."""
from __future__ import annotations

import json
import urllib.request

from .types import ReviewResult


class ReviewgateClient:
    def __init__(self, base_url="http://localhost:8000", api_key=""):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def _request(self, method, path, payload=None):
        url = self.base_url + path
        data = json.dumps(payload).encode() if payload is not None else None
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Accept", "application/json")
        if payload is not None:
            req.add_header("Content-Type", "application/json")
        if self.api_key:
            req.add_header("X-API-Key", self.api_key)
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = resp.read().decode()
            return json.loads(body) if body else {}

    def health(self):
        return self._request("GET", "/healthz")

    def review(self, diff, target="sdk", use_llm=True) -> ReviewResult:
        data = self._request("POST", "/review",
                             {"diff": diff, "target": target, "use_llm": use_llm})
        return ReviewResult.from_dict(data)

    def rules(self):
        return self._request("GET", "/rules")

    def providers(self):
        return self._request("GET", "/providers")
