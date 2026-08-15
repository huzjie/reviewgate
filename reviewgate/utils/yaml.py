# -*- coding: utf-8 -*-
"""Minimal YAML subset loader (stdlib-only).

Supports nested mappings, sequences of scalars, scalars, quoted strings and
comments — the common subset used by reviewgate config files. This avoids a
hard dependency on PyYAML for the zero-dependency core kernel.
"""
from __future__ import annotations

import re
from typing import Any


def _strip_comment(s):
    in_s = in_d = False
    for i, ch in enumerate(s):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        elif ch == "#" and not in_s and not in_d:
            return s[:i]
    return s


def _split_kv(line):
    in_s = in_d = False
    for i, ch in enumerate(line):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        elif ch == ":" and not in_s and not in_d:
            return line[:i].strip(), line[i + 1:].strip()
    return None


def _scalar(s):
    s = s.strip()
    if s == "" or s == "~" or s.lower() == "null":
        return None
    if s in ("true", "True", "TRUE"):
        return True
    if s in ("false", "False", "FALSE"):
        return False
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    if s == "[]":
        return []
    if s == "{}":
        return {}
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        return [_scalar(x) for x in inner.split(",")] if inner else []
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"-?\d+\.\d+", s):
        return float(s)
    return s


def load_yaml(text):
    """Parse a YAML document into a Python object (dict at top level)."""
    if not text:
        return {}
    lines = []
    for raw in text.splitlines():
        stripped = _strip_comment(raw)
        if not stripped.strip():
            continue
        indent = len(stripped) - len(stripped.lstrip(" "))
        lines.append((indent, stripped.strip()))
    val, _ = _parse_block(lines, 0, lines[0][0] if lines else 0)
    return val if isinstance(val, dict) else {}


def _parse_block(lines, i, indent):
    if i >= len(lines):
        return {}, i
    if lines[i][1].startswith("- "):
        return _parse_list(lines, i, indent)
    return _parse_map(lines, i, indent)


def _parse_map(lines, i, indent):
    result = {}
    while i < len(lines):
        ind, content = lines[i]
        if ind < indent:
            break
        if content.startswith("- "):
            break
        if ind > indent:
            i += 1
            continue
        kv = _split_kv(content)
        if kv is None:
            i += 1
            continue
        key, val = kv
        key = key.strip()
        if val == "" or val in ("|", ">"):
            if i + 1 < len(lines) and lines[i + 1][0] > ind:
                sub, i = _parse_block(lines, i + 1, lines[i + 1][0])
                result[key] = sub
            else:
                result[key] = ""
                i += 1
        else:
            result[key] = _scalar(val)
            i += 1
    return result, i


def _parse_list(lines, i, indent):
    result = []
    while i < len(lines):
        ind, content = lines[i]
        if ind < indent:
            break
        if not content.startswith("- "):
            break
        val = content[2:].strip()
        if val == "":
            if i + 1 < len(lines) and lines[i + 1][0] > ind:
                sub, i = _parse_block(lines, i + 1, lines[i + 1][0])
                result.append(sub)
            else:
                result.append(None)
                i += 1
        elif _split_kv(val) is not None:
            key, v = _split_kv(val)
            item = {key.strip(): _scalar(v)}
            i += 1
            if i < len(lines) and lines[i][0] > indent:
                sub, i = _parse_map(lines, i, lines[i][0])
                item.update(sub)
            result.append(item)
        else:
            result.append(_scalar(val))
            i += 1
    return result, i


def parse_multi(text):
    """Parse a stream of YAML documents (rarely used)."""
    return [load_yaml(text)]
