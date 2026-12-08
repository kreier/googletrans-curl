# Roadmap

This roadmap outlines the path from initial fork foundation through **4.1.2** (early December 2026) and the **4.2.0** Stable Milestone Release (January 2027) to **4.3.0** (post-stable resiliency & modular transport architecture).

> **Research & Architecture Foundation:** Milestone priorities from `4.1.2` onward are grounded in the November 2026 ecosystem investigation ([docs/research/README.md](docs/research/README.md)) and Architecture Decision Records ([docs/adr/README.md](docs/adr/README.md)).

---

## 4.0.3 — Initial Working Release (Completed)

**Goal:** Establish `googletrans-curl` as a working, drop-in replacement on PyPI for community testing.

- [x] Fork `ssut/py-googletrans` at 4.0.2 baseline (`db0567f89d3201b787074cc1c53418763d5e6bcc`).
- [x] Set PyPI distribution package name to `googletrans-curl` with import namespace `googletrans`.
- [x] Implement `curl-cffi` HTTP transport with Chrome browser impersonation as default to avoid HTTP 429 rate limits.
- [x] Add transport selection flags (`transport="auto"|"curl"|"httpx"`, `impersonate="chrome"`).
- [x] Fix async command-line tool `translate` (`googletrans.cli`).
- [x] Create core documentation: `AGENTS.md`, `CHANGELOG.md`, `ROADMAP.md`, `UPSTREAM.md`, and modernized `README.md`.
- [x] Separate deterministic unit tests from live integration tests.
- [x] Publish 4.0.3 to PyPI for public testing and feedback.

---

## 4.1.0 — Upstream Issue & PR Triage (Completed)

**Goal:** Tackle pending upstream bugs and evaluate community pull requests.

