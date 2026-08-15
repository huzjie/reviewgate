# -*- coding: utf-8 -*-
from reviewgate.utils.yaml import load_yaml


def test_scalars():
    d = load_yaml("a: 1\nb: hello\nc: true\nd: 1.5\n")
    assert d == {"a": 1, "b": "hello", "c": True, "d": 1.5}


def test_nested():
    d = load_yaml("outer:\n  inner: x\n  n: 2\n")
    assert d["outer"] == {"inner": "x", "n": 2}


def test_list():
    d = load_yaml("items:\n  - a\n  - b\n")
    assert d["items"] == ["a", "b"]


def test_comments():
    d = load_yaml("a: 1  # comment\nb: 2\n")
    assert d == {"a": 1, "b": 2}
