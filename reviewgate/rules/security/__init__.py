# -*- coding: utf-8 -*-
"""Security static rules."""
from .secrets import SECRETS
from .sql_injection import SQL_INJECTION
from .xss import XSS
from .path_traversal import PATH_TRAVERSAL
from .command_injection import COMMAND_INJECTION
from .hardcoded_creds import HARDCODED_CREDS

__all__ = ["SECRETS", "SQL_INJECTION", "XSS", "PATH_TRAVERSAL",
           "COMMAND_INJECTION", "HARDCODED_CREDS"]
