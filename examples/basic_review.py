# -*- coding: utf-8 -*-
"""Minimal example: review a diff end-to-end with the mock provider (offline)."""
from reviewgate.config import load_config
from reviewgate.core.engine import ReviewEngine
from reviewgate.report.renderer import render_report

from sample_diff import SAMPLE_DIFF


def main():
    cfg = load_config("config.example.yaml")  # provider=mock -> offline
    engine = ReviewEngine(config=cfg)
    result = engine.review_diff(SAMPLE_DIFF, target="example-pr")
    print(render_report(result, "markdown"))


if __name__ == "__main__":
    main()
