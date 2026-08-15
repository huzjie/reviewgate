# -*- coding: utf-8 -*-
"""Split large diffs into LLM-friendly chunks."""
from __future__ import annotations

from typing import List

from ..schema import FileDiff


def chunk_diff(files: List[FileDiff], max_lines: int = 2000) -> List[str]:
    """Group files into text chunks each below max_lines.

    Each chunk is a unified-diff text block. Files larger than max_lines are
    split by hunks.
    """
    chunks: List[str] = []
    buf: List[str] = []
    buf_len = 0

    def flush():
        nonlocal buf, buf_len
        if buf:
            chunks.append("\n".join(buf))
            buf = []
            buf_len = 0

    for f in files:
        if f.binary:
            flush()
            chunks.append(f"diff --git a/{f.old_path} b/{f.new_path}\n[Binary file, skipped]")
            continue
        whole = f.unified_text()
        n = whole.count("\n") + 1
        if n <= max_lines:
            if buf_len + n > max_lines:
                flush()
            buf.append(whole)
            buf_len += n
            continue
        # split large file by hunks
        flush()
        part: List[str] = [f"diff --git a/{f.old_path} b/{f.new_path}"]
        part_len = 1
        for h in f.hunks:
            hunk_txt = h.header + "\n" + "\n".join(h.lines)
            hn = hunk_txt.count("\n") + 1
            if part_len + hn > max_lines and len(part) > 1:
                chunks.append("\n".join(part))
                part = [f"diff --git a/{f.old_path} b/{f.new_path} (continued)"]
                part_len = 1
            part.append(hunk_txt)
            part_len += hn
        if len(part) > 1:
            chunks.append("\n".join(part))

    flush()
    return chunks
