# -*- coding: utf-8 -*-
"""reviewgate exception hierarchy."""


class ReviewgateError(Exception):
    """Base error for all reviewgate failures."""


class ConfigError(ReviewgateError):
    """Configuration is missing or invalid."""


class ProviderError(ReviewgateError):
    """LLM provider call failed or returned malformed data."""


class ProviderNotFound(ReviewgateError):
    """Requested provider is not registered."""


class GitError(ReviewgateError):
    """Git platform integration failed."""


class DiffParseError(ReviewgateError):
    """Unified diff could not be parsed."""


class RuleError(ReviewgateError):
    """A rule raised during evaluation."""


class ReportError(ReviewgateError):
    """Report rendering failed."""


class AuthenticationError(ReviewgateError):
    """Git / API authentication failed."""
