# -*- coding: utf-8 -*-
"""Rule registry — builds the default rule set."""
from __future__ import annotations

from .base import Rule
from .security import COMMAND_INJECTION, HARDCODED_CREDS, PATH_TRAVERSAL, SECRETS, SQL_INJECTION, XSS
from .quality import COMPLEXITY, DUPLICATION, ERROR_HANDLING, MAGIC_NUMBER, TODO
from .style import FORMATTING, LINE_LENGTH, NAMING
from .testing import CI_GAMING, TEST_COVERAGE
from .deps import PINNING, VULNERABILITY
from .performance import HOT_PATH

ALL_RULES = [
    SECRETS, SQL_INJECTION, XSS, PATH_TRAVERSAL, COMMAND_INJECTION, HARDCODED_CREDS,
    COMPLEXITY, DUPLICATION, ERROR_HANDLING, MAGIC_NUMBER, TODO,
    NAMING, FORMATTING, LINE_LENGTH,
    CI_GAMING, TEST_COVERAGE,
    PINNING, VULNERABILITY,
    HOT_PATH,
]


def all_rules():
    return list(ALL_RULES)


def get_rules(categories=None, enabled=None, severity_min="low"):
    """Filter rules by category, explicit ids, and minimum severity."""
    from ..utils.text import severity_rank
    rules = list(ALL_RULES)
    if categories:
        rules = [r for r in rules if r.category in categories]
    if enabled:
        rules = [r for r in rules if r.id in enabled or r.id.split(".")[0] in enabled]
    rules = [r for r in rules if severity_rank(r.severity) <= severity_rank(severity_min)]
    return rules
