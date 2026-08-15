# -*- coding: utf-8 -*-
"""Git platform factory from config."""
from __future__ import annotations

from ..exceptions import ConfigError
from .base import GitPlatform
from .local import LocalGitPlatform
from .github import GitHubPlatform
from .gitlab import GitLabPlatform
from .bitbucket import BitbucketPlatform


def create_platform(cfg=None) -> GitPlatform:
    """Create a git platform from config (defaults to local)."""
    if cfg is None:
        return LocalGitPlatform()
    git_cfg = cfg.get("git") or {}
    platform = (git_cfg.get("platform") or "local").lower()
    token = git_cfg.get("token") or ""
    base_url = git_cfg.get("base_url") or ""
    repo_dir = git_cfg.get("repo_dir") or "."

    if platform == "local":
        return LocalGitPlatform(repo_dir=repo_dir)
    if platform == "github":
        if not token:
            raise ConfigError("github platform requires git.token")
        return GitHubPlatform(token=token, api_url=base_url or "https://api.github.com")
    if platform == "gitlab":
        if not token:
            raise ConfigError("gitlab platform requires git.token")
        return GitLabPlatform(token=token, api_url=base_url or "https://gitlab.com/api/v4")
    if platform == "bitbucket":
        username = git_cfg.get("username") or ""
        if not (username and token):
            raise ConfigError("bitbucket platform requires git.username and git.token")
        return BitbucketPlatform(username=username, app_password=token,
                                 api_url=base_url or "https://api.bitbucket.org/2.0")
    raise ConfigError("unknown git platform: " + platform)
