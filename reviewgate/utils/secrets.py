# -*- coding: utf-8 -*-
"""Secret & credential detection patterns used by the static security rules."""
from __future__ import annotations

import re

# High-confidence secret patterns. Matched against *added* lines only.
# Deliberately avoid word-boundary/backslash-heavy patterns for portability.
SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("GitHub Token", re.compile(r"ghp_[A-Za-z0-9]{36,}")),
    ("GitHub Token (new)", re.compile(r"github_pat_[A-Za-z0-9_]{22,}")),
    ("GitLab Token", re.compile(r"glpat-[A-Za-z0-9_-]{20,}")),
    ("Slack Token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("OpenAI Key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("Stripe Live Key", re.compile(r"sk_live_[0-9a-zA-Z]{16,}")),
    ("Stripe Secret", re.compile(r"rk_live_[0-9a-zA-Z]{16,}")),
    ("Google API Key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("Private Key", re.compile(r"BEGIN [A-Z ]*PRIVATE KEY")),
    ("JWT Token", re.compile(r"eyJ[A-Za-z0-9_-]{8,}[.][A-Za-z0-9_-]{8,}[.][A-Za-z0-9_-]{8,}")),
    ("Password Assignment", re.compile(r"(?i)(password|passwd|pwd|secret|token)[ \t]*[:=][ \t]*[^ \t]")),
    ("API Key Assignment", re.compile(r"(?i)(api[_-]?key|apikey|access[_-]?key)[ \t]*[:=][ \t]*[^ \t]")),
]

# Patterns that look like secrets but are safe placeholders / examples.
FALSE_POSITIVE_RE = re.compile(
    r"(?i)(example|placeholder|dummy|redacted|changeme|your[_-]?token|xxxx|<[^>]+>)"
)


def scan_line(line):
    """Return list of (name, matched_text) secret hits for one line."""
    hits = []
    if FALSE_POSITIVE_RE.search(line):
        return hits
    for name, pat in SECRET_PATTERNS:
        m = pat.search(line)
        if m:
            hits.append((name, m.group(0)))
    return hits
