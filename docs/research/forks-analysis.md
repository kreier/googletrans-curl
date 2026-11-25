# Upstream Fork Ecosystem Analysis (`ssut/py-googletrans`)

> **Snapshot Date:** 2026-11-25  
> **Upstream Baseline:** `ssut/py-googletrans@db0567f` (v4.0.2, 4,304 stars, 740 network forks)  
> **Full Per-Fork Dataset:** See [forks-catalog.md](./forks-catalog.md) for the complete enumerated list of all 699 accessible direct public forks (126 modified, 42 synced-only, 531 never modified) and 92 nested forks-of-forks.

---

## 1. Executive Summary

Although GitHub displays **740 forks** on `ssut/py-googletrans`, systematic API inspection reveals that the vast majority of the fork graph is dormant or unmodified:

| Category | Count | Share of Direct Forks | Description |
|----------|------:|----------------------:|-------------|
| **Never Modified (`pushed_at <= created_at`)** | **531** | **76.0%** | Untouched snapshots created for bookmarking or CI pinning |
| **Synced Only (`pushed_at > created_at`, `ahead == 0`)** | **42** | **6.0%** | Synced with upstream or minor branch metadata updates; 0 original commits |
| **Truly Modified (`ahead_by > 0`)** | **126** | **18.0%** | Contain between +1 and +102 original commits |
| **Total Accessible Direct Public Forks** | **699** | **100.0%** | Plus **92 nested child forks** across 20 fork hubs (accounting for the 740 network figure alongside private/deleted forks) |

### Key Structural Finding: API Paradigm Bifurcation

Among the **126 truly modified forks**:

| API Model | Count | Share | Notes |
|-----------|------:|------:|-------|
| **Legacy Synchronous (`v2.x` / `v3.x` / `4.0.0-rc1`)** | **101** | **80.2%** | Still relying on synchronous `def translate(...)` (`requests` or `httpx` sync client) |
| **Asynchronous Only (`v4.x` / `aiogoogletrans` / `aiogtrans`)** | **23** | **18.3%** | Async `async def translate(...)` (`httpx.AsyncClient` or legacy `aiohttp`) |
| **Dual Sync + Async (`Translator` + `SyncTranslator`)** | **1** | **0.8%** | **`kreier/googletrans-curl` is the ONLY fork of `ssut/py-googletrans` supporting both v4 async and v3 sync APIs** |
| **Renamed / Custom Structure (`no_client_py`)** | **1** | **0.8%** | `Emporus/py-googletransx` (renamed package directory) |

### HTTP Transport Breakdown (126 Modified Forks)

- **`httpx` / `httpx+httpcore`:** 88 forks (69.8%)
- **`requests` (v2.x era):** 32 forks (25.4%)
- **`aiohttp` (early async rewrites):** 4 forks (3.2%)
- **`curl_cffi` + `httpx`:** **1 fork (`kreier/googletrans-curl`)** — the only fork addressing TLS/HTTP2 fingerprint-based HTTP 429 rate limits via browser impersonation.

---

## 2. Historical Waves of Forking (2015–2026)

Fork activity closely tracks major upstream breakages and maintenance gaps:

1. **Wave 1 (2018–2019 — TKK Token Breakage, 183 forks):** Google changed how the `tkk` seed was rendered in HTML (`tkk:'...'` vs JS `eval`). Triggered high-star forks like `BoseCorp-Legacy/py-googletrans` (★48, 28 child forks), `stephwag/py-googletrans`, `elzeard91/py-googletrans` (★4), and `Roadcrosser/py-googletrans` / `clinjie/py-googletrans` (Unicode surrogate/emoji token fixes, later merged upstream).
2. **Wave 2 (2020–2021 — `httpx==0.13.3` Pin & `4.0.0-rc1` RPC Era, 183 forks):** Upstream migrated to `httpx==0.13.3` and published `4.0.0-rc1` on the `feature/rpc` branch (`batchexecute`), then went quiet for ~3 years. Forks such as `alainrouillon/py-googletrans` (direct `translate.googleapis.com` API) and `QixinLi/py-googletrans` emerged.
3. **Wave 3 (2022–2024 — Dependency Hell & Synchronous Survival, 226 forks):** Because `googletrans==4.0.0rc1` pinned `httpx==0.13.3`, it conflicted with modern `httpx>=0.22+` / `openai` / `fastapi`. Dozens of forks existed purely to loosen `httpx` pins while keeping the synchronous `4.0.0-rc1` API alive — led by `ShivangKakkar/googletrans` (★52, 24 child forks, powering `googletrans-py` on PyPI), `gaetan1903/py-googletrans` (9 child forks), `sandy1709/py-googletrans` (8 child forks), `c-goosen/py-googletrans`, `bllendev/py-googletrans`, and `Suro4ek/py-googletrans` (`googletransfork` on PyPI). Meanwhile, `ivan-khomich/aiogtrans` (+102 commits) and `kongonggong/aiogtrans` (+68 commits) built async `httpx` RPC rewrites.
4. **Wave 4 (2025–2026 — Post-v4.0.2 Async Era & HTTP 429 Rate Limiting, 48 forks):** Upstream shipped v4.0.0–v4.0.2 (async-only, back to `translate_a/single`, `httpx[http2]>=0.27.2`), then stalled after April 2025. Recent modified forks are mostly single-PR contributions (language lists like `kpengboy/py-googletrans`, `__version__` bumps like `TimaSv-Uk/py-googletrans`, `requirements.txt` fix `Eyad-Jawad/py-googletrans`, CLI async fix `piyushgarg/py-googletrans`, `jquery` CVE patch `npt-1707/py-googletrans`, redirect fix `a-j-albert/py-googletrans-fork`) plus **`kreier/googletrans-curl`** (★12), the only actively maintained comprehensive fork solving the 2026 HTTP 429 TLS-fingerprinting wave.

