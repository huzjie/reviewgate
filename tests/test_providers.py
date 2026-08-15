# -*- coding: utf-8 -*-
from reviewgate.providers.base import parse_findings
from reviewgate.providers.mock import MockProvider
from reviewgate.providers.registry import create_provider, OPENAI_COMPAT_BASES
from reviewgate.config import Config


def test_parse_findings_json():
    raw = '{"findings":[{"rule_id":"x","severity":"high","message":"m"}]}'
    fs = parse_findings(raw)
    assert len(fs) == 1
    assert fs[0].severity == "high"


def test_parse_findings_list():
    raw = '[{"rule_id":"x","severity":"medium"}]'
    fs = parse_findings(raw)
    assert len(fs) == 1


def test_parse_findings_prose():
    raw = 'here is the result: ```json\n{"findings":[{"rule_id":"a"}]}\n```'
    fs = parse_findings(raw)
    assert len(fs) == 1


def test_mock_provider():
    p = MockProvider()
    out = p.complete([])
    assert out.startswith("[")


def test_mock_detects_secret():
    p = MockProvider()
    findings = p._scan("API_KEY = \"ghp_123456789012345678901234567890123456\"")
    assert any(f.severity == "critical" for f in findings)


def test_create_providers():
    assert create_provider(Config({"provider": "mock"})).name == "mock"
    assert create_provider(Config({"provider": "ollama"})).name == "ollama"
    assert create_provider(Config({"provider": "anthropic", "api_key": "k"})).name == "anthropic"
    assert create_provider(Config({"provider": "gemini", "api_key": "k"})).name == "gemini"
    assert create_provider(Config({"provider": "deepseek", "api_key": "k"})).name == "openai"
