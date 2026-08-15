# -*- coding: utf-8 -*-
"""OpenAI-compatible chat-completions provider.

Works with any OpenAI-protocol endpoint: OpenAI, DeepSeek, Qwen, Kimi, GLM,
vLLM, LocalAI, Ollama (via /v1), and most self-hosted gateways.
"""
from __future__ import annotations

from ..utils.http import post
from .base import ChatMessage, LLMProvider


class OpenAICompatProvider(LLMProvider):
    name = "openai"

    def __init__(self, base_url, api_key, model, timeout=120, extra_headers=None):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout = timeout
        self.extra_headers = extra_headers or {}

    def complete(self, messages, *, max_tokens=2048, temperature=0.1, json_mode=False):
        payload = {
            "model": self.model,
            "messages": [m.to_dict() for m in messages],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        headers = {"Authorization": "Bearer " + self.api_key}
        headers.update(self.extra_headers)
        resp = post(self.base_url + "/chat/completions", payload, headers=headers)
        try:
            return resp["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as e:
            raise RuntimeError("unexpected chat response: " + repr(resp)) from e
