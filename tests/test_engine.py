# -*- coding: utf-8 -*-
from reviewgate.core.engine import ReviewEngine
from reviewgate.config import Config
from tests.conftest import SAMPLE_DIFF, SECRET_DIFF


def test_review_diff_static():
    engine = ReviewEngine(config=Config({"provider": "mock"}))
    result = engine.review_diff(SAMPLE_DIFF, target="pr", use_llm=False)
    assert result.verdict in ("approve", "comment", "request_changes")
    assert 0 <= result.score <= 100
    # sample diff has hardcoded password + os.system -> should flag
    assert len(result.findings) >= 1


def test_review_diff_empty():
    engine = ReviewEngine()
    result = engine.review_diff("", target="pr")
    assert result.files == 0


def test_review_diff_with_mock_llm():
    engine = ReviewEngine(config=Config({"provider": "mock"}))
    result = engine.review_diff(SECRET_DIFF, target="pr", use_llm=True)
    assert len(result.findings) >= 1