---

## 3. Notable Modified Forks Deep-Dive

| Fork | Stars | Last Push | Ahead/Behind | Model | Key Contribution / Idea | Status in `googletrans-curl` |
|------|------:|-----------|-------------:|-------|-------------------------|------------------------------|
| [`kreier/googletrans-curl`](https://github.com/kreier/googletrans-curl) | 12 | 2026-11-05 | +14 / -0 | `both` | `curl-cffi` TLS impersonation, `SyncTranslator`, IPv4/curl_options, modern languages, error types, async CLI | Current project |
| [`ShivangKakkar/googletrans`](https://github.com/ShivangKakkar/googletrans) | 52 | 2024-04-28 | +33 / -16 | `v3-sync` | Repackaged `4.0.0-rc1` (`batchexecute` RPC) with modern `httpx>=0.22` (basis for `googletrans-py`, `googletrans-py39`, `googletrans-wheel2-py`) | Evaluate RPC `batchexecute` as secondary endpoint (`4.2.0`) |
| [`BoseCorp-Legacy/py-googletrans`](https://github.com/BoseCorp-Legacy/py-googletrans) | 48 | 2018-11-29 | +3 / -50 | `v3-sync` | Rendered TKK regex extraction fix | Already merged upstream (historical) |
| [`ivan-khomich/aiogtrans`](https://github.com/ivan-khomich/aiogtrans) | 0 | 2025-01-13 | +102 / -15 | `v4-async` | Full async rewrite targeting `batchexecute` RPC with `httpx.AsyncClient` | Useful reference for async `batchexecute` parser |
| [`adityaprasad502/yafgt`](https://github.com/adityaprasad502/yafgt) | 0 | 2024-11-27 | +28 / -65 | `v4-async` | Modernized `aiogoogletrans` fork moved from `aiohttp` to `httpx`, unified translate+detect | Reference only |
| [`bllendev/py-googletrans`](https://github.com/bllendev/py-googletrans) | 2 | 2024-05-11 | +30 / -15 | `v3-sync` | Restored CI and pytest suite on v3 sync branch | Already have superior offline/live test separation |
| [`c-goosen/py-googletrans`](https://github.com/c-goosen/py-googletrans) | 0 | 2024-10-16 | +19 / -13 | `v3-sync` | Merged `feature/temp-fix-for-missing-tkk-tokens` + modern `httpx` + `RE_TKK.search` `AttributeError` guard | Verify `gtoken.py` error messaging when `RE_TKK` fails |
| [`a-j-albert/py-googletrans-fork`](https://github.com/a-j-albert/py-googletrans-fork) | 0 | 2026-08-01 | +1 / -0 | `v4-async` | Noted needing `follow_redirects=True` in `_translate()` for corporate/regional redirects | **Candidate (`4.1.2` / `4.2.0`)**: expose `follow_redirects` option |
| [`wanderinghusky/py-googletrans`](https://github.com/wanderinghusky/py-googletrans) | 0 | 2020-09-15 | +3 / -20 | `v3-sync` | Added `verify` SSL parameter (`verify=True`, `False`, or CA bundle path) to `Translator.__init__` | **Candidate (`4.1.2` / `4.2.1`)**: support `verify` across both `curl_cffi` and `httpx` |
| [`Andru1999/py-googletrans`](https://github.com/Andru1999/py-googletrans) | 0 | 2018-08-25 | +1 / -50 | `v3-sync` | Automatic 5,000-char chunking for large inputs | **Candidate (`4.2.0`)**: smart sentence/paragraph-aware auto-chunking |
| [`Insutanto/py-googletrans`](https://github.com/Insutanto/py-googletrans) | 1 | 2019-11-13 | +1 / -46 | `v3-sync` | Merged batch translation (`batch=True, delimiter='\n¼\n'`) sending multiple strings in 1 HTTP call | **Candidate (`4.2.0`)**: optional merged-batch mode to cut request volume |
| [`sunghyuk/py-googletrans`](https://github.com/sunghyuk/py-googletrans) | 0 | 2019-04-22 | +2 / -46 | `v3-sync` | Unix pipe support (`translate -` reading from `sys.stdin`) | **Candidate (`4.1.2`)**: trivial, high-value CLI improvement |
| [`KristobalJunta/py-googletrans-html`](https://github.com/KristobalJunta/py-googletrans-html) | 1 | 2020-05-13 | +4 / -45 | `v3-sync` | HTML-preserving translation mode | **Candidate (`4.2.0`+)**: evaluate HTML preservation (see also `pygtrans`) |
| [`edwardyeung/py-googletrans`](https://github.com/edwardyeung/py-googletrans) | 0 | 2021-12-11 | +2 / -15 | `v3-sync` | Fixed parsing crash on gender-specific (masculine/feminine) French translations in RPC mode | Keep in mind if implementing RPC `batchexecute` |
| [`Manka-Muakido/py-googletrans`](https://github.com/Manka-Muakido/py-googletrans) | 0 | 2024-06-24 | +4 / -15 | `v3-sync` | Edge-case fix for strings containing newlines/spaces in RPC mode | Keep in mind for whitespace/newline regression tests |
| [`kpengboy/py-googletrans`](https://github.com/kpengboy/py-googletrans) | 0 | 2025-12-05 | +1 / -0 | `v4-async` | Updated ISO 639-1 / BCP-47 language list (PR #450) | **Already integrated in v4.1.0** (with legacy aliases preserved) |
| [`Eyad-Jawad/py-googletrans`](https://github.com/Eyad-Jawad/py-googletrans) | 0 | 2026-07-05 | +1 / -0 | `v4-async` | Fixed `requirements.txt` `h11==0.16.0` conflict (PR #454) | **Candidate (`4.1.2`)**: regenerate `requirements.txt` with `uv` |
| [`npt-1707/py-googletrans`](https://github.com/npt-1707/py-googletrans) | 0 | 2026-05-17 | +1 / -0 | `v4-async` | Patched CVE-2015-9251 in `docs/_build/html/_static/jquery-3.5.1.js` (PR #452) | **Candidate (`4.1.2`)**: remove committed `docs/_build/` artifacts entirely |
| [`piyushgarg/py-googletrans`](https://github.com/piyushgarg/py-googletrans) | 0 | 2025-11-05 | +4 / -0 | `v4-async` | Converted `translate` CLI script to `async`/`await` | **Already integrated in v4.0.3** (`googletrans/cli.py`) |

---

## 4. Candidate Features Extracted from Fork Mining

Grouped by target milestone for `googletrans-curl`:

### Quick Wins (Target: `4.1.2`)
1. **CLI Unix pipe / `stdin` support** (from `sunghyuk/py-googletrans`): allow `echo "Hello" | translate -d de` or `translate - -d de`.
2. **Configurable `verify` (SSL) & `follow_redirects`** (from `wanderinghusky/py-googletrans`, `a-j-albert/py-googletrans-fork`): essential for enterprise proxies/MITM certificates and regional redirects.
3. **Upstream PR hygiene** (`Eyad-Jawad/py-googletrans` `requirements.txt` fix; `npt-1707/py-googletrans` `docs/_build` cleanup).

### Feature Additions (Target: `4.2.0`)
4. **Automatic Smart Chunking for >5,000-character texts** (inspired by `Andru1999/py-googletrans` & `deep-translator`): optional `auto_chunk=True` (or opt-in flag) splitting cleanly on paragraph/sentence boundaries to respect Google's 5k limit.
5. **Optional `batchexecute` RPC Backend** (inspired by `ShivangKakkar/googletrans`, `ivan-khomich/aiogtrans`, upstream `feature/rpc`): provides fallback resilience and richer metadata (gender variants, alternative translations) if `translate_a/single` degrades.
6. **Optional Merged-Batch Translation** (inspired by `Insutanto/py-googletrans`): reduce HTTP calls for short string lists while falling back cleanly if delimiters are altered.

---

## 5. Related Documents

- [Complete 699-Fork Catalog](./forks-catalog.md)
- [Upstream Branches Analysis](./branches-analysis.md)
- [Upstream & Local Issues/PRs Audit](./issues-prs-audit.md)
- [PyPI Ecosystem & `googletrans-tester` Benchmark](./pypi-implementations.md)
- [ADR 0003: Multi-Endpoint Resiliency & Fallback Strategy](../adr/0003-multi-endpoint-resiliency-and-fallback-strategy.md)
