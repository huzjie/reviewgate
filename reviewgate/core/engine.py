# -*- coding: utf-8 -*-
"""Review engine — orchestrates the full review pipeline.

Pipeline: parse diff -> chunk -> static rules + LLM review per chunk ->
aggregate -> score -> verdict.
"""
from __future__ import annotations

import time

from ..providers.base import LLMProvider
from ..providers.registry import create_provider
from ..rules.registry import get_rules
from ..rules.base import run_rules
from ..schema import FileDiff, Finding, ReviewResult
from .aggregator import aggregate
from .chunker import chunk_diff
from .differ import parse_diff


class ReviewEngine:
    """End-to-end review engine."""

    def __init__(self, config=None):
        self.config = config
        self.provider = None
        self._provider_name = "mock"
        self._chunk_lines = 2000
        self._severity_min = "low"
        self._enabled = None
        self._categories = None
        if config is not None:
            self._configure(config)

    def _configure(self, cfg):
        self._provider_name = cfg.get("provider") or "mock"
        self._chunk_lines = int(cfg.get("chunk_lines") or 2000)
        rules_cfg = cfg.get("rules") or {}
        if isinstance(rules_cfg, dict):
            self._severity_min = rules_cfg.get("severity_min") or "low"
            self._enabled = rules_cfg.get("enabled") or None
            self._categories = rules_cfg.get("categories") or None

    def review_diff(self, diff_text, target="PR", use_llm=True):
        """Review a unified diff string end to end."""
        files = parse_diff(diff_text)
        if not files:
            return ReviewResult(target=target, provider=self._provider_name,
                                summary="No file changes detected.")

        # 1. static analysis
        rules = get_rules(self._categories, self._enabled, self._severity_min)
        static_findings = run_rules(files, rules)
        static_result = ReviewResult(
            target=target, provider="static", files=len(files),
            additions=sum(f.additions for f in files),
            deletions=sum(f.deletions for f in files),
            findings=static_findings,
        )

        # 2. LLM review per chunk
        llm_results = []
        if use_llm:
            provider = self._get_provider()
            chunks = chunk_diff(files, self._chunk_lines)
            for i, chunk in enumerate(chunks):
                try:
                    findings = provider.review(chunk, max_tokens=2048)
                except Exception as e:
                    findings = [Finding(
                        rule_id="engine.provider_error", category="quality",
                        severity="info", message="LLM review failed: " + str(e),
                        source="static", confidence=1.0)]
                llm_results.append(ReviewResult(
                    target=target + "#chunk" + str(i), provider=self._provider_name,
                    findings=findings,
                ))

        # 3. aggregate everything
        merged = aggregate([static_result] + llm_results, target=target,
                           provider=self._provider_name)
        merged.generated_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        return merged

    def _get_provider(self):
        if self.provider is None:
            if self.config is not None:
                self.provider = create_provider(self.config)
            else:
                from ..providers.mock import MockProvider
                self.provider = MockProvider()
        return self.provider
