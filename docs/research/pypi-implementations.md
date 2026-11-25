# PyPI Google Translate Ecosystem & `googletrans-tester` Analysis

> **Snapshot Date:** 2026-11-25  
> **Primary Telemetry Source:** [flynn0/googletrans-tester](https://flynn0.github.io/googletrans-tester/) (`v0.1.5`, 71 daily runs tracked from `2026-10-10` to `2026-11-25`, 37 PyPI packages)  
> **Extended Discovery:** 12+ additional major Google Translate / multi-provider Python packages on PyPI inspected directly via wheel/sdist source analysis.

---

## 1. `googletrans-tester` Benchmark Summary (37 Packages)

As of **2026-11-25 (03:08 UTC)**:
- **Passing (latest run):** **14 / 37 (37.8%)**
  - **8 Rock-Solid (0 failures in the last 30 days):** `googletrans-curl`, `freetrans-py`, `py-trans`, `mintrans`, `googletransfork`, `googletrans-wheel2-py`, `gotranslate`, `googletranswheel2`
  - **6 Intermittent (≥1 failure in the last 30 days):** `googletrans`, `googletrans-py`, `googletrans-py39`, `googletrans-modified`, `googletrans-sw`, `Flask-Googletrans`
- **Active Failing:** **18 / 37 (48.6%)**
- **Defunct / Deprecated:** **5 / 37 (13.5%)**

---

## 2. Deep Source Audit of All 14 Passing Packages

### 2.1 The 8 Rock-Solid Implementations (0 Failures in Last 30 Days)

| Package | Version | API | 30d Pass Rate | All-Time | Avg Latency | Monthly DL | HTTP Client | Google Endpoint & Technique | Key Takeaway for `googletrans-curl` |
|---------|---------|-----|--------------:|---------:|------------:|-----------:|-------------|-----------------------------|-------------------------------------|
| [`googletrans-curl`](https://pypi.org/project/googletrans-curl/) | `4.1.1` | `async, sync` | **45/45 (100%)** | 63/63 (100%) | 463 ms | 1,072 | `curl_cffi` + `httpx` | `translate.googleapis.com/translate_a/single` (`gtx`) + Chrome TLS impersonation | Baseline reference; proves `curl_cffi` eliminates 429 echoes completely |
| [`freetrans-py`](https://pypi.org/project/freetrans-py/) | `0.1.0` | `async, sync` | **25/25 (100%)** | 25/25 (100%) | 262 ms | 407 | `curl_cffi` + `httpx` | Sibling project (`kreier/freetrans`) using `curl_cffi` + `translate_a/single` | Confirms `curl_cffi` stability across namespaces |
| [`py-trans`](https://pypi.org/project/py-trans/) | `0.6.1` | `async, sync` | **24/24 (100%)** | 24/24 (100%) | **108 ms** | 296 | `requests` / `aiohttp` | **`clients5.google.com/translate_a/t?client=at`** (+ MyMemory, TranslateDict, Translate.com) | **Huge insight:** `clients5.google.com` (`client=at`) is ultra-fast (108 ms), needs no TKK token, and had 0 failures! |
| [`gotranslate`](https://pypi.org/project/gotranslate/) | `1.0.0` | `sync` | **37/37 (100%)** | 37/37 (100%) | **115 ms** | 27 | `requests` | `translate.googleapis.com/translate_a/single?client=gtx` | Clean API helpers (`translate_file`, `translate_sentences`, `is_language_supported`, language details/flags) |
| [`mintrans`](https://pypi.org/project/mintrans/) | `1.1.0` | `async, sync` | **35/35 (100%)** | 35/35 (100%) | 634 ms | 67 | `requests` / `aiohttp` | `translate.googleapis.com/translate_a/single?client=gtx` + **live Chrome UA** fetched from `googlechromelabs.github.io/chrome-for-testing` + **retry decorator on rate limits** (+ Bing/DeepL) | **Great idea:** built-in `retry_on_rate_limit` with backoff & dynamic modern Chrome UA |
| [`googletrans-wheel2-py`](https://pypi.org/project/googletrans-wheel2-py/) | `4.0.0` | `sync` | **45/45 (100%)** | 63/63 (100%) | 254 ms | 27 | `httpx>=0.22` | `_/TranslateWebserverUi/data/batchexecute` (StarkBotsIndustries `4.0.0-rc1` RPC) | Proves `batchexecute` avoids `gtx` 429 echoes completely |
| [`googletransfork`](https://pypi.org/project/googletransfork/) | `1.0.1` | `sync` | **45/45 (100%)** | 51/51 (100%) | 403 ms | 34 | `httpx==0.13.3` | `_/TranslateWebserverUi/data/batchexecute` (`Suro4ek/py-googletrans` `4.0.0-rc1` RPC) | Same RPC stability, but broken legacy `httpx==0.13.3` pin |
| [`googletranswheel2`](https://pypi.org/project/googletranswheel2/) | `4.0.0` | `sync` | **45/45 (100%)** | 50/51 (98.0%) | 378 ms | 0 | `httpx>=0.22` | `_/TranslateWebserverUi/data/batchexecute` (`googletranswheel2` namespace) | 1 historical `ReadTimeout` before 30d window |

### 2.2 The 6 Intermittent Implementations (Passed Latest Run, ≥1 Failure in Last 30 Days)

Inspecting `runs_history.json` reveals **two crystal-clear root causes** explaining every single failure across all 6 intermittent packages:

| Package | Version | API | 30d Pass / Fail | All-Time | Avg Latency | Monthly DL | Root Cause of Failures |
|---------|---------|-----|----------------:|---------:|------------:|-----------:|------------------------|
| [`googletrans`](https://pypi.org/project/googletrans/) | `4.0.2` | `async` | 38/45 (**7 fails**) | 46/63 (73.0%) | 607 ms | 1,629,378 | **17× `Untranslated echo output: 'Hello world'`** — `httpx` gets HTTP 429 on `translate_a/single` and `raise_exception=False` echoes original text |
| [`googletrans-modified`](https://pypi.org/project/googletrans-modified/) | `1.1.1` | `sync` | 38/45 (**7 fails**) | 46/63 (73.0%) | 446 ms | 31 | **17× `Untranslated echo output: 'Hello world'`** — identical `httpx` + `translate_a/single` 429 echo failure |
| [`Flask-Googletrans`](https://pypi.org/project/Flask-Googletrans/) | `0.11` | `async` | 38/45 (**7 fails**) | 41/51 (80.4%) | 296 ms | 0 | **10× `Untranslated echo output: 'Hello world'`** — wraps upstream `googletrans` directly |
| [`googletrans-py`](https://pypi.org/project/googletrans-py/) | `4.0.0` | `sync` | 40/45 (**5 fails**) | 57/63 (90.5%) | 973 ms | 75,984 | **6× `ReadTimeout: The read operation timed out`** — StarkBotsIndustries `batchexecute` RPC with short default timeout |
| [`googletrans-py39`](https://pypi.org/project/googletrans-py39/) | `4.0.2` | `sync` | 39/45 (**6 fails**) | 56/63 (88.9%) | 879 ms | 347 | **7× `ReadTimeout: The read operation timed out`** — same `batchexecute` RPC timeout issue |
| [`googletrans-sw`](https://pypi.org/project/googletrans-sw/) | `4.0.1` | `sync` | 39/45 (**6 fails**) | 56/63 (88.9%) | 1,602 ms | 28 | **7× `ReadTimeout: The read operation timed out`** — same `batchexecute` RPC timeout issue (highest latency: 1.6s) |

> **Critical Validation:** Every single `httpx`-based `translate_a/single` package without browser TLS impersonation suffered repeated silent 429 echoes (73%–80% uptime), whereas `googletrans-curl` (using the exact same `translate_a/single` endpoint via `curl_cffi`) achieved **100.0% (63/63)** uptime!

### 2.3 Failure Taxonomy of the 23 Failing / Defunct Packages in `googletrans-tester`

| Failure Category | Count | Packages | Lesson Learned |
|------------------|------:|----------|----------------|
| **Obsolete TKK token scraping (`AttributeError: 'NoneType' object has no attribute 'group'`)** | 6 | `googletransx`, `googletrans-temp`, `py-googletrans-html`, `googletrans-wheel`, `ggtrans` | Never depend on scraping `tkk` from `translate.google.com` as the default path |
| **Broken HTML / JSON response parsing (`IndexError` / `False` / `None`)** | 5 | `googletrans2`, `googletranslate-python`, `paraphrase-googletranslate`, `googletranslator-new`, `SmallGoogleTranslator` | Fragile positional indexing or scraping breaks silently when Google tweaks DOM/JSON |
| **Packaging / Namespace / Import / Init Errors** | 5 | `py-googletrans`, `googletrans-di`, `simple-googletrans`, `googletransapi`, `cloud-translator` (unawaited coroutine) | Keep `googletrans` namespace clean, test wheel installs in isolated venvs |
| **Direct HTTP 429 / Untranslated Echo** | 3 | `googletrans-python`, `unlimited-machine-translator`, `vtrans` | Unimpersonated HTTP clients get rate-limited hard |
| **Permanently Defunct (5 skipped in daily runs)** | 5 | `googletranslate` (yanked), `googletrans2020` (broken `playsound`), `google-translate-py` (dead Apps Script macro), `python-translator` (removed `div.result-container`), `googletranslate-neon-plugin` (missing `google-tx`) | Avoid third-party relay scripts and fragile CSS selectors |

---

## 3. Extended PyPI Ecosystem Discovery (12+ Additional Major Implementations)

Beyond the 37 packages currently tracked in `googletrans-tester`, we discovered and audited **12 major Google Translate implementations** (plus 4 offline/self-hosted translation engines) on PyPI—several with massive adoption (**`deep-translator` alone exceeds `googletrans` in monthly PyPI downloads**):

| Package | Version | Last Release | Monthly DL* | Sync / Async | HTTP Stack | Google Endpoint(s) Used | Notable Features Missing in `googletrans-curl` |
|---------|---------|--------------|------------:|--------------|------------|-------------------------|------------------------------------------------|
| [`deep-translator`](https://github.com/nidhaloff/deep_translator) | `1.11.4` | 2023-06-28 | **1,703,733** | Sync only | `requests` + `bs4` | **`https://translate.google.com/m`** (mobile web HTML scraping) | `translate_file()`, `translate_batch()`, clean 5k char validation, 10+ providers (DeepL, Microsoft, Yandex, MyMemory, LibreTranslate, ChatGPT) |
| [`translate`](https://github.com/terryyin/google-translate-python) | `3.8.1` | 2026-07-06 | 287,564 | Sync only | `requests` + `click` | MyMemory / LibreTranslate / Microsoft / DeepL (not Google web) | Rich `click` CLI, config file |
| [`translators`](https://github.com/uliontse/translators) | `6.0.4` | 2026-01-21 | High (6.x) | **Both** | `httpx`, `requests`, `niquests`, `ai-cloudscraper` | Google V1 (`translate_a/single`) **+ V2 (`batchexecute`)** + **`consent.google.com/save`** handling | **Consent cookie bypass** (critical for EU IPs!), multi-endpoint V1/V2, 30+ engines, `pre_accelerate()` host latency check |
| [`gpytranslate`](https://github.com/DavideGalilei/gpytranslate) | `2.1.0` | 2025-12-22 | Active | **Both** (`Translator` + `SyncTranslator`) | `httpx[socks]` + `aiofiles` | `translate.google.com/translate_a/single` + **`translate_tts`** | **Text-to-Speech (`tts`)**, SOCKS proxy support (`httpx[socks]`), async file I/O (`aiofiles`) |
| [`pygtrans`](https://github.com/foyoux/pygtrans) | `1.6.2` | 2025-07-15 | 4,827 | Sync only | `requests[socks]` | **`translate.google.*/translate_a/t` (`client=at`)**, `/translate_a/single`, **`/translate_a/l`** (dynamic language list), official Cloud v2 API | **HTML translation (`fmt="html"`)**, **TTS (`tts`)**, **dynamic language list (`/translate_a/l`)**, `split_list_by_content_size()` smart batching, optional official Google Cloud API key mode |
| [`translatepy`](https://github.com/Animenosekai/translate) | `2.3` | 2022-03-26 | Active | Sync (async wrapper) | `requests` + `bs4` + `pyuseragents` | **Multi-endpoint Google:** `batchexecute`, `clients5.google.com/translate_a/t` (`dict-chrome-ex`), `translate.googleapis.com/translate_a/single` (`gtx`, `tw-ob`, `webapp`), `translate_tts` | **Automatic multi-endpoint fallback**, **SQLite/in-memory response caching**, **TTS**, **transliteration**, **spellcheck**, **dictionary/examples**, UA rotation |
| [`google-trans-new`](https://github.com/lushan88a/google_trans_new) | `1.1.9` | 2020-12-04 | 21,161 | Sync only | `urllib3` / `requests` | `_/TranslateWebserverUi/data/batchexecute` | Lightweight pure-RPC client, alternative pronunciation/translations (unmaintained since 2020) |
| [`async-google-trans-new`](https://github.com/sevenc-nanashi/async_google_trans_new) | `1.4.6` | 2022-10-02 | Low | Async only | `aiohttp` | `_/TranslateWebserverUi/data/batchexecute` | Async `aiohttp` port of `google-trans-new` |
| [`easygoogletranslate`](https://github.com/ahmeterenodaci/easygoogletranslate) | `0.0.4` | 2022-11-13 | Active | Sync only | `requests` | `https://translate.google.com/m?tl=...&sl=...&q=...` | Ultra-minimal mobile HTML endpoint, `translate_file()`, zero BS4 dependency (regex extraction) |
| [`mtranslate`](https://github.com/mouuff/mtranslate) | `1.8` | 2021-01-02 | Active | Sync only | stdlib `urllib` | `http://translate.google.com/m?tl=...&sl=...&q=...` | Zero external dependencies (pure stdlib), tiny footprint |
| [`aiogoogletrans`](https://github.com/sim1/aiogoogletrans) | `3.3.3` | 2022-06-29 | Low | Async only | `httpx` | `translate_a/single` | Early async fork of `py-googletrans` |
| [`pygoogletranslation`](https://github.com/Saravananslb/py-googletranslation) | `2.0.6` | 2021-03-02 | 299 | Sync only | `requests` + `nltk` + `PyPDF2` + `docx2txt` | `batchexecute` + `translate_a/element.js` | Document translation (`.pdf`, `.docx`, `.txt`) + NLTK sentence splitting (very heavy dependencies) |

*\*Note: `pypistats.org` returned `0` / rate-limited on a few packages during bulk query; exact figures shown where returned.*

**Also worth noting (non-Google-scraping / local / proxy alternatives):**
- `argostranslate` (`1.11.0`, 2026-02) — offline OpenNMT neural translation
- `libretranslatepy` (`2.1.4`, 2024-04) — LibreTranslate API bindings
- `lingva` (`5.0.7`, 2026-08) — Lingva Translate (privacy frontend proxy to Google Translate)
- `dl-translate` (`0.3.1`, 2024-04) — HuggingFace mBART/M2M100 local translation

> **Suggestion for `flynn0/googletrans-tester`:** Adding `deep-translator`, `translators`, `gpytranslate`, `pygtrans`, `translatepy`, `easygoogletranslate`, and `google-trans-new` to `googletrans-tester` would give an even broader real-world reliability comparison across Google's 4 distinct endpoints (`translate_a/single`, `clients5/translate_a/t`, `batchexecute`, and `/m`).

---

## 4. Technical Comparison of Google Translate's 4 Unofficial Endpoints

Auditing all 49 packages (37 in `googletrans-tester` + 12 additional) shows that the entire Python ecosystem talks to **four distinct Google Translate endpoints**, each with complementary strengths and failure modes:

| Endpoint | URL Pattern | Auth / Token | Speed | Metadata Richness | Primary Failure Mode | Used By |
|----------|-------------|--------------|-------|-------------------|----------------------|---------|
| **1. Direct Single (`gtx`)** *(current default in `googletrans-curl`)* | `https://translate.googleapis.com/translate_a/single?client=gtx` | None | Fast (~115–460 ms) | Good (`pronunciation`, `extra_data`, confidence, neural lang tags) | HTTP 429 under non-browser TLS (solved by `curl_cffi`); ~5k char limit | `googletrans`, `googletrans-curl`, `gotranslate`, `mintrans`, `gpytranslate` |
| **2. Android / Chrome Extension (`clients5` / `at`)** | `https://clients5.google.com/translate_a/t?client=at` (or `dict-chrome-ex`) | None | **Fastest (~108 ms)** | Minimal (translated text + detected language) | Different JSON schema; less dictionary/pronunciation metadata | `py-trans`, `pygtrans`, `translatepy` |
| **3. Web RPC (`batchexecute`)** | `https://translate.google.com/_/TranslateWebserverUi/data/batchexecute` (`rpcids=MkEWBc`) | None (`f.req` form POST) | Moderate (~250–1,600 ms) | **Richest** (synonyms, definitions, examples, gender variants, accurate Trad. Chinese detection) | Occasional `ReadTimeout` under short timeouts; complex nested JSON array parsing | `feature/rpc` (`4.0.0-rc1`), `googletrans-wheel2-py`, `googletransfork`, `translators`, `google-trans-new` |
| **4. Mobile HTML (`/m`)** | `https://translate.google.com/m?sl=...&tl=...&q=...` | None | Fast | Minimal (translated text only; no pronunciation/detect confidence) | HTML class/structure changes (`result-container`); EU consent redirects | `deep-translator`, `easygoogletranslate`, `mtranslate` |

---

## 5. High-Value Features Worth Evaluating for `googletrans-curl`

| Feature | Best Inspiration(s) | Drop-in Safe? | Proposed Milestone | Rationale |
|---------|---------------------|---------------|-------------------|-----------|
| **Retry with exponential backoff + jitter** (on HTTP 429 / 5xx / transient `ConnectTimeout`) | `mintrans` (`retry_on_rate_limit`) | Yes (opt-in `max_retries=0` or low default `2`) | `4.2.0` | Smooths over transient network blips & rate-limit spikes without breaking existing callers |
| **Multi-endpoint fallback** (`gtx` → `clients5/at` → `batchexecute`) | `translatepy`, `py-trans`, `translators`, upstream `feature/rpc` | Yes (`endpoint="single"` default, optional `endpoint="auto"` / `"rpc"` / `"clients5"`) | `4.2.0` | Insurance if Google tightens `translate_a/single` or if users want richer RPC metadata / faster `clients5` fallback (see [ADR 0003](../adr/0003-multi-endpoint-resiliency-and-fallback-strategy.md)) |
| **Smart auto-chunking for texts >5,000 chars** | `deep-translator`, `pygtrans`, `Andru1999/py-googletrans` | Yes (opt-in `auto_chunk=False` or transparent when >5k) | `4.2.0` | Directly addresses Google's 5k character limit (Issue #441) without heavy NLP deps (paragraph/sentence/word boundary splitter) |
| **EU Consent Cookie Handling (`consent.google.com`)** | `translators` | Yes (internal transport behavior) | `4.2.0` | Prevents redirect/consent loops on European servers when using `translate.google.com` |
| **Optional `verify` SSL & `follow_redirects` kwargs** | `wanderinghusky/py-googletrans`, `a-j-albert/py-googletrans-fork` | Yes (backward-compatible kwargs) | `4.1.2` / `4.2.1` | Solves corporate proxy / self-signed cert / regional redirect issues across both `curl_cffi` and `httpx` |
| **CLI `stdin` piping & file translation (`translate -`, `translate --file`)** | `sunghyuk/py-googletrans`, `deep-translator`, `gotranslate` | Yes | `4.1.2` (stdin), `4.2.0` (file) | Massive usability boost for shell pipelines with minimal code |
| **Optional Text-to-Speech (`tts`)** | `gpytranslate`, `pygtrans`, `translatepy` | Yes (additive method) | `4.3.0+` (evaluate) | Lightweight (`translate_tts` endpoint), zero extra deps; keep scope focused |
| **Optional Response Caching (in-memory LRU)** | `translatepy` | Yes (opt-in `cache_size=0`) | `4.2.1` / `4.3.0` | Cuts redundant network traffic for repeated UI strings & batch scripts |
| **Dynamic language list verification script (`/translate_a/l`)** | `pygtrans` | Yes (dev/maintenance script) | `4.2.0` | Automated CI/dev check to keep `googletrans.constants.LANGUAGES` current with Google |
