# -*- coding: utf-8 -*-
from tests.conftest import make_fdiff


def test_secrets_rule():
    from reviewgate.rules.security.secrets import SECRETS
    f = make_fdiff(path="config.py", added=["API_KEY = \"ghp_123456789012345678901234567890123456\""])
    findings = SECRETS.check(f)
    assert any("Hardcoded secret" in x.message for x in findings)


def test_sql_injection():
    from reviewgate.rules.security.sql_injection import SQL_INJECTION
    f = make_fdiff(added=["query = \"SELECT * FROM users WHERE id=\" + user_id"])
    assert len(SQL_INJECTION.check(f)) == 1


def test_xss():
    from reviewgate.rules.security.xss import XSS
    f = make_fdiff(added=["el.innerHTML = userInput"])
    assert len(XSS.check(f)) == 1


def test_path_traversal():
    from reviewgate.rules.security.path_traversal import PATH_TRAVERSAL
    f = make_fdiff(added=["open(\"../etc/passwd\")"])
    assert len(PATH_TRAVERSAL.check(f)) == 1


def test_command_injection():
    from reviewgate.rules.security.command_injection import COMMAND_INJECTION
    f = make_fdiff(added=["os.system(cmd)"])
    assert len(COMMAND_INJECTION.check(f)) == 1
