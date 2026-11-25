# Ecosystem Research & Release Planning Index

> **Research Date:** 2026-11-25  
> **Prepared For:** Release `4.1.2` (early December 2026) and the `4.2.0`–`4.3.0` roadmap.

This directory documents a comprehensive four-pillar investigation of the `googletrans` ecosystem conducted before cutting `googletrans-curl` `4.1.2` and designing `4.2.0`.

---

## Research Reports

| Pillar | Document | Scope | Key Headline Finding |
|--------|----------|-------|----------------------|
| **1. Upstream Forks** | [forks-analysis.md](./forks-analysis.md) & [forks-catalog.md](./forks-catalog.md) | All **740** network forks (`699` direct public + `92` nested) of `ssut/py-googletrans` | **76.0% (531)** never modified; **6.0% (42)** synced only; **18.0% (126)** truly modified. Of those 126, **101** are legacy sync v2/v3, **23** async-only, and **`kreier/googletrans-curl` is the ONLY fork supporting both async + sync and using `curl-cffi`**. |
| **2. Upstream Branches** | [branches-analysis.md](./branches-analysis.md) | All **11** branches on `ssut/py-googletrans` | `feature/rpc` (+11/-16) provides the `batchexecute` RPC blueprint; `dependabot/uv/h2-4.4.1` drops Python 3.9 (caution); `feature/enhance-use-of-direct-api` has a small `gtoken` error-message improvement worth porting. |
| **3. Issues, PRs & Consistency** | [issues-prs-audit.md](./issues-prs-audit.md) | All 5 open issues, 6 open PRs, 2025–2026 closed issues on upstream + local repo consistency audit | All 5 open upstream issues are already resolved in `googletrans-curl`, **but** 4 repo hygiene gaps remain for `4.1.2`: `requirements.txt` `h11` conflict (PR #454), tracked `docs/_build/` jQuery CVE (PR #452), outdated `15k`→`5k` char limit docs (Issue #441), and stale `CONTRIBUTING.md` / `docs/index.rst`. |
| **4. PyPI Implementations** | [pypi-implementations.md](./pypi-implementations.md) | All **37** packages in [googletrans-tester](https://flynn0.github.io/googletrans-tester/) + **12** major external PyPI implementations | `googletrans-curl` is **63/63 (100%)** while unimpersonated `httpx` (`googletrans` 4.0.2) drops to **73%** due to silent 429 echoes. Auditing passing peers revealed `clients5.google.com/translate_a/t?client=at` (~108 ms, 100%), `batchexecute` RPC (100% with adequate timeouts), auto-chunking, retry/backoff, and EU consent handling. |

---

## Architecture Decision Records (`docs/adr/`)

See [docs/adr/README.md](../adr/README.md) for architectural decisions grounded in this research:
- [ADR 0001: Drop-in `googletrans` Namespace & `curl-cffi` Default Transport](../adr/0001-drop-in-namespace-and-curl-cffi-transport.md) *(Accepted)*
- [ADR 0002: Dual Asynchronous (`Translator`) and Synchronous (`SyncTranslator`) API](../adr/0002-dual-async-and-sync-api.md) *(Accepted)*
- [ADR 0003: Multi-Endpoint Resiliency, Retry, and Auto-Chunking Strategy](../adr/0003-multi-endpoint-resiliency-and-fallback-strategy.md) *(Proposed)*
- [ADR 0004: Modular Transport Subpackage & Session Configuration Architecture](../adr/0004-modular-transport-and-session-architecture.md) *(Proposed)*

---

## Master Candidate Matrix (Prioritized for Future Releases)

> **Note:** No code changes have been made yet; this matrix guides implementation starting with `4.1.2`.

| Priority | Candidate Improvement | Source(s) | Target Milestone | Effort | Risk |
|----------|-----------------------|-----------|------------------|--------|------|
| **P0** | Publish `README.md` `ImportError` / `site-packages` troubleshooting & update `15k` → `5k` char limit in `README.md` and `docs/index.rst` | User report, Upstream Issue #441 | `4.1.2` | Low | None |
| **P0** | Regenerate `requirements.txt` cleanly (fix `h11==0.16.0` vs `httpcore==1.0.7` conflict & update `idna`) | Upstream PR #454, #453 | `4.1.2` | Low | Low |
| **P0** | Remove tracked `docs/_build/` artifacts (eliminates `jquery-3.5.1.js` CVE-2015-9251) & add to `.gitignore` | Upstream PR #452 | `4.1.2` | Low | None |
| **P1** | Modernize `CONTRIBUTING.md`, fix `docs/index.rst` links/line ranges, remove legacy `.travis.yml` | Consistency Audit | `4.1.2` | Low | None |
| **P1** | Add deterministic unit test asserting `googletrans.__version__ == pyproject.toml` | Upstream PR #449 | `4.1.2` | Low | None |
| **P1** | Add CLI `stdin` piping (`translate -` or piped input) & tighten `gtoken.py` missing-TKK error | `sunghyuk/py-googletrans`, `feature/enhance-use-of-direct-api` | `4.1.2` | Low | Low |
| **P1** | Support `verify` (SSL) and `follow_redirects` kwargs across both transports | `wanderinghusky/py-googletrans`, `a-j-albert/py-googletrans-fork` | `4.1.2` / `4.2.1` | Low | Low |
| **P1** | Built-in retry with exponential backoff & jitter on HTTP 429 / 5xx / transient timeouts | `mintrans` | `4.2.0` | Medium | Low |
| **P1** | Smart auto-chunking for texts exceeding 5,000 characters (paragraph/sentence-aware) | `deep-translator`, `pygtrans`, `Andru1999/py-googletrans` | `4.2.0` | Medium | Low |
| **P2** | Multi-endpoint backend & fallback (`single`/`gtx`, `clients5`/`at`, `rpc`/`batchexecute`) | `feature/rpc`, `py-trans`, `translatepy`, `ShivangKakkar/googletrans` | `4.2.0` | High | Medium |
| **P2** | Modular `googletrans/transport/` subpackage (`base.py`, `curl.py`, `httpx.py`) + benchmarks | `ROADMAP.md`, ADR 0004 | `4.2.1` | Medium | Low |
| **P2** | Optional merged-batch mode, response caching, HTML translation mode, dynamic `/translate_a/l` audit script | `Insutanto`, `translatepy`, `pygtrans`, `KristobalJunta` | `4.2.0`–`4.3.0` | Medium | Low |
| **P3** | Evaluate Python minimum version (`>=3.9` or `>=3.10` given `h2>=4.4` & Python 3.8/3.9 EOL) | Upstream PR #455 | `4.3.0` | Low | Medium (policy) |
