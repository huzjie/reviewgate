# -*- coding: utf-8 -*-
"""Provider registry + factory."""
from __future__ import annotations

from ..exceptions import ProviderNotFound
from .base import LLMProvider
from .mock import MockProvider
from .openai_compat import OpenAICompatProvider
from .anthropic import AnthropicProvider
from .gemini import GeminiProvider
from .ollama import OllamaProvider

# Base URLs for common OpenAI-compatible providers (convenience).
OPENAI_COMPAT_BASES = {
    "openai": "https://api.openai.com/v1",
    "deepseek": "https://api.deepseek.com/v1",
    "qwen": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    "kimi": "https://api.moonshot.cn/v1",
    "glm": "https://open.bigmodel.cn/api/paas/v4",
    "vllm": "http://localhost:8000/v1",
    "gpt": "https://api.openai.com/v1",
}

_DEFAULT_MODELS = {
    "openai": "gpt-4o-mini",
    "deepseek": "deepseek-chat",
    "qwen": "qwen-plus",
    "kimi": "moonshot-v1-8k",
    "glm": "glm-4-flash",
    "vllm": "meta-llama/Llama-3.1-8B-Instruct",
    "gpt": "gpt-4o-mini",
}


class ProviderRegistry:
    """Holds named provider instances and creates them from config."""

    def __init__(self):
        self._providers = {}

    def register(self, provider):
        self._providers[provider.name] = provider

    def get(self, name):
        if name not in self._providers:
            raise ProviderNotFound("provider not registered: " + name)
        return self._providers[name]

    def __contains__(self, name):
        return name in self._providers


def create_provider(cfg):
    """Create a provider from a reviewgate.config.Config."""
    name = (cfg.get("provider") or "mock").lower()
    api_key = cfg.get("api_key") or ""
    base_url = cfg.get("base_url") or ""
    model = cfg.get("model") or ""

    if name == "mock":
        return MockProvider()
    if name == "ollama":
        return OllamaProvider(model=model or "llama3.1",
                              base_url=base_url or "http://localhost:11434")
    if name == "anthropic":
        return AnthropicProvider(api_key=api_key, model=model or "claude-sonnet-4-5")
    if name == "gemini":
        return GeminiProvider(api_key=api_key, model=model or "gemini-2.5-flash")
    # everything else -> OpenAI-compatible
    b = base_url or OPENAI_COMPAT_BASES.get(name)
    if not b:
        supported = sorted(list(OPENAI_COMPAT_BASES) + ["anthropic", "gemini", "ollama", "mock"])
        raise ProviderNotFound("unknown provider '" + name + "' and no base_url; supported: "
                               + ", ".join(supported))
    return OpenAICompatProvider(base_url=b, api_key=api_key,
                                model=model or _DEFAULT_MODELS.get(name, "gpt-4o-mini"))
