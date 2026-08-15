# -*- coding: utf-8 -*-
"""JSON report renderer."""
from __future__ import annotations

import json


def render(result) -> str:
    return json.dumps(result.to_dict(), ensure_ascii=False, indent=2)
