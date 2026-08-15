# -*- coding: utf-8 -*-
"""Bitbucket Cloud REST API adapter."""
from __future__ import annotations

import base64
from typing import List

from ..schema import PRInfo
from ..utils.http import get, post
from .base import GitPlatform


class BitbucketPlatform(GitPlatform):
    name = "bitbucket"

    def __init__(self, username, app_password, api_url="https://api.bitbucket.org/2.0"):
        self.username = username
        self.app_password = app_password
        self.api_url = api_url.rstrip("/")
        token = base64.b64encode((username + ":" + app_password).encode()).decode()
        self._auth = "Basic " + token

    def _headers(self):
        return {"Authorization": self._auth}

    def get_pr_info(self, repo, number):
        r = get(self.api_url + "/repositories/" + repo + "/pullrequests/" + str(number),
                headers=self._headers())
        author = (r.get("author") or {}).get("display_name", "")
        return PRInfo(
            number=r.get("id", 0), title=r.get("title", ""),
            url=(r.get("links") or {}).get("html", {}).get("href", ""),
            author=author,
            base_branch=(r.get("destination") or {}).get("branch", {}).get("name", ""),
            head_branch=(r.get("source") or {}).get("branch", {}).get("name", ""),
            state=r.get("state", "open"), created_at=r.get("created_on", ""),
            updated_at=r.get("updated_on", ""),
        )

    def _raw_get(self, url):
        import urllib.request
        req = urllib.request.Request(url)
        req.add_header("Authorization", self._auth)
        req.add_header("User-Agent", "reviewgate/0.1")
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.read().decode("utf-8", "replace")

    def get_pr_diff(self, repo, number):
        return self._raw_get(self.api_url + "/repositories/" + repo
                             + "/pullrequests/" + str(number) + "/diff")

    def list_open_prs(self, repo, limit=100):
        r = get(self.api_url + "/repositories/" + repo + "/pullrequests?state=OPEN&pagelen="
                + str(limit), headers=self._headers())
        out = []
        for pr in r.get("values", []):
            out.append(PRInfo(
                number=pr.get("id", 0), title=pr.get("title", ""),
                url=(pr.get("links") or {}).get("html", {}).get("href", ""),
                author=(pr.get("author") or {}).get("display_name", ""),
                base_branch=(pr.get("destination") or {}).get("branch", {}).get("name", ""),
                head_branch=(pr.get("source") or {}).get("branch", {}).get("name", ""),
                state=pr.get("state", "open"), created_at=pr.get("created_on", ""),
                updated_at=pr.get("updated_on", ""),
            ))
        return out

    def comment(self, repo, number, body):
        post(self.api_url + "/repositories/" + repo + "/pullrequests/" + str(number)
             + "/comments", {"content": {"raw": body}}, headers=self._headers())
