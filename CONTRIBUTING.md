# Contributing to reviewgate

Thanks for contributing. A few ground rules:

1. Open an issue before large changes.
2. Keep the **core kernel dependency-free** (stdlib only). New optional deps
   belong to the `[full]` / `[api]` extras only.
3. Add tests for new rules; run `python -m pytest`.
4. Run `python -m compileall -q reviewgate` before pushing.
5. Follow the existing code style (no trailing whitespace, snake_case).

## Adding a static rule

1. Create `reviewgate/rules/<category>/<name>.py` with a `Rule` subclass.
2. Export it from the category `__init__.py`.
3. Register it in `reviewgate/rules/registry.py::ALL_RULES`.
4. Add a test under `tests/test_rules_*.py`.