- [x] **Triage 5 pending upstream issues:**
  - [x] Investigate open issues in `ssut/py-googletrans` (edge-case character encoding, language detection anomalies).
  - [x] Add regression tests for confirmed bugs.
  - [x] Fix validated issues in `googletrans-curl` (#446 Traditional Chinese detection, #447 CLI async, #451 sync support, #457 rate-limit diagnostics).
- [x] **Review 6 open pull requests:**
  - [x] Audit open pull requests in `ssut/py-googletrans` for viable enhancements (#449, #450, #451, #452, #453, #454, #455).
  - [x] Implement clean PRs with proper tests and credit (PR #450 language codes with backwards-compatible aliasing).
- [x] Improve error reporting and timeout diagnostics across both transports (`RateLimitError`, `TranslationError`, warning diagnostics).
- [x] Correct maintainer name attribution to Matthias Kreier and add PyPI badge.
- [x] Automate CI test matrix across Python 3.8-3.13 and add automated release workflow.

---

## 4.1.1 — Network Resiliency & DNS Timeout Mitigation (Completed)

**Goal:** Resolve DNS resolution timeouts on networks with broken IPv6 handling (Issue #1).

- [x] Address Issue #1: Add `ipv4=True` / `ip_resolve` and `curl_options` to bypass IPv6 AAAA timeouts.
- [x] Catch and normalize `curl_cffi.curl.CurlError` timeout code 28 to `ConnectTimeout`.
- [x] Add `-4` / `--ipv4` flag to CLI `translate`.

---

## 4.1.2 — Packaging Hygiene, Documentation Consistency & Quick Wins (Target: Early December 2026)

**Goal:** Resolve remaining upstream PR hygiene gaps, publish updated PyPI documentation (including `site-packages` migration troubleshooting), and ship low-risk quality-of-life improvements identified in the [November 2026 ecosystem audit](docs/research/README.md).

- [x] Complete four-pillar ecosystem research (740 forks, 11 upstream branches, issues/PRs, 37 `googletrans-tester` packages + 12 PyPI alternatives) and record findings in `docs/research/` and `docs/adr/`.
- [x] Document `ImportError: cannot import name 'Translator' from 'googletrans' (unknown location)` migration troubleshooting in `README.md`.
- [x] **Packaging & Security Hygiene (Upstream PRs #452, #453, #454, #449):**
  - [x] Remove tracked Sphinx build artifacts `docs/_build/` (resolves vendored `jquery-3.5.1.js` CVE-2015-9251 from PR #452; `docs/_build/` is in `.gitignore`).
  - [x] Regenerate `requirements.txt` via `uv pip compile --universal --python-version 3.8` to fix the `h11==0.16.0` vs `httpcore==1.0.7` conflict (PR #454) and stale `py-googletrans` header comments while preserving Python 3.8–3.9 compatibility (`idna==3.10`, `h2==4.1.0`).
  - [x] Add a deterministic unit test verifying `googletrans.__version__` matches `pyproject.toml` (prevents PR #449 drift).
- [x] **Documentation Consistency (Upstream Issue #441 & Audit):**
  - [x] Update single-request character limit in `docs/index.rst` from ~15k to ~5,000 characters (`README.md` updated) and fix stale `docs/index.rst` repo links, `literalinclude` line ranges, and `ipv4`/`transport`/`verify`/`follow_redirects`/CLI/troubleshooting documentation.
  - [x] Modernize `CONTRIBUTING.md` for `kreier/googletrans-curl` (`uv`, `pytest`, `ruff`, `main`, GitHub Actions) and remove obsolete `.travis.yml`.
- [x] **Targeted Low-Risk Improvements (from Fork & Branch Mining):**
  - [x] Add CLI `stdin` / Unix pipe support (`translate -` or piped stdin, inspired by `sunghyuk/py-googletrans`).
  - [x] Add descriptive `TranslationError` handling in `googletrans/gtoken.py` when `tkk` is missing on `translate.google.com` webapp URLs (from `feature/enhance-use-of-direct-api`).
  - [x] Add `verify` (SSL certificate/bundle toggle) and `follow_redirects` kwargs across both `curl` and `httpx` transports and `SyncTranslator` (inspired by `wanderinghusky/py-googletrans` and `a-j-albert/py-googletrans-fork`; see [ADR 0004](docs/adr/0004-modular-transport-and-session-architecture.md)).
- [ ] Publish `4.1.2` to PyPI so updated `README.md` troubleshooting & documentation go live on PyPI.

---

## 4.2.0 — Stable Milestone Release (Target: January 2027)

**Goal:** First major stable milestone release of `googletrans-curl` after running `4.1.2` reliably for a 1-month soak period.

The `4.2.0` milestone signifies a battle-tested release newer than upstream `4.0.2` while retaining complete API backwards compatibility with 4.x async and 3.x sync drop-in codebases.

- [ ] 1-month real-world stabilization soak of `4.1.2` without new bug reports or regressions (monitored via PyPI installs, `googletrans-curl-tester`, and `googletrans-tester`).
- [ ] Monitor Python 3.8 / 3.9 PyPI install telemetry over the soak month before deciding on raising `requires-python`.
- [ ] API freeze: backwards compatibility guaranteed for v4.x async and v3.x sync drop-in codebases.
- [ ] Complete test suite passing across all supported Python versions and OS matrix (Linux, macOS, Windows).
- [ ] Automated GitHub Actions CI/CD with PyPI Trusted Publishing (OIDC).

---

## 4.3.0 — Ecosystem-Inspired Resiliency, Multi-Endpoint Fallback & Transport Architecture

**Goal:** Incorporate the highest-value verified patterns discovered across the 740 upstream forks, upstream `feature/rpc` branch, and 49 PyPI implementations—alongside the modular transport subpackage—without breaking 100% drop-in API compatibility.

- [x] Analyze all 740 upstream forks ([forks-analysis.md](docs/research/forks-analysis.md), [forks-catalog.md](docs/research/forks-catalog.md)), 11 upstream branches ([branches-analysis.md](docs/research/branches-analysis.md)), and PyPI alternatives ([pypi-implementations.md](docs/research/pypi-implementations.md)).
- [ ] **Transport Architecture Refinement ([ADR 0004](docs/adr/0004-modular-transport-and-session-architecture.md)):**
  - [ ] Extract transport implementations into dedicated submodules:
    - `googletrans/transport/base.py`
    - `googletrans/transport/curl.py`
    - `googletrans/transport/httpx.py`
  - [ ] Benchmark performance, latency, and memory usage between `curl-cffi` and `httpx`.
  - [ ] Add support for custom injected transports/sessions, connection pooling configuration, and optional in-memory LRU response caching (inspired by `translatepy`).
- [ ] **Resiliency & Multi-Endpoint Support ([ADR 0003](docs/adr/0003-multi-endpoint-resiliency-and-fallback-strategy.md)):**
  - [ ] Configurable exponential-backoff retry with jitter for transient HTTP 429/5xx and `ConnectTimeout` errors (inspired by `mintrans`).
  - [ ] Optional smart auto-chunking (`auto_chunk=True`) for inputs exceeding Google's ~5,000-character limit on paragraph/sentence/word boundaries (inspired by `deep-translator`, `pygtrans`, `Andru1999/py-googletrans`).
  - [ ] Pluggable Google endpoint modes & optional automatic fallback: `single` (`translate_a/single?client=gtx`, default), `clients5` (`clients5.google.com/translate_a/t?client=at`, ~108 ms latency), and `rpc` (`_/TranslateWebserverUi/data/batchexecute`, from upstream `feature/rpc` / `4.0.0-rc1`).
  - [ ] EU consent cookie handling (`consent.google.com`) when targeting `translate.google.com` from European networks (inspired by `translators`).
- [ ] **Bulk & Developer Ergonomics:**
  - [ ] Optional merged-batch translation mode for short string lists (inspired by `Insutanto/py-googletrans`) and CLI `--file` translation (inspired by `deep-translator` / `gotranslate`).
  - [ ] Maintenance script to audit `LANGUAGES` against Google's `/translate_a/l` endpoint (inspired by `pygtrans`).
  - [ ] Deterministic regression tests covering all new endpoints, chunking boundaries, retries, and edge cases (French gendered RPC responses, multiline/whitespace inputs, multi-sentence Traditional Chinese).
- [ ] **Policy & Additive Evaluations:**
  - [ ] Evaluate minimum Python version policy (`>=3.9` or `>=3.10` given Python 3.8/3.9 EOL and `h2>=4.4` requirements).
  - [ ] Evaluate optional additive features: HTML-preserving translation (`fmt="html"`, inspired by `pygtrans` / `KristobalJunta`) and lightweight Text-to-Speech (`tts`, inspired by `gpytranslate` / `translatepy`).
  - [ ] Comprehensive documentation with architecture diagrams, usage guides, ADRs, and known web API limitations.
