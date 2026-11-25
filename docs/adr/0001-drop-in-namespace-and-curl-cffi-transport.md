# ADR 0001: Drop-in `googletrans` Namespace and `curl-cffi` Default Transport

- **Status:** Accepted
- **Date:** 2026-10-08 (updated 2026-11-25 with `site-packages` migration findings and `googletrans-tester` telemetry)

## Context

Upstream `ssut/py-googletrans` (v4.0.2) communicates with Google Translate endpoints (`translate.googleapis.com` / `translate.google.com`) via `httpx`. Starting in 2026 (documented in upstream Issue #457), Google increasingly rejects standard Python TLS/HTTP2 fingerprints with `HTTP 429 Too Many Requests` or `HTTP 403 Forbidden`. Daily telemetry from [googletrans-tester](https://flynn0.github.io/googletrans-tester/) confirms that plain `httpx` implementations (`googletrans` 4.0.2, `googletrans-modified`, `Flask-Googletrans`) suffer only **73%–80% uptime** due to silent 429 echoes.

Existing Python applications across the ecosystem import directly from `googletrans` (`from googletrans import Translator`).

## Decision

1. **Distribution vs. Import Namespace:** Publish the package on PyPI as `googletrans-curl` while retaining `googletrans` as the Python import namespace so existing applications migrate with zero source-code edits.
2. **Default Transport (`transport="auto"`):** Use `curl-cffi` with browser TLS/HTTP2 impersonation (`impersonate="chrome"`) by default, while keeping `httpx` as a pluggable fallback (`transport="httpx"`) and mapping `curl_cffi` exceptions to `httpx` equivalents (`ConnectTimeout`, `ConnectError`) for full backward compatibility.

## Consequences

### Positive
- **100.0% reliability (63/63 daily runs)** verified on `googletrans-tester`, completely eliminating HTTP 429 silent echoes.
- Zero-edit drop-in migration for v4.x async codebases.
- Consistent exception types for existing `except httpx.ConnectTimeout:` handlers.

### Trade-offs & Mitigations
- **Shared `site-packages/googletrans` directory collision (discovered Nov 2026):** Because `googletrans` and `googletrans-curl` install into the same `site-packages/googletrans/` directory, uninstalling `googletrans` *after* installing `googletrans-curl` (or leftover `__pycache__` directories) can leave an empty namespace package without `__init__.py`, causing `ImportError: cannot import name 'Translator' from 'googletrans' (unknown location)`.
  - **Mitigation:** Document explicit uninstall-first instructions and `--force-reinstall` troubleshooting prominently in `README.md` (included in `4.1.2`).
- **Native dependency (`curl_cffi`):** Requires prebuilt wheels (available for Linux, macOS, Windows on Python 3.8–3.13); `httpx` fallback remains supported for constrained environments.
- **IPv6 DNS timeouts in libcurl:** Resolved in `v4.1.1` via `ipv4=True`, `ip_resolve`, and `curl_options` (Issue #1).
