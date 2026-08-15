# -*- coding: utf-8 -*-
"""Flag new source files without a corresponding test."""
from __future__ import annotations

import os

from ...schema import FileDiff, Finding
from ..base import Rule

_SKIP_DIRS = ("tests", "test", "__pycache__")


class TestCoverageRule(Rule):
    id = "testing.test_coverage"
    category = "testing"
    severity = "info"
    message = "Missing test coverage"

    def check(self, fdiff):
        out = []
        p = fdiff.path
        if not p.endswith(".py"):
            return out
        parts = p.split("/")
        if any(s in _SKIP_DIRS for s in parts):
            return out
        base = os.path.splitext(p)[0]
        candidate = "test_" + os.path.basename(base) + ".py"
        out.append(self._find(
            fdiff, 1, "New/changed source module may lack tests (" + candidate + ")",
            suggestion="Add or update unit tests for this change.",
            severity="info", confidence=0.4))
        return out


TEST_COVERAGE = TestCoverageRule()
