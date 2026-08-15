# -*- coding: utf-8 -*-
"""Tiny HTTP JSON helper built on urllib (stdlib-only, retries + timeout)."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from typing import Dict, Optional

DEFAULT_TIMEOUT = 60
DEFAULT_RETRIES = 3


def request(method: str, url: str, token: Optional[str] = None,
            payload: Optional[dict] = None, headers: Optional[Dict] = None,
            timeout: int = DEFAULT_TIMEOUT, retries: int = DEFAULT_RETRIES) -> dict:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    hdrs = {"Accept": "application/json", "User-Agent": "reviewgate/0.1"}
    if token:
        hdrs["Authorization"] = f"Bearer {token}"
    if headers:
        hdrs.update(headers)
    if payload is not None:
        hdrs["Content-Type"] = "application/json"

    last_err: Optional[Exception] = None
    for attempt in range(retries):
        req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read().decode("utf-8")
                return json.loads(body) if body else {}
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            if e.code in (403, 429, 502, 503):
                time.sleep(min(2 ** attempt, 30))
                last_err = e
                continue
            raise RuntimeError(f"HTTP {e.code} {url}: {body[:300]}") from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            time.sleep(min(2 ** attempt, 30))
            last_err = e
            continue
    raise RuntimeError(f"request failed after {retries} tries: {url}: {last_err}")


def get(url: str, token: Optional[str] = None, headers: Optional[Dict] = None) -> dict:
    return request("GET", url, token=token, headers=headers)


def post(url: str, payload: dict, token: Optional[str] = None,
         headers: Optional[Dict] = None) -> dict:
    return request("POST", url, token=token, payload=payload, headers=headers)
