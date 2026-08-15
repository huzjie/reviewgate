# -*- coding: utf-8 -*-
"""Unified-diff parser (stdlib-only).

Parses `git diff` / GitHub pull-request diffs into structured FileDiff objects.
"""
from __future__ import annotations

import re
from typing import List, Optional

from ..exceptions import DiffParseError
from ..schema import FileDiff, Hunk

_HUNK_RE = re.compile(
    r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@"
)
_FILE_HEADER = re.compile(r"^diff --git a/(.*?) b/(.*?)$")
_OLD_RE = re.compile(r"^--- (?:a/)?(.*)$")
_NEW_RE = re.compile(r"^\+\+\+ (?:b/)?(.*)$")


def parse_diff(text: str) -> List[FileDiff]:
    """Parse a unified diff string into FileDiff objects."""
    if not text or not text.strip():
        return []
    files: List[FileDiff] = []
    cur: Optional[FileDiff] = None
    cur_hunk: Optional[Hunk] = None

    lines = text.splitlines()
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.startswith("diff --git "):
            m = _FILE_HEADER.match(line)
            if m:
                cur = FileDiff(old_path=m.group(1), new_path=m.group(2))
                files.append(cur)
            else:
                cur = FileDiff()
                files.append(cur)
            cur_hunk = None
            i += 1
            continue
        if cur is None:
            i += 1
            continue
        if line.startswith("index "):
            i += 1
            continue
        if line.startswith("new file mode "):
            cur.new_file = True
            i += 1
            continue
        if line.startswith("deleted file mode "):
            cur.deleted_file = True
            i += 1
            continue
        if line.startswith("similarity index "):
            cur.renamed = True
            i += 1
            continue
        if line.startswith("Binary files "):
            cur.binary = True
            i += 1
            continue
        if line.startswith("rename from "):
            cur.renamed = True
            i += 1
            continue
        if line.startswith("rename to "):
            cur.renamed = True
            i += 1
            continue
        m_old = _OLD_RE.match(line)
        if m_old and i + 1 < n and _NEW_RE.match(lines[i + 1]):
            cur.old_path = m_old.group(1)
            m_new = _NEW_RE.match(lines[i + 1])
            cur.new_path = m_new.group(1)
            i += 2
            continue
        m = _HUNK_RE.match(line)
        if m:
            cur_hunk = Hunk(
                header=line,
                old_start=int(m.group(1)),
                old_count=int(m.group(2) or 1),
                new_start=int(m.group(3)),
                new_count=int(m.group(4) or 1),
            )
            cur.hunks.append(cur_hunk)
            i += 1
            continue
        if cur_hunk is not None:
            cur_hunk.lines.append(line)
            if line.startswith("+") and not line.startswith("+++"):
                cur.additions += 1
            elif line.startswith("-") and not line.startswith("---"):
                cur.deletions += 1
        i += 1

    return files


def extract_added_lines(fdiff: FileDiff) -> List[str]:
    """Return added lines (strip leading '+') with 1-based line numbers."""
    out: List[str] = []
    ln = fdiff.hunks[0].new_start if fdiff.hunks else 1
    for h in fdiff.hunks:
        ln = h.new_start
        for raw in h.lines:
            if raw.startswith("+") and not raw.startswith("+++"):
                out.append(raw[1:])
            if raw.startswith("-") and not raw.startswith("---"):
                continue
            else:
                ln += 1
    return out
