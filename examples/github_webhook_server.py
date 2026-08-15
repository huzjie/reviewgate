# -*- coding: utf-8 -*-
"""Minimal webhook server using reviewgate's FastAPI app."""
from reviewgate.api.app import create_app

app = create_app()

# Run with:
#   uvicorn github_webhook_server:app --host 0.0.0.0 --port 8000
