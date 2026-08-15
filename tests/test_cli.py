# -*- coding: utf-8 -*-
from reviewgate.cli import build_parser


def test_parser():
    p = build_parser()
    args = p.parse_args(["review", "--diff", "x", "--format", "json"])
    assert args.diff == "x"
    assert args.format == "json"


def test_parser_rules():
    p = build_parser()
    args = p.parse_args(["rules"])
    assert args.command == "rules"
