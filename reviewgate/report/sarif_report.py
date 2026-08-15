# -*- coding: utf-8 -*-
"""SARIF 2.1.0 report renderer (for GitHub Code Scanning upload)."""
from __future__ import annotations

import json

from .base import sort_findings


def render(result, rule_map=None) -> str:
    rule_map = rule_map or {}
    rules = {}
    results = []
    for f in sort_findings(result.findings):
        rid = f.rule_id or "reviewgate.rule"
        if rid not in rules:
            rules[rid] = {
                "id": rid,
                "name": rid,
                "shortDescription": {"text": f.message or rid},
            }
        results.append({
            "ruleId": rid,
            "level": _level(f.severity),
            "message": {"text": f.message or ""},
            "locations": [{
                "physicalLocation": {
                    "artifactLocation": {"uri": f.file or ""},
                    "region": {"startLine": f.line or 1},
                }
            }],
        })
    sarif = {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {"driver": {"name": "reviewgate",
                               "informationUri": "https://github.com/huzjie/reviewgate",
                               "rules": list(rules.values())}},
            "results": results,
        }],
    }
    return json.dumps(sarif, indent=2)


def _level(sev):
    return {"critical": "error", "high": "error", "medium": "warning",
            "low": "note", "info": "note"}.get(sev, "warning")
