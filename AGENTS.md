# AGENTS.md — guidance for AI coding agents contributing to reviewgate

> reviewgate is itself a tool for reviewing AI-generated code. We ask AI agents
> to follow these rules when contributing, so our own PRs stay clean.

## Rules
1. Write only what the model cannot infer; preserve project goals and constraints.
2. Finish authorized work end-to-end; verify the result before claiming completion.
3. Keep changes focused and minimal; do not re-implement existing utilities.
4. Never weaken the test suite or CI gates to make a build pass.
5. Do not introduce hardcoded secrets — use environment variables.
6. Report blockers and evidence; avoid noisy progress.
7. Prefer parameterized queries over string-built SQL.
8. Ask only when a decision is materially ambiguous or approval-bound.
