# -*- coding: utf-8 -*-
"""Notifications: Slack webhook, generic webhook, console."""
from __future__ import annotations

import json
from typing import Dict

from ..utils.http import post


class Notifier:
    """Sends governance/review alerts to configured channels."""

    def __init__(self, slack_webhook: str = "", generic_webhook: str = ""):
        self.slack_webhook = slack_webhook
        self.generic_webhook = generic_webhook

    def notify(self, title: str, text: str, fields: Dict = None) -> None:
        payload = {"title": title, "text": text, "fields": fields or {}}
        if self.slack_webhook:
            self._slack(payload)
        if self.generic_webhook:
            self._generic(payload)
        if not (self.slack_webhook or self.generic_webhook):
            print("[notify] " + title + ": " + text)

    def _slack(self, payload):
        blocks = [{"type": "section", "text": {"type": "mrkdwn",
                  "text": "*" + payload["title"] + "*\n" + payload["text"]}}]
        post(self.slack_webhook, {"blocks": blocks})

    def _generic(self, payload):
        post(self.generic_webhook, payload)
