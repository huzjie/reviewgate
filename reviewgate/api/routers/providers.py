# -*- coding: utf-8 -*-
"""List available LLM providers."""
from __future__ import annotations

from fastapi import APIRouter

from ...providers.registry import OPENAI_COMPAT_BASES, _DEFAULT_MODELS

router = APIRouter(tags=["providers"])


@router.get("/providers")
def providers():
    return {
        "openai_compatible": sorted(OPENAI_COMPAT_BASES.keys()),
        "native": ["anthropic", "gemini", "ollama"],
        "offline": ["mock"],
        "default_models": _DEFAULT_MODELS,
    }
