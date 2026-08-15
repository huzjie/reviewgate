# -*- coding: utf-8 -*-
"""Google Gemini provider."""
from __future__ import annotations

from ..utils.http import post
from .base import ChatMessage, LLMProvider


class GeminiProvider(LLMProvider):
    name = "gemini"

    def __init__(self, api_key, model="gemini-2.5-flash", timeout=120):
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    def complete(self, messages, *, max_tokens=2048, temperature=0.1, json_mode=False):
        contents = [{"role": "user" if m.role != "assistant" else "model",
                     "parts": [{"text": m.content}]} for m in messages]
        payload = {
            "contents": contents,
            "generationConfig": {
                "maxOutputTokens": max_tokens,
                "temperature": temperature,
            },
        }
        url = ("https://generativelanguage.googleapis.com/v1beta/models/" + self.model
               + ":generateContent?key=" + self.api_key)
        resp = post(url, payload)
        try:
            return resp["candidates"][0]["content"]["parts"][0]["text"]
        except (KeyError, IndexError, TypeError) as e:
            raise RuntimeError("unexpected gemini response: " + repr(resp)) from e
