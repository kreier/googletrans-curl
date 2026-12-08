# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [4.1.2] - 2026-12-08

### Added
- **SSL Verification & Redirect Options (`verify`, `follow_redirects`)**: Added unified `verify: bool | str = True` and `follow_redirects: bool = True` parameters and properties to `Translator` and `SyncTranslator` across both transports (converting string CA bundle paths to `ssl.SSLContext` for `httpx>=0.28` compatibility and mapping `follow_redirects` to `allow_redirects` for `curl_cffi`).
- **CLI `stdin` / Unix Pipe Support**: Updated `translate` CLI (`googletrans.cli`) to accept `translate -` or piped `stdin` input (e.g. `echo "Hello" | translate -d ko`).
- **Version Consistency Unit Test**: Added deterministic offline test verifying `googletrans.__version__` matches `pyproject.toml` (prevents upstream PR #449 drift).

### Changed
- **Descriptive Missing-TKK Diagnostics**: Updated `TokenAcquirer._update()` in `googletrans/gtoken.py` to raise a descriptive `TranslationError` when `tkk` cannot be extracted from `translate.google.com` webapp pages (suggesting default `service_urls=['translate.googleapis.com']`).
- **Packaging & Dependency Hygiene**: Regenerated universal Python `>=3.8` `requirements.txt` via `uv pip compile`, fixing the `h11==0.16.0` vs `httpcore==1.0.7` conflict (upstream PR #454) and stale `py-googletrans` header comments while preserving Python 3.8–3.9 compatibility (`idna==3.10`, `h2==4.1.0`).
- **Documentation & Roadmap Alignment**:
  - Updated `docs/index.rst` character limit from ~15k to ~5,000 characters (upstream Issue #441), fixed repository links and `literalinclude` line ranges, and added migration troubleshooting, transport/network options, and CLI piping examples.
  - Modernized `CONTRIBUTING.md` for `kreier/googletrans-curl` (`uv`, `pytest`, `ruff`, `main`, GitHub Actions CI).
  - Realigned `ROADMAP.md` (`4.2.0` as the January 2027 Stable Milestone Release after a 1-month soak of `4.1.2`; deferred multi-endpoint resiliency and `googletrans/transport/` refactoring to `4.3.0`).

### Fixed
- **Offline Determinism in `tests/test_gtoken.py`**: Mocked `acquirer` HTTP requests in `tests/conftest.py` so token tests run deterministically offline.
- **Linter Cleanliness**: Resolved `ruff` lint warnings in `googletrans/cli.py`, `googletrans/client.py`, and `googletrans/constants.py`.

### Removed
- **Tracked Sphinx Build Artifacts (`docs/_build/`)**: Removed prebuilt HTML/doctree artifacts from the repository (eliminating vendored `jquery-3.5.1.js` CVE-2015-9251 from upstream PR #452; `docs/_build/` remains ignored in `.gitignore`).
- **Legacy Travis CI Config**: Removed obsolete `.travis.yml` (replaced by GitHub Actions).

---

## [4.1.1] - 2026-11-03

### Added
- **First-Class IPv4 Resolution Option (`ipv4=True` / `ip_resolve="v4"`)**: Added `ipv4` and `ip_resolve` parameters to `Translator` and `SyncTranslator` to bypass IPv6 DNS queries (`CURL_IPRESOLVE_V4`), completely resolving 30-second libcurl timeouts (`Resolving timed out after 30004 milliseconds`) on networks/routers with broken IPv6 resolution (resolves Issue #1).
- **Custom `curl_options` Support**: Added `curl_options` parameter to `Translator` and `SyncTranslator`, and exposed `.curl_options` property for passing arbitrary libcurl options directly to the underlying `curl_cffi` session.
- **Exported `CurlOpt`**: Exposed `CurlOpt` from `googletrans` namespace for convenience (`from googletrans import CurlOpt`).
- **CLI `-4` / `--ipv4` Flag**: Added `-4` / `--ipv4` option to the `translate` command-line tool.

### Fixed
- **Transport Exception Mapping for `CurlError`**: Properly caught `curl_cffi.curl.CurlError` code 28 (`CURLE_OPERATION_TIMEDOUT` / DNS resolve timeout) in both translation requests and token acquisition, correctly mapping it to `httpx.ConnectTimeout` and providing clean diagnostics instead of unhandled exceptions (resolves Issue #1).

---

## [4.1.0] - 2026-10-08

### Added
- **Synchronous Translator Wrapper (`SyncTranslator`)**: Added `SyncTranslator` and convenience methods `Translator.translate_sync()` / `Translator.detect_sync()` to seamlessly support blocking codebases and scripts without requiring manual `asyncio.run()` loops (resolves upstream Issue #451).
- **1-Line v3.x Synchronous Drop-in Migration**: Documented `from googletrans import SyncTranslator as Translator` in `README.md` and `docs/index.rst`, enabling legacy `googletrans` 3.x code to run without modifying function signatures or translating code to `async`/`await`.
- **Legacy `proxies` Keyword Argument Compatibility**: Supported `proxies` as alias to `proxy` in both `Translator` and `SyncTranslator` for drop-in compatibility with legacy v3.x initialization.
- **`SyncTranslator` Property Forwarding**: Forwarded properties (`service_urls`, `client_type`, `raise_exception`, `transport`, `impersonate`) to `SyncTranslator`.
- **Modern ISO 639-1 Language Code Support**: Integrated updated ISO 639-1 two-letter and BCP-47 language codes from community PR #450 (e.g. `ab`, `aa`, `ba`, `br`, `ce`, `ch`, `cv`, `dz`, `fo`, `fj`, `ff`, `kl`, `kr`, `kg`, `kv`, `li`, `gv`, `mh`, `nr`, `oc`, `os`, `rn`, `se`, `sg`, `ss`, `ty`, `bo`, `to`, `tn`, `tyv`, `ve`, `wo`, `lua`, `sat-Latn`, `crh-Latn`, etc.).
- **100% Backward-Compatible Language Aliasing**: Retained legacy 3-letter codes (`abk`, `aar`, `bak`, etc.) as aliases in `LANGUAGES` to prevent breaking existing codebases.
- **Informative Error Types & Diagnostics**:
  - Added `TranslationError` base exception and `RateLimitError` (HTTP 429) subclass with clear status codes, error snippets, and actionable resolution suggestions.
  - Added informative logging warnings when `raise_exception=False` encounters non-200 responses.
- **Fallback Language Detection**:
  - Implemented neural model tag inspection fallback (`data[0][0][8]`) when Google's `gtx` endpoint fails to detect CJK/Traditional Chinese and returns the target language (resolves upstream Issue #446).
- **Dialect & Script Normalization**: Enhanced language code sanitizer to preserve dialect scripts and region subtags (`zh-cn`, `zh-tw`, `zh_cn`, `zh_tw`, etc.).

### Fixed
- Fixed upstream Issue #446: Corrected detection of Traditional Chinese text (`我想檢查一下它是否正常運作。`) which previously was misclassified as `en`.
- Fixed upstream Issue #457: Clear error diagnostics when HTTP 429/403 errors occur instead of silent fallback returning original text without explanation.
- Fixed upstream PR #450: Corrected `SPECIAL_CASES` mapping `ee` (Ewe) to `et` (Estonian); `ee` is now properly mapped to Ewe and `et` to Estonian.
- Regression-tested upstream Issue #448: Verified text with backticks and markdown symbols formats without extraneous prefix symbols.
- Regression-tested upstream Issue #447: CLI `translate` verified working deterministically.

---

## [4.0.3] - 2026-10-08

### Added
- **`curl-cffi` Transport Support**: Added `curl_cffi` as a primary dependency with browser TLS/HTTP fingerprint impersonation (`impersonate="chrome"`), effectively mitigating HTTP 429 rate-limiting from Google Translate.
- **Pluggable Transport Configuration**: Added `transport` (`"auto"`, `"curl"`, `"httpx"`) and `impersonate` options to `Translator.__init__`. Default `transport="auto"` prefers `curl_cffi` for anti-blocking benefits while preserving fallback to `httpx`.
- **Async Command-Line Interface**: Added `googletrans.cli` with `asyncio.run()` support, enabling the CLI tool (`translate`) to work seamlessly with the v4 async API.
- **Project Governance & Agent Documentation**:
  - `AGENTS.md`: Guidelines and principles for AI coding agents.
  - `ROADMAP.md`: Phased progression from 4.0.3 through 5.0.0.
  - `UPSTREAM.md`: Documentation of fork lineage from `ssut/py-googletrans`.
- **Session Lifecycle Support**: Added `aclose()` method to `Translator` for closing client sessions explicitly or via `async with Translator()`.

### Changed
- **Package Identity**: Renamed PyPI distribution package to `googletrans-curl`. The Python import namespace remains unchanged as `googletrans` for drop-in compatibility.
- **Build Configuration**: Configured `hatchling` in `pyproject.toml` to package the `googletrans` namespace directory under the `googletrans-curl` package distribution.
- **Exception Mapping**: Mapped `curl_cffi` timeout and connection exceptions to `httpx` exceptions (`ConnectTimeout`, `ConnectError`) for backward compatibility with existing exception handlers.
- **Documentation Overhaul**: Replaced `README.rst` with modern `README.md` including drop-in guide, architecture diagram, and transport customization.

### Fixed
- Fixed CLI `translate` crashing with `AttributeError: 'coroutine' object has no attribute 'src'` when invoked from the command line.
- Fixed pytest configuration warning (`omit = tests/*` moved out of `[pytest]`).

---

## [4.0.2] - Upstream Baseline

- Upstream release from `ssut/py-googletrans` (commit `db0567f89d3201b787074cc1c53418763d5e6bcc`).
