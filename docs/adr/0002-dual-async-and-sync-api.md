# ADR 0002: Dual Asynchronous (`Translator`) and Synchronous (`SyncTranslator`) API

- **Status:** Accepted
- **Date:** 2026-10-08 (updated 2026-11-25 with fork ecosystem telemetry)

## Context

Upstream `ssut/py-googletrans` v4.0.0 converted `Translator.translate()` and `Translator.detect()` into `async` coroutines, breaking backward compatibility for synchronous v3.x scripts and applications (upstream Issue #451).

Our comprehensive audit of all **126 modified forks** of `ssut/py-googletrans` ([forks-analysis.md](../research/forks-analysis.md)) revealed a stark bifurcation:
- **101 modified forks (80.2%)** stayed frozen on legacy synchronous v2/v3/`4.0.0-rc1` codebases rather than migrating to async.
- **23 modified forks (18.3%)** are async-only.
- **Only 1 fork (`kreier/googletrans-curl`)** supports both paradigms in the same package.

## Decision

1. Keep `Translator` strictly `async` (`async def translate`, `async def detect`, `async with Translator()`) to preserve 100% compatibility with upstream v4.x.
2. Provide `SyncTranslator` backed by a managed background event-loop thread, supporting both direct instantiation (`from googletrans import SyncTranslator as Translator` — a 1-line drop-in for v3.x scripts) and synchronous context management (`with SyncTranslator() as t:`).
3. Also expose convenience methods `Translator.translate_sync()` and `Translator.detect_sync()` and accept legacy `proxies` as an alias for `proxy`.

## Consequences

### Positive
- Serves both modern async applications and legacy v3.x synchronous scripts from a single maintained codebase and transport engine (`curl-cffi`).
- Validated daily under both `async` and `sync` test modes in `googletrans-tester` (100% pass rate).

### Trade-offs
- Slight complexity maintaining a background event-loop lifecycle and clean shutdown (`close()` / `__del__`) for `SyncTranslator`.
- Every new constructor parameter (e.g., `ipv4`, `curl_options`, future `verify` / `max_retries` / `endpoint`) must be forwarded consistently between `Translator` and `SyncTranslator`.
