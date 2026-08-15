# -*- coding: utf-8 -*-
"""GitLab REST API adapter."""
from __future__ import annotations

from typing import List
from urllib.parse import quote

from ..schema import PRInfo
from ..utils.http import get, post
from .base import GitPlatform


class GitLabPlatform(GitPlatform):
    name = "gitlab"

    def __init__(self, token, api_url="https://gitlab.com/api/v4"):
        self.token = token
        self.api_url = api_url.rstrip("/")

    def _headers(self):
        return {"PRIVATE-TOKEN": self.token}

    def _project_id(self, repo):
        return quote(repo, safe="")

    def get_pr_info(self, repo, number):
        r = get(self.api_url + "/projects/" + self._project_id(repo)
                + "/merge_requests/" + str(number), headers=self._headers())
        return PRInfo(
            number=r.get("iid", 0), title=r.get("title", ""),
            url=r.get("web_url", ""), author=(r.get("author") or {}).get("username", ""),
            base_branch=r.get("target_branch", ""), head_branch=r.get("source_branch", ""),
            state=r.get("state", "open"), created_at=r.get("created_at", ""),
            updated_at=r.get("updated_at", ""),
        )

    def get_pr_diff(self, repo, number):
        r = get(self.api_url + "/projects/" + self._project_id(repo)
                + "/merge_requests/" + str(number) + "/changes", headers=self._headers())
        return "\n".join(c.get("diff", "") for c in r.get("changes", []))

    def list_open_prs(self, repo, limit=100):
        r = get(self.api_url + "/projects/" + self._project_id(repo)
                + "/merge_requests?state=opened&per_page=" + str(limit), headers=self._headers())
        out = []
        for mr in r:
            out.append(PRInfo(
                number=mr.get("iid", 0), title=mr.get("title", ""),
                url=mr.get("web_url", ""), author=(mr.get("author") or {}).get("username", ""),
                base_branch=mr.get("target_branch", ""), head_branch=mr.get("source_branch", ""),
                state=mr.get("state", "open"), created_at=mr.get("created_at", ""),
                updated_at=mr.get("updated_at", ""),
            ))
        return out

    def comment(self, repo, number, body):
        post(self.api_url + "/projects/" + self._project_id(repo)
             + "/merge_requests/" + str(number) + "/notes", {"body": body},
             headers=self._headers())
