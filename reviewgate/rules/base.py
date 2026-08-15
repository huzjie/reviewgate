# -*- coding: utf-8 -*-
"""Rule base class + shared helpers."""
from __future__ import annotations

from typing import List, Tuple

from ..schema import FileDiff, Finding


def added_lines(fdiff):
    """Return (new_line_number, content) for every added line in a file diff."""
    out = []
    for h in fdiff.hunks:
        ln = h.new_start
        for raw in h.lines:
            if raw.startswith("+") and not raw.startswith("+++"):
                out.append((ln, raw[1:]))
                ln += 1
            elif raw.startswith("-") and not raw.startswith("---"):
                continue  # deletion -> no new line number
            else:
                ln += 1  # context line
    return out


class Rule:
    """Base class for a static rule."""

    id = ""
    category = "quality"
    severity = "medium"
    message = ""

    def check(self, fdiff):
        """Scan one file diff; return findings. Subclasses override this."""
        return []

    def _find(self, fdiff, line, message, suggestion="", snippet="",
              severity="", confidence=0.9):
        return Finding(
            rule_id=self.id, category=self.category,
            severity=severity or self.severity, file=fdiff.path,
            line=line, message=message, suggestion=suggestion,
            snippet=snippet, confidence=confidence, source="static",
        )


def run_rules(files, rules, max_per_file=25):
    """Run rules over files and flatten findings."""
    findings = []
    for f in files:
        if f.binary:
            continue
        per_file = 0
        for rule in rules:
            for fnd in rule.check(f):
                if per_file >= max_per_file:
                    break
                findings.append(fnd)
                per_file += 1
            if per_file >= max_per_file:
                break
    return findings
