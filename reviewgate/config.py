# -*- coding: utf-8 -*-
"""Configuration loading and validation."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict

from .exceptions import ConfigError
from .utils.yaml import load_yaml

DEFAULT_CONFIG = {
    "provider": "mock",
    "api_key": "",
    "base_url": "",
    "model": "",
    "max_tokens": 2048,
    "temperature": 0.1,
    "chunk_lines": 2000,
    "rules": {"enabled": [], "severity_min": "low"},
    "git": {"platform": "local", "token": "", "base_url": ""},
    "output": "reports",
    "webhook_secret": "",
    "review": {
        "auto_comment": False,
        "fail_on": "critical",
        "max_findings_per_file": 25,
    },
    "analytics": {"window_days": 30, "sweep_interval_hours": 24},
}


def _deep_merge(base: Dict, override: Dict) -> Dict:
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            base[k] = _deep_merge(base[k], v)
        else:
            base[k] = v
    return base


class Config:
    """A validated, dotted-access configuration object."""

    def __init__(self, data: Dict[str, Any]):
        merged = _deep_merge(dict(DEFAULT_CONFIG), data or {})
        self._data = merged
        self._apply_env(merged)

    @staticmethod
    def _apply_env(data: Dict) -> None:
        env = os.environ
        if env.get("REVIEWGATE_PROVIDER"):
            data["provider"] = env["REVIEWGATE_PROVIDER"]
        if env.get("REVIEWGATE_API_KEY"):
            data["api_key"] = env["REVIEWGATE_API_KEY"]
        if env.get("REVIEWGATE_BASE_URL"):
            data["base_url"] = env["REVIEWGATE_BASE_URL"]
        if env.get("REVIEWGATE_MODEL"):
            data["model"] = env["REVIEWGATE_MODEL"]
        if env.get("REVIEWGATE_WEBHOOK_SECRET"):
            data["webhook_secret"] = env["REVIEWGATE_WEBHOOK_SECRET"]
        if env.get("GITHUB_TOKEN"):
            data.setdefault("git", {})["token"] = data.get("git", {}).get("token") or env["GITHUB_TOKEN"]

    def get(self, path: str, default: Any = None) -> Any:
        cur = self._data
        for part in path.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return default
            cur = cur[part]
        return cur

    @property
    def data(self) -> Dict:
        return self._data

    def to_dict(self) -> Dict:
        return self._data


def load_config(path: str = "config.yaml") -> Config:
    """Load configuration from a YAML file (or a directory path).

    Falls back to ``config.example.yaml`` when the primary file is missing, and
    to built-in defaults (mock provider) if neither exists — so the tool runs
    out-of-the-box without any configuration.
    """
    p = Path(path)
    if p.is_dir():
        p = p / "config.yaml"
    if not p.exists():
        fallback = Path("config.example.yaml")
        if fallback.exists():
            p = fallback
        else:
            return Config({})
    data = load_yaml(p.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ConfigError(f"config root must be a mapping: {p}")
    return Config(data)
