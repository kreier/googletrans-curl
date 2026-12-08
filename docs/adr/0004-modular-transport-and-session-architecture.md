# ADR 0004: Modular Transport Subpackage and Session Configuration Architecture

- **Status:** Proposed (target subpackage implementation: `4.3.0`; `verify` and `follow_redirects` kwargs implemented in `4.1.2`)
- **Date:** 2026-11-25
- **Research Basis:** [forks-analysis.md](../research/forks-analysis.md), [issues-prs-audit.md](../research/issues-prs-audit.md), [ROADMAP.md](../../ROADMAP.md)

## Context

`googletrans/client.py` has grown to ~843 lines as `curl-cffi` session creation, `httpx` fallback, `CurlError` exception mapping, IPv4/`curl_options` resolution, `Translator`, and `SyncTranslator` all live in a single module.

Additionally, fork mining identified two small but frequently requested HTTP session options that behave slightly differently between `curl_cffi.requests.AsyncSession` and `httpx.AsyncClient`:
- **`verify`** (`bool | str`, from `wanderinghusky/py-googletrans`): custom CA bundle path or disabling TLS verification in corporate MITM proxy environments.
- **`follow_redirects`** (`bool`, from `a-j-albert/py-googletrans-fork`): handling regional/proxy HTTP 301/302 redirects cleanly (`allow_redirects` in `curl_cffi` vs `follow_redirects` in `httpx`).

Planned `4.3.0` features (retries, multi-endpoint fallback, optional EU consent cookie handling) will further increase transport complexity if kept inline in `client.py`.

## Proposed Decision

1. **Extract a dedicated `googletrans/transport/` subpackage in `4.3.0`:**
   - `googletrans/transport/base.py`: Abstract `BaseTransport` protocol/interface (`get`, `post`, `aclose`, normalized `TransportResponse`, unified exception normalization to `httpx.ConnectTimeout` / `httpx.ConnectError` / `RateLimitError`).
   - `googletrans/transport/curl.py`: `CurlTransport` wrapping `curl_cffi.requests.AsyncSession` (handling `impersonate`, `ipv4`/`ip_resolve`, `curl_options`, `verify`, `allow_redirects`, proxy normalization, and `CurlError` mapping).
   - `googletrans/transport/httpx.py`: `HttpxTransport` wrapping `httpx.AsyncClient` (handling `http2`, `verify`, `follow_redirects`, proxy normalization, and `httpcore` error handling).
2. **Normalize Session Options Across Both Transports:**
   - Accept `verify: bool | str = True` and `follow_redirects: bool = True` consistently on `Translator` and `SyncTranslator` (implemented in `4.1.2`, converting string CA paths to `ssl.SSLContext` for `httpx>=0.28` compatibility and mapping `follow_redirects` → `allow_redirects` for `curl_cffi`).
   - Allow passing a custom pre-configured transport/session for advanced connection pooling or testing.
3. **Preserve 100% Public Import Compatibility:**
   - Keep `googletrans.client.Translator`, `googletrans.client.SyncTranslator`, `googletrans.Translator`, and `googletrans.SyncTranslator` unchanged.

## Consequences

### Positive
- Dramatically simplifies `googletrans/client.py` by separating translation protocol logic from HTTP transport quirks.
- Makes deterministic offline unit testing trivial via an in-memory mock `BaseTransport`.
- Enables clean benchmarking of latency and memory footprint between `curl_cffi` and `httpx`.

### Trade-offs
- Must ensure internal tests or user code inspecting `translator.client` continue to work (expose underlying session via `transport.session` / compatibility property `self.client`).
