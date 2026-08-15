# -*- coding: utf-8 -*-
import os
from pathlib import Path

from reviewgate.config import Config, load_config


def test_defaults():
    c = Config({})
    assert c.get("provider") == "mock"
    assert c.get("max_tokens") == 2048


def test_override():
    c = Config({"provider": "deepseek", "rules": {"severity_min": "high"}})
    assert c.get("provider") == "deepseek"
    assert c.get("rules.severity_min") == "high"


def test_env_override(monkeypatch):
    monkeypatch.setenv("REVIEWGATE_PROVIDER", "qwen")
    c = Config({"provider": "mock"})
    assert c.get("provider") == "qwen"


def test_dotted_get_missing():
    c = Config({})
    assert c.get("nope.deep.missing", "fallback") == "fallback"
