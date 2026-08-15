# -*- coding: utf-8 -*-
from reviewgate.report.renderer import render_report, SUPPORTED_FORMATS
from reviewgate.schema import ReviewResult, Finding


def _result():
    return ReviewResult(target="pr", verdict="request_changes", score=40.0,
                        findings=[Finding(rule_id="x", severity="high", file="a.py",
                                          line=1, message="bad thing")])


def test_json():
    out = render_report(_result(), "json")
    assert '"verdict"' in out


def test_markdown():
    out = render_report(_result(), "markdown")
    assert "Request Changes" in out
    assert "bad thing" in out


def test_html():
    out = render_report(_result(), "html")
    assert "<html" in out.lower()


def test_sarif():
    out = render_report(_result(), "sarif")
    assert "2.1.0" in out
    assert '"results"' in out


def test_formats():
    assert "sarif" in SUPPORTED_FORMATS
