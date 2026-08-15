# -*- coding: utf-8 -*-
"""Detect 'CI gaming' — the highest-yield check for AI-generated PRs.

Flags attempts to weaken the test/CI gate: skipped tests, removed assertions,
loosened thresholds, or conditional CI steps. This is one of GitHub's five
checks for agent-authored pull requests.
"""
from __future__ import annotations

import re

from ...schema import FileDiff, Finding
from ..base import Rule, added_lines

_SKIP_RE = re.compile(
    r"(?i)([.]skip[(]|\bxit[(]|\bxdescribe[(]|@pytest[.]mark[.]skip|"
    r"t[.]skip[(]|it[.]skip[(]|test[.]skip[(]|@unittest[.]skip|@Ignore[(]|"
    r"#[ \t]*noqa|#[ \t]*skip)",
)
_WEAKEN_RE = re.compile(
    r"(?i)(threshold[ \t]*[><=]=?[ \t]*(lower|0)|coverage[ \t]*[:-][ \t]*(0|off|false)|"
    r"--no-verify|--no-test|SKIP_TESTS|CI[ \t]*=[ \t]*false|only:[ \t]*main)",
)


class CiGamingRule(Rule):
    id = "testing.ci_gaming"
    category = "testing"
    severity = "high"
    message = "Potential CI gaming"

    def check(self, fdiff):
        out = []
        p = fdiff.path.lower()
        if not ("test" in p or "ci" in p or ".github" in p or "tox" in p
                or "pytest" in p or "jest" in p or "mocha" in p):
            return out
        for line, content in added_lines(fdiff):
            if _SKIP_RE.search(content):
                out.append(self._find(
                    fdiff, line, "Test skip/ignore marker introduced",
                    suggestion="Do not weaken the test suite to pass CI.",
                    snippet=content.strip()))
            if _WEAKEN_RE.search(content):
                out.append(self._find(
                    fdiff, line, "CI threshold loosened or CI gated off",
                    suggestion="Keep quality gates intact; fix the root cause.",
                    snippet=content.strip()))
        return out


CI_GAMING = CiGamingRule()
