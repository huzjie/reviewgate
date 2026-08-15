# -*- coding: utf-8 -*-
from tests.conftest import make_fdiff


def test_todo():
    from reviewgate.rules.quality.todo import TODO
    f = make_fdiff(added=["# TODO fix this"])
    assert len(TODO.check(f)) == 1


def test_bare_except():
    from reviewgate.rules.quality.error_handling import ERROR_HANDLING
    f = make_fdiff(added=["except:"])
    assert len(ERROR_HANDLING.check(f)) == 1


def test_duplication():
    from reviewgate.rules.quality.duplication import DUPLICATION
    f = make_fdiff(added=["result = compute(x)", "result = compute(x)", "result = compute(x)"])
    assert len(DUPLICATION.check(f)) >= 1
