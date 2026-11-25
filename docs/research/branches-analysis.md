# Upstream Branches Analysis (`ssut/py-googletrans`)

> **Snapshot Date:** 2026-11-25  
> **Upstream Repository:** [ssut/py-googletrans](https://github.com/ssut/py-googletrans)  
> **Default Branch:** `main` (`db0567f89d`, 2025-04-25 — also the fork baseline of `googletrans-curl`)

---

## 1. Complete Inventory of All 11 Upstream Branches

| # | Branch Name | Last Commit Date | Status vs `main` | Ahead / Behind | Author(s) | Summary | Action for `googletrans-curl` |
|--:|-------------|------------------|------------------|---------------:|-----------|---------|-------------------------------|
| 1 | `main` | 2025-04-25 | default | 0 / 0 | SuHun Han / contributors | Release `4.0.2` baseline (`db0567f`) | Already our base commit |
| 2 | `dependabot/uv/h2-4.4.1` | 2026-08-08 | **ahead** | **+1 / -0** | `dependabot[bot]` | Bumps `h2` from `4.1.0` to `4.4.1` in `requirements.txt` (PR #455). Note: `h2>=4.4.0` dropped Python 3.9! | Regenerate lock/requirements cleanly for Python >=3.8 (`4.1.2`); check Python version floor |
| 3 | `dependabot/uv/idna-3.15` | 2026-05-19 | **ahead** | **+1 / -0** | `dependabot[bot]` | Bumps `idna` from `3.10` to `3.15` in `requirements.txt` (PR #453) | Include when regenerating `requirements.txt` / `uv.lock` (`4.1.2`) |
| 4 | `feature/rpc` | 2021-03-11 | diverged | **+11 / -16** | SuHun Han, Alain Rouillon, Terry Zhuo, Mufeed Ali | Implements Google's `_/TranslateWebserverUi/data/batchexecute` RPC (`MkEWBc`) protocol — shipped as `4.0.0-rc1` | **High Value (`4.2.0`):** Reference blueprint for optional `batchexecute` fallback endpoint |
| 5 | `feature/temp-fix-for-missing-tkk-tokens` | 2020-12-02 | diverged | **+4 / -16** | SuHun Han, Alain Rouillon | Sets default `service_urls` to `translate.googleapis.com` (`3.1.0-alpha`) to bypass missing `tkk` tokens | Already superseded by `main` (v4 uses `translate.googleapis.com` by default) |
| 6 | `feature/enhance-use-of-direct-api` | 2020-12-02 | diverged | **+6 / -16** | Alain Rouillon, SuHun Han | Extends direct API (`translate.googleapis.com`) usage without TKK and adds descriptive `gtoken` error messages (#234, #237) | Core behavior already in `main`; review descriptive `gtoken.py` error message for `4.1.2` |
| 7 | `feature/async-await` | 2020-07-11 | behind | 0 / -26 | SuHun Han | Early stub branch created before v4 async work; 0 commits ahead of `main` | No action (empty/obsolete) |
| 8 | `refactor` | 2017-10-02 | diverged | +5 / -60 | SuHun Han | Early 2017 refactor: token array fix, removed unused compacted-json decoder, added `Pipfile` | Historical / superseded |
| 9 | `documentation` | 2017-03-15 | diverged | +1 / -75 | SuHun Han | Added Sphinx `solar` theme and restructured `docs/` | Already in repo history; Sphinx docs need modernization anyway |
| 10 | `feature-custom-service-url` | 2017-03-11 | diverged | +1 / -77 | SuHun Han | Original implementation of customizable `service_urls` | Already merged in v2+ |
| 11 | `clean-workflow` | 2017-03-10 | diverged | +12 / -89 | SuHun Han | Original v2.0.0 rewrite (`gtoken.py`, `client.py`, `README.rst`, `.travis.yml`) | Historical / superseded |

---

## 2. Detailed Analysis of Branches Ahead of `main`

### 2.1 `feature/rpc` (+11 / -16, last commit 2021-03-11) — **Most Valuable Technical Branch**

This is the branch that produced `googletrans==4.0.0-rc1` (still downloaded ~75k+ times/month via forks like `googletrans-py`, `googletrans-wheel2-py`, and `googletransfork`).

**What it changed (+164/-15 in `googletrans/client.py`, +27/-2 in `models.py`, +1 in `urls.py`):**
- Added `TRANSLATE_RPC = 'https://{host}/_/TranslateWebserverUi/data/batchexecute'` (`urls.py`).
- Added `_build_rpc_request(text, dest, src)` building the `f.req` form payload for RPC ID `MkEWBc`.
- Added `_translate_legacy()` vs `_translate()` (RPC) methods, eliminating the need for `TokenAcquirer` (`gtoken.py`) entirely.
- Returned richer `extra_data` fields: `possible-translations`, `possible-mistakes`, `definitions`, `synonyms`, `examples`, `see-also`, and `confidence`.
- Included community fixes `#281` (`raise_Exception` attribute typo) and `#275` (edge-case response parsing).

**Why `ssut` didn't merge `feature/rpc` into v4.0.0–4.0.2:**
In late 2024, `ssut` revived `main` directly from v3.x (`translate_a/single` on `translate.googleapis.com` with `client=gtx`), making it `async` with `httpx[http2]` and leaving `feature/rpc` unmerged.

**Why it matters for `googletrans-curl`:**
- Daily telemetry from [googletrans-tester](https://flynn0.github.io/googletrans-tester/) shows that `batchexecute` RPC forks (`googletrans-wheel2-py`, `googletransfork`) achieve **100% pass rates** over the past 30 days—never experiencing the `HTTP 429` "untranslated echo" that plagues plain `httpx` on `translate_a/single`—though they can occasionally hit `ReadTimeout` under short timeouts.
- Conversely, upstream Issue #446 noted that Traditional Chinese language detection worked correctly in `4.0.0-rc1` (`batchexecute`) while failing on `gtx`.
- **Recommendation (`4.2.0`):** Do **not** replace `translate_a/single` (keep it as default for speed and compatibility), but evaluate adding `endpoint="rpc"` (or automatic fallback to `batchexecute`) powered by our `curl-cffi` session! See [ADR 0003](../adr/0003-multi-endpoint-resiliency-and-fallback-strategy.md).

### 2.2 `feature/enhance-use-of-direct-api` (+6 / -16, 2020-12-02) & `feature/temp-fix-for-missing-tkk-tokens` (+4 / -16, 2020-12-02)

- Both branches were precursors to `feature/rpc` authored by Alain Rouillon (#237) and SuHun Han (#234).
- Core change: switching default host to `translate.googleapis.com` (`DEFAULT_CLIENT_SERVICE_URLS`) so `client=gtx` works without scraping `tkk` from `translate.google.com`.
- **Small remaining gem:** Commit `16418d2774` (`refactor(gtoken): descriptive error message (#234)`) improved `gtoken.py` so that when a user explicitly configures `service_urls=['translate.google.com']` and Google omits `tkk`, `TokenAcquirer` raises a clear, actionable error rather than a cryptic `AttributeError: 'NoneType' object has no attribute 'group'`.
- **Recommendation (`4.1.2`):** Audit `googletrans/gtoken.py` (which currently still has silent fallback/potential `AttributeError` in `_update()`) and add a descriptive error or automatic fallback notice when `tkk` cannot be extracted.

### 2.3 `dependabot/uv/h2-4.4.1` (+1 / 0, 2026-08-08) & `dependabot/uv/idna-3.15` (+1 / 0, 2026-05-19)

- Both are automated Dependabot PRs (#455 and #453) updating `requirements.txt` in upstream.
- **Important Caveat on `h2==4.4.1`:** `h2` 4.4.0 **dropped Python 3.9 support** (requiring Python >=3.10). Because `googletrans-curl` currently declares `requires-python = ">=3.8"` in `pyproject.toml`, blindly pinning `h2==4.4.1` in `requirements.txt` would break Python 3.8/3.9 installs!
- **Recommendation (`4.1.2`):**
  1. Fix `requirements.txt` using `uv pip compile` (also resolving PR #454's `h11==0.16.0` vs `httpcore==1.0.7` conflict) or clearly mark `requirements.txt` as dev/reference only while relying on `pyproject.toml` + `uv.lock`.
  2. Decide in `4.2.0`/`4.3.0` whether to raise `requires-python` to `>=3.9` or `>=3.10` (Python 3.8 reached EOL in Oct 2024; Python 3.9 reached EOL in Oct 2025).

### 2.4 Historical 2017 Branches (`clean-workflow`, `documentation`, `feature-custom-service-url`, `refactor`) & `feature/async-await`

- All five are completely obsolete historical branches from 2017–2020 whose useful features were merged years ago.
- No ideas remain unimplemented from these branches.

---

## 3. Summary of Branch Ideas for `googletrans-curl`

| Idea | Source Branch | Target Release | Priority |
|------|---------------|----------------|----------|
| Regenerate `requirements.txt` & resolve `h11`/`idna`/`h2` safely for supported Python versions | `dependabot/uv/idna-3.15`, `dependabot/uv/h2-4.4.1` | `4.1.2` | High |
| Descriptive error handling in `gtoken.py` when `tkk` missing on webapp URLs | `feature/enhance-use-of-direct-api` | `4.1.2` | Medium |
| Optional `batchexecute` RPC backend & fallback mode (over `curl_cffi`) | `feature/rpc` | `4.2.0` | High |
| Evaluate raising `requires-python` (3.8/3.9 EOL vs `h2>=4.4`) | `dependabot/uv/h2-4.4.1` | `4.2.0` / `4.3.0` | Medium |
