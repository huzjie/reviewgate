# -*- coding: utf-8 -*-
"""reviewgate command-line interface."""
from __future__ import annotations

import argparse
import json
import sys

from .version import __version__, __prog__


def _load_config(path):
    from .config import load_config
    return load_config(path)


def cmd_review(args):
    from .config import load_config
    from .core.engine import ReviewEngine
    from .report.renderer import render_report, write_report

    cfg = load_config(args.config)
    if args.diff:
        diff = args.diff
    elif args.diff_file:
        diff = open(args.diff_file, encoding="utf-8").read()
    else:
        diff = sys.stdin.read()
    engine = ReviewEngine(config=cfg)
    result = engine.review_diff(diff, target=args.target, use_llm=not args.no_llm)
    fmt = args.format
    if args.output:
        write_report(result, args.output, fmt)
        print("report written to " + args.output)
    else:
        print(render_report(result, fmt))
    return 0


def cmd_rules(args):
    from .rules.registry import all_rules
    for r in all_rules():
        print("  {:<28} {:<10} {:<8} {}".format(r.id, r.category, r.severity, r.message))
    return 0


def cmd_providers(args):
    from .providers.registry import OPENAI_COMPAT_BASES
    print("OpenAI-compatible:", ", ".join(sorted(OPENAI_COMPAT_BASES)))
    print("Native:", "anthropic, gemini, ollama")
    print("Offline:", "mock")
    return 0


def cmd_serve(args):
    try:
        import uvicorn
        from .api.app import create_app
    except ImportError:
        print("FastAPI/uvicorn not installed. Run: pip install reviewgate[api]")
        return 1
    app = create_app()
    uvicorn.run(app, host=args.host, port=args.port)
    return 0


def cmd_doctor(args):
    import platform
    print("reviewgate", __version__)
    print("python   ", platform.python_version())
    print("platform ", platform.platform())
    # check git
    import shutil
    print("git      ", shutil.which("git") or "NOT FOUND")
    # config
    from .config import load_config
    try:
        cfg = load_config(args.config)
        print("provider ", cfg.get("provider"))
        print("config   ", args.config, "OK")
    except Exception as e:  # noqa: BLE001
        print("config   ", args.config, "ERROR:", e)
    return 0


def cmd_sweep(args):
    from .config import load_config
    from .git.factory import create_platform
    from .governance.sweeper import Sweeper
    cfg = load_config(args.config)
    platform = create_platform(cfg)
    repos = args.repos.split(",") if args.repos else (cfg.get("repos") or [])
    sweeper = Sweeper(platform, repos=repos)
    report = sweeper.sweep(use_llm=not args.no_llm)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog=__prog__, description="AI-Powered Code Review & PR Governance")
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--config", default="config.yaml", help="config file path")

    sub = p.add_subparsers(dest="command")

    r = sub.add_parser("review", help="review a diff")
    r.add_argument("--diff", help="inline diff text")
    r.add_argument("--diff-file", help="path to a diff file")
    r.add_argument("--target", default="PR", help="review target label")
    r.add_argument("--format", default="markdown", choices=["json", "markdown", "md", "html", "sarif"])
    r.add_argument("--output", help="write report to a file")
    r.add_argument("--no-llm", action="store_true", help="static rules only")
    r.set_defaults(func=cmd_review)

    sub.add_parser("rules", help="list static rules").set_defaults(func=cmd_rules)
    sub.add_parser("providers", help="list LLM providers").set_defaults(func=cmd_providers)

    s = sub.add_parser("serve", help="start the FastAPI control plane")
    s.add_argument("--host", default="0.0.0.0")
    s.add_argument("--port", type=int, default=8000)
    s.set_defaults(func=cmd_serve)

    sub.add_parser("doctor", help="check environment").set_defaults(func=cmd_doctor)

    sw = sub.add_parser("sweep", help="governance sweep across repos")
    sw.add_argument("--repos", help="comma-separated repos")
    sw.add_argument("--no-llm", action="store_true")
    sw.set_defaults(func=cmd_sweep)

    return p


def main(argv=None):
    p = build_parser()
    args = p.parse_args(argv)
    if not getattr(args, "command", None):
        p.print_help()
        return 0
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
