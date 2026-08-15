# -*- coding: utf-8 -*-
"""Text helpers: truncation, token estimation, severity parsing."""
from __future__ import annotations

from typing import List


def estimate_tokens(text: str) -> int:
    """Rough token estimate (4 chars per token for CJK-aware text)."""
    if not text:
        return 0
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    ascii_chars = max(0, len(text) - cjk)
    return ascii_chars // 4 + cjk


def truncate(text: str, max_tokens: int = 4000) -> str:
    if estimate_tokens(text) <= max_tokens:
        return text
    budget = max_tokens * 4
    return text[:budget] + "\n...[truncated]"


def severity_rank(sev: str) -> int:
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
    return order.get(sev, 4)


def meets_severity(sev: str, minimum: str) -> bool:
    return severity_rank(sev) <= severity_rank(minimum)


def indent(text: str, n: int = 2, char: str = " ") -> str:
    pad = char * n
    return "\n".join(pad + ln if ln.strip() else ln for ln in text.splitlines())


def wrap_code_block(lang: str, code: str) -> str:
    return f"```{lang}\n{code}\n```"


def split_lines_keep(text: str, max_len: int) -> List[str]:
    out: List[str] = []
    for ln in text.splitlines():
        while len(ln) > max_len:
            out.append(ln[:max_len])
            ln = ln[max_len:]
        out.append(ln)
    return out
