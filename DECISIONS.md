
# Decisions

- Used uv over pip-tools: one tool for Python version, lock file and venv; lock works on Mac and Linux CI.
- Pinned GitHub Actions to commit hashes, not tags: a tag can be moved, a hash can't.
- Secrets loaded from environment variables via python-dotenv: same code runs locally, in CI and on the host.