# -*- coding: utf-8 -*-
"""Anthropic Messages API provider."""
from __future__ import annotations

from ..utils.http import post
from .base import ChatMessage, LLMProvider


class AnthropicProvider(LLMProvider):
    name = "anthropic"

    def __init__(self, api_key, model="claude-sonnet-4-5", timeout=120):
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    def complete(self, messages, *, max_tokens=2048, temperature=0.1, json_mode=False):
        system = "\n".join(m.content for m in messages if m.role == "system")
        turns = [m.to_dict() for m in messages if m.role != "system"]
        payload = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": turns,
        }
        if system:
            payload["system"] = system
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
        }
        resp = post("https://api.anthropic.com/v1/messages", payload, headers=headers)
        try:
            return "".join(b.get("text", "") for b in resp.get("content", []))
        except (KeyError, TypeError) as e:
            raise RuntimeError("unexpected anthropic response: " + repr(resp)) from e
