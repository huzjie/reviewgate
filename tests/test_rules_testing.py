# -*- coding: utf-8 -*-
from tests.conftest import make_fdiff


def test_ci_gaming_skip():
    from reviewgate.rules.testing.ci_gaming import CI_GAMING
    f = make_fdiff(path="tests/test_x.py", added=["@pytest.mark.skip"])
    assert len(CI_GAMING.check(f)) == 1


def test_ci_gaming_threshold():
    from reviewgate.rules.testing.ci_gaming import CI_GAMING
    f = make_fdiff(path=".github/workflows/ci.yml", added=["coverage: off"])
    assert len(CI_GAMING.check(f)) == 1


def test_ci_gaming_ignores_non_test():
    from reviewgate.rules.testing.ci_gaming import CI_GAMING
    f = make_fdiff(path="src/app.py", added=["@pytest.mark.skip"])
    assert len(CI_GAMING.check(f)) == 0
