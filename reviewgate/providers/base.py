# -*- coding: utf-8 -*-
"""Provider base classes."""
from __future__ import annotations

import json
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List

from ..schema import Finding


@dataclass
class ChatMessage:
    role: str  # system | user | assistant
    content: str

    def to_dict(self):
        return {"role": self.role, "content": self.content}


class LLMProvider(ABC):
    """Abstract LLM provider."""

    name: str = "base"

    @abstractmethod
    def complete(self, messages, *, max_tokens=2048, temperature=0.1, json_mode=False):
        """Return raw completion text."""

    def review(self, chunk, rules_hint="", *, max_tokens=2048, temperature=0.1):
        """Ask the model to review a diff chunk and return structured findings."""
        from ..core.prompts import build_review_messages
        messages = build_review_messages(chunk, rules_hint)
        raw = self.complete(messages, max_tokens=max_tokens,
                            temperature=temperature, json_mode=True)
        return parse_findings(raw)


def parse_findings(raw):
    """Parse JSON findings from a model response (tolerant of prose wrappers)."""
    if not raw:
        return []
    obj = _extract_json(raw)
    if obj is None:
        return []
    items = obj if isinstance(obj, list) else obj.get("findings", [])
    findings = []
    for it in items:
        if not isinstance(it, dict):
            continue
        findings.append(Finding(
            rule_id=str(it.get("rule_id", "llm")),
            category=str(it.get("category", "quality")),
            severity=str(it.get("severity", "medium")),
            file=str(it.get("file", "")),
            line=int(it.get("line", 0) or 0),
            message=str(it.get("message", "")),
            suggestion=str(it.get("suggestion", "")),
            snippet=str(it.get("snippet", "")),
            confidence=float(it.get("confidence", 0.8) or 0.8),
            source="llm",
        ))
    return findings


def _extract_json(text):
    text = text.strip()
    if not text:
        return None
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*", "", text)
        text = re.sub(r"```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass
    # find first [ ... ] or { ... }
    for open_ch, close_ch in (("[", "]"), ("{", "}")):
        start = text.find(open_ch)
        if start == -1:
            continue
        depth = 0
        for i in range(start, len(text)):
            if text[i] == open_ch:
                depth += 1
            elif text[i] == close_ch:
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i + 1])
                    except json.JSONDecodeError:
                        break
    return None
