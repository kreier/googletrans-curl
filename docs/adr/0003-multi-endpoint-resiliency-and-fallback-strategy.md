# ADR 0003: Multi-Endpoint Resiliency, Retry, and Auto-Chunking Strategy

- **Status:** Proposed (target evaluation: `4.2.0`)
- **Date:** 2026-11-25
- **Research Basis:** [forks-analysis.md](../research/forks-analysis.md), [branches-analysis.md](../research/branches-analysis.md), [pypi-implementations.md](../research/pypi-implementations.md)

## Context

Our audit of upstream branches (`feature/rpc`), 126 modified forks, 37 `googletrans-tester` packages, and 12 major external PyPI libraries (`deep-translator`, `translators`, `gpytranslate`, `pygtrans`, `translatepy`, `py-trans`, `mintrans`) highlighted three recurring real-world failure modes when relying on a single unofficial Google Translate endpoint:

1. **Single-endpoint fragility:** `googletrans-curl` currently relies solely on `translate_a/single` (`client=gtx` on `translate.googleapis.com` or `webapp` with TKK on `translate.google.com`). If Google temporarily throttles or alters `gtx`, callers have no automatic fallback—even though three other Google endpoints exist and work independently:
   - `clients5.google.com/translate_a/t?client=at` (used by `py-trans` and `pygtrans`; **108 ms** avg latency, **100%** 30-day uptime).
   - `translate.google.com/_/TranslateWebserverUi/data/batchexecute` (`MkEWBc` RPC from upstream `feature/rpc` / `4.0.0-rc1`; **100%** 30-day uptime when timeouts are adequate, richer dictionary/pronunciation/gender metadata, more accurate Traditional Chinese detection per Issue #446).
   - `translate.google.com/m` (mobile HTML endpoint used by `deep-translator`, `easygoogletranslate`, `mtranslate`; 1.7M+ monthly downloads).
2. **No built-in retry/backoff:** Transient HTTP 429/5xx or `ConnectTimeout` responses fail immediately (unlike `mintrans`, which wraps requests in exponential-backoff retries).
3. **5,000-character hard limit (upstream Issue #441):** Google lowered the single-request character cap from ~15,000 to ~5,000 characters. Passing longer texts fails or truncates unless callers manually chunk input.

## Proposed Decision

Introduce three **strictly opt-in / backward-compatible** resiliency layers in `4.2.0`:

1. **Pluggable Endpoint Strategy (`endpoint` parameter on `Translator` / `SyncTranslator`):**
   - `endpoint="single"` *(default — preserves 100% existing behavior and response schema)*: `translate.googleapis.com/translate_a/single?client=gtx`.
   - `endpoint="rpc"`: Google `batchexecute` (`MkEWBc`) over the existing `curl-cffi` / `httpx` session (incorporating lessons from `feature/rpc`, `edwardyeung` French gender fix, and `Manka-Muakido` newline fix).
   - `endpoint="clients5"`: Lightweight `clients5.google.com/translate_a/t?client=at` for minimal-latency text translation.
   - `endpoint="auto"` *(or `fallback_endpoints=[...]`)*: Try `single` first, automatically falling back to `clients5` / `rpc` on HTTP 429/403/5xx.
2. **Configurable Retry with Exponential Backoff (`max_retries`, `retry_backoff`):**
   - Default `max_retries=0` (or conservative `2` after benchmarking—to be decided during `4.2.0` design so deterministic unit tests and latency expectations remain predictable).
   - Retry only idempotent transient failures (`HTTP 429`, `502`, `503`, `504`, `ConnectTimeout`).
3. **Optional Smart Auto-Chunking (`auto_chunk: bool = False`, `max_chunk_size: int = 4500`):**
   - When enabled and `len(text) > max_chunk_size`, split text cleanly on paragraph (`\n\n`), newline (`\n`), sentence (`. `, `? `, `! `, CJK `。！？`), and finally word boundaries without adding external dependencies (no `nltk`).
   - Reassemble translated chunks while preserving whitespace structure.

## Consequences

### Positive
- Dramatically increases long-term survival if Google deprecates or rate-limits `translate_a/single`.
- Unlocks richer RPC metadata and solves >5,000-char document translation cleanly without breaking any v4.x or v3.x callers.

### Risks & Open Questions
- `clients5` returns a simpler JSON structure (no `pronunciation` or rich `extra_data`), so fallback behavior must clearly populate `Translated` defaults without crashing callers expecting `result.text` and `result.src`.
- `batchexecute` JSON arrays are deeply nested and sensitive to edge cases (gendered alternatives, empty strings, multiline inputs); deterministic fixture tests are mandatory before enabling.
- Need to decide whether `max_retries` defaults to `0` (strict compatibility) or `2` (better out-of-the-box reliability).
