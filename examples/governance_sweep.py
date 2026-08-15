# -*- coding: utf-8 -*-
"""Example: sweep open PRs across repos and print governance metrics."""
from reviewgate.config import load_config
from reviewgate.git.factory import create_platform
from reviewgate.governance.sweeper import Sweeper


def main():
    cfg = load_config("config.yaml")
    platform = create_platform(cfg)  # platform=github + token required
    repos = cfg.get("repos") or ["owner/repo"]
    sweeper = Sweeper(platform, repos=repos)
    report = sweeper.sweep(use_llm=False)
    print("Open/merge ratio:", report["summary"]["open_to_merge_ratio"])
    for repo, data in report["repos"].items():
        print(repo, "->", data.get("metrics", {}))


if __name__ == "__main__":
    main()
