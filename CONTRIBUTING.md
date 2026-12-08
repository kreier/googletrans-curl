# Contributing to `googletrans-curl`

Contributions, bug reports, and pull requests are welcome! Please read [AGENTS.md](AGENTS.md) for core project principles, [ROADMAP.md](ROADMAP.md) for current milestone priorities, and [CHANGELOG.md](CHANGELOG.md) for recent changes before submitting changes.

---

## Development Setup

Clone the repository and set up the virtual environment using [`uv`](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/kreier/googletrans-curl.git
cd googletrans-curl
uv sync --all-extras --all-groups
```

---

## Running Tests & Linting

Deterministic unit tests run completely offline without contacting Google Translate endpoints:

```bash
# Run deterministic offline unit tests
uv run pytest -m "not live"

# Run live integration tests against Google Translate (requires internet)
uv run pytest -m live

# Run linter
uv run ruff check googletrans

# Build wheel and sdist locally
uv build
```

---

## Issue Reporting

Before opening a new issue:

1. Search [existing issues](https://github.com/kreier/googletrans-curl/issues) and check [UPSTREAM.md](UPSTREAM.md) / [docs/research/](docs/research/README.md) to see if the behavior is already tracked.
2. Include your Python version, `googletrans-curl` version (`python -c "import googletrans; print(googletrans.__version__)"`), transport used (`curl` or `httpx`), and a minimal reproduction snippet.

---

## Submitting a Pull Request

1. Branch from `main`:
   ```bash
   git checkout -b fix/short-description origin/main
   ```
2. Keep changes small, incremental, and backward-compatible with the `googletrans` public import namespace (`from googletrans import Translator`, `SyncTranslator`).
3. Add or update deterministic offline unit tests in `tests/` (never require live network calls in default unit tests; mark live tests with `@pytest.mark.live`).
4. Ensure all offline tests and `ruff check googletrans` pass cleanly.
5. Update `CHANGELOG.md` (and `ROADMAP.md` if applicable) for user-visible changes.
6. Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) in commit messages and open a pull request targeting `main`. GitHub Actions CI automatically tests across supported Python versions.
