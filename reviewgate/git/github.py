# -*- coding: utf-8 -*-
"""GitHub REST API adapter."""
from __future__ import annotations

from typing import List

from ..schema import PRInfo
from ..utils.http import get, post
from .base import GitPlatform


class GitHubPlatform(GitPlatform):
    name = "github"

    def __init__(self, token, api_url="https://api.github.com"):
        self.token = token
        self.api_url = api_url.rstrip("/")

    def _headers(self, accept=None):
        h = {"Accept": accept or "application/vnd.github+json",
             "Authorization": "token " + self.token}
        return h

    def get_pr_info(self, repo, number):
        r = get(self.api_url + "/repos/" + repo + "/pulls/" + str(number),
                headers=self._headers())
        return PRInfo(
            number=r.get("number", 0), title=r.get("title", ""),
            url=r.get("html_url", ""), author=(r.get("user") or {}).get("login", ""),
            base_branch=(r.get("base") or {}).get("ref", ""),
            head_branch=(r.get("head") or {}).get("ref", ""),
            state=r.get("state", "open"), created_at=r.get("created_at", ""),
            updated_at=r.get("updated_at", ""), additions=r.get("additions", 0),
            deletions=r.get("deletions", 0), changed_files=r.get("changed_files", 0),
            requested_reviewers=[u.get("login", "") for u in r.get("requested_reviewers", [])],
        )

    def _raw_get(self, url):
        import urllib.request
        req = urllib.request.Request(url)
        req.add_header("Accept", "application/vnd.github.v3.diff")
        req.add_header("Authorization", "token " + self.token)
        req.add_header("User-Agent", "reviewgate/0.1")
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.read().decode("utf-8", "replace")

    def get_pr_diff(self, repo, number):
        return self._raw_get(self.api_url + "/repos/" + repo + "/pulls/" + str(number))

    def list_open_prs(self, repo, limit=100):
        r = get(self.api_url + "/repos/" + repo + "/pulls?state=open&per_page=" + str(limit),
                headers=self._headers())
        out = []
        for pr in r:
            out.append(PRInfo(
                number=pr.get("number", 0), title=pr.get("title", ""),
                url=pr.get("html_url", ""), author=(pr.get("user") or {}).get("login", ""),
                base_branch=(pr.get("base") or {}).get("ref", ""),
                head_branch=(pr.get("head") or {}).get("ref", ""),
                state=pr.get("state", "open"), created_at=pr.get("created_at", ""),
                updated_at=pr.get("updated_at", ""),
                requested_reviewers=[u.get("login", "") for u in pr.get("requested_reviewers", [])],
            ))
        return out

    def comment(self, repo, number, body):
        post(self.api_url + "/repos/" + repo + "/issues/" + str(number) + "/comments",
             {"body": body}, headers=self._headers())

    def request_changes(self, repo, number, body):
        post(self.api_url + "/repos/" + repo + "/pulls/" + str(number) + "/reviews",
             {"event": "REQUEST_CHANGES", "body": body}, headers=self._headers())

    def approve(self, repo, number):
        post(self.api_url + "/repos/" + repo + "/pulls/" + str(number) + "/reviews",
             {"event": "APPROVE", "body": "Approved by reviewgate."}, headers=self._headers())
