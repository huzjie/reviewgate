# -*- coding: utf-8 -*-
"""Data models shared across the review pipeline.

All models are plain dataclasses (stdlib-only) so the core kernel can run with
zero third-party dependencies. The API layer converts these to/from JSON.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional

SEVERITIES = ("critical", "high", "medium", "low", "info")
CATEGORIES = ("security", "quality", "style", "testing", "deps", "performance")


@dataclass
class Hunk:
    """A single unified-diff hunk."""
    header: str = ""
    old_start: int = 0
    old_count: int = 0
    new_start: int = 0
    new_count: int = 0
    lines: List[str] = field(default_factory=list)


@dataclass
class FileDiff:
    """A per-file diff with parsed statistics."""
    old_path: str = ""
    new_path: str = ""
    binary: bool = False
    new_file: bool = False
    deleted_file: bool = False
    renamed: bool = False
    hunks: List[Hunk] = field(default_factory=list)
    additions: int = 0
    deletions: int = 0

    @property
    def path(self) -> str:
        return self.new_path if self.new_path else self.old_path

    @property
    def language(self) -> str:
        return _detect_language(self.path)

    def unified_text(self) -> str:
        out = [f"diff --git a/{self.old_path} b/{self.new_path}"]
        for h in self.hunks:
            out.append(h.header)
            out.extend(h.lines)
        return "\n".join(out)


@dataclass
class Finding:
    """A single review finding emitted by a rule or the LLM."""
    rule_id: str = ""
    category: str = "quality"
    severity: str = "info"
    file: str = ""
    line: int = 0
    message: str = ""
    suggestion: str = ""
    snippet: str = ""
    confidence: float = 1.0
    source: str = "static"  # static | llm

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class ReviewResult:
    """Aggregated result of reviewing a target (PR / commit / path)."""
    id: str = ""
    target: str = ""
    provider: str = "mock"
    files: int = 0
    additions: int = 0
    deletions: int = 0
    findings: List[Finding] = field(default_factory=list)
    score: float = 100.0
    verdict: str = "approve"
    summary: str = ""
    generated_at: str = ""

    def to_dict(self) -> Dict:
        d = asdict(self)
        d["findings"] = [f.to_dict() for f in self.findings]
        return d


@dataclass
class PRInfo:
    """Metadata for a pull request under review."""
    number: int = 0
    title: str = ""
    url: str = ""
    author: str = ""
    base_branch: str = ""
    head_branch: str = ""
    state: str = "open"
    created_at: str = ""
    updated_at: str = ""
    additions: int = 0
    deletions: int = 0
    changed_files: int = 0
    requested_reviewers: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        return asdict(self)


@dataclass
class ReviewGateConfig:
    """Runtime configuration (parsed from YAML)."""
    provider: str = "mock"
    api_key: str = ""
    base_url: str = ""
    model: str = ""
    max_tokens: int = 2048
    temperature: float = 0.1
    chunk_lines: int = 2000
    rules_enabled: List[str] = field(default_factory=list)
    severity_min: str = "low"
    git: Dict = field(default_factory=dict)
    output: str = "reports"
    webhook_secret: str = ""

    def to_dict(self) -> Dict:
        return asdict(self)


_LANG_MAP = {
    ".py": "python", ".js": "javascript", ".ts": "typescript",
    ".tsx": "tsx", ".jsx": "jsx", ".go": "go", ".rs": "rust",
    ".java": "java", ".c": "c", ".h": "c", ".cpp": "cpp", ".cc": "cpp",
    ".cs": "csharp", ".rb": "ruby", ".php": "php", ".swift": "swift",
    ".kt": "kotlin", ".scala": "scala", ".sh": "shell", ".bash": "shell",
    ".sql": "sql", ".html": "html", ".css": "css", ".scss": "scss",
    ".vue": "vue", ".json": "json", ".yaml": "yaml", ".yml": "yaml",
    ".toml": "toml", ".md": "markdown", ".tf": "hcl", ".dockerfile": "dockerfile",
}


def _detect_language(path: str) -> str:
    import os
    ext = os.path.splitext(path)[1].lower()
    if ext in _LANG_MAP:
        return _LANG_MAP[ext]
    base = os.path.basename(path).lower()
    if base == "dockerfile":
        return "dockerfile"
    if base in ("makefile",):
        return "makefile"
    return "text"
