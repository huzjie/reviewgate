# -*- coding: utf-8 -*-
"""Prompt templates for the LLM reviewer."""
from __future__ import annotations

from ..providers.base import ChatMessage

SYSTEM_PROMPT = """You are an expert senior code reviewer. Review the provided
unified diff and report concrete, actionable findings. Focus on:
1. Security vulnerabilities (injection, secrets, unsafe deserialization, SSRF).
2. Correctness bugs and edge cases (the diff may look correct but be wrong).
3. CI/test weakening (skipped tests, removed assertions, loosened thresholds).
4. Duplicated logic that likely re-implements an existing utility.
5. Untrusted input flowing into prompts/workflows without sanitization.

Respond ONLY with a JSON object of the form:
{"findings":[{"rule_id":"...","category":"security|quality|style|testing|deps|performance","severity":"critical|high|medium|low|info","file":"...","line":0,"message":"...","suggestion":"...","confidence":0.9}]}

If there are no issues, return {"findings":[]}."""


def build_review_messages(chunk, rules_hint=""):
    user = "Review this diff chunk:\n\n" + chunk
    if rules_hint:
        user += "\n\nAdditional focus areas:\n" + rules_hint
    return [
        ChatMessage(role="system", content=SYSTEM_PROMPT),
        ChatMessage(role="user", content=user),
    ]
