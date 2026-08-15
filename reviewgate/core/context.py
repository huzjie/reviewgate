# -*- coding: utf-8 -*-
"""Build review context: combine diff chunks with metadata."""
from __future__ import annotations

from ..schema import ReviewResult


def describe_files(files):
    """Summarize the file set for the reviewer."""
    return "\n".join(f.path + " (+" + str(f.additions) + "/-" + str(f.deletions) + ")"
                     for f in files)


def empty_result(target, provider="mock"):
    return ReviewResult(target=target, provider=provider)
