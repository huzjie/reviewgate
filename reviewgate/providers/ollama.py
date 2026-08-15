# -*- coding: utf-8 -*-
"""Local Ollama provider (chat API)."""
from __future__ import annotations

from ..utils.http import post
from .base import ChatMessage, LLMProvider


class OllamaProvider(LLMProvider):
    name = "ollama"

    def __init__(self, model="llama3.1", base_url="http://localhost:11434", timeout=300):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def complete(self, messages, *, max_tokens=2048, temperature=0.1, json_mode=False):
        payload = {
            "model": self.model,
            "messages": [m.to_dict() for m in messages],
            "stream": False,
            "options": {"temperature": temperature, "num_predict": max_tokens},
        }
        resp = post(self.base_url + "/api/chat", payload)
        return resp.get("message", {}).get("content", "")
