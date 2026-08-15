# -*- coding: utf-8 -*-
"""Static analysis rules for reviewgate.

Rules are grouped by category (security / quality / style / testing / deps /
performance). Each rule is a small callable that scans a FileDiff and emits
`Finding` objects.
"""
from .base import Rule, added_lines, run_rules
from .registry import get_rules, all_rules

__all__ = ["Rule", "added_lines", "run_rules", "get_rules", "all_rules"]
