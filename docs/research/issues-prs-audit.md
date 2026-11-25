# Upstream & Local Issues / Pull Requests Audit

> **Snapshot Date:** 2026-11-25  
> **Scope:** All open issues/PRs and notable 2025–2026 closed issues on [ssut/py-googletrans](https://github.com/ssut/py-googletrans), all issues/PRs on [kreier/googletrans-curl](https://github.com/kreier/googletrans-curl), and a consistency audit of `googletrans-curl` documentation and packaging files.

---

## 1. Upstream Open Issues (`ssut/py-googletrans`) — 5 Open

| # | Created / Updated | Comments | Title | Status in `googletrans-curl` | Follow-Up Needed? |
|--:|-------------------|---------:|-------|------------------------------|-------------------|
| [#457](https://github.com/ssut/py-googletrans/issues/457) | 2026-08-31 / 2026-11-03 | 19 | Text is returned on the original language | **Resolved (v4.0.3 / v4.1.0 / v4.1.1)** — `curl-cffi` eliminates HTTP 429; `RateLimitError`/`TranslationError` + warning logs prevent silent echoes; `ipv4=True` resolves libcurl DNS timeout | Monitor thread; consider optional retry/endpoint fallback in `4.2.0` |
| [#451](https://github.com/ssut/py-googletrans/issues/451) | 2026-05-12 / 2026-05-12 | 0 | Add option for sync translator | **Resolved (v4.1.0)** — `SyncTranslator` (1-line drop-in `from googletrans import SyncTranslator as Translator`) + `translate_sync()` / `detect_sync()` | None (verified by `googletrans-tester`) |
| [#448](https://github.com/ssut/py-googletrans/issues/448) | 2025-08-11 / 2025-08-11 | 0 | The translated text has an additional prefix (some irrelevant symbols) | **Regression-tested (v4.1.0)** — Backtick/markdown text verified cleanly in `tests/test_unit.py` | Keep live regression test for markdown/backtick edge cases |
| [#447](https://github.com/ssut/py-googletrans/issues/447) | 2025-07-18 / 2025-11-06 | 6 | `translate` script failing (completely) | **Resolved (v4.0.3 / v4.1.1)** — `googletrans/cli.py` uses `asyncio.run()` (Python 3.16+ safe, avoids deprecated `get_event_loop()`), root `./translate` delegates cleanly to `googletrans.cli.main` | Add stdin pipe support (`translate -`) in `4.1.2` |
| [#446](https://github.com/ssut/py-googletrans/issues/446) | 2025-06-25 / 2025-11-07 | 3 | Incorrect source language code for Traditional Chinese text | **Resolved (v4.1.0)** — Neural model tag inspection fallback (`data[0][0][8]`) handles Traditional Chinese (`我想檢查一下它是否正常運作。`) cleanly | Verify multi-sentence Traditional Chinese cases from Nov 2025 comments (`donate110`) in live tests |

---

## 2. Upstream Open Pull Requests (`ssut/py-googletrans`) — 6 Open

| # | Created | Author | Title | Files Touched | Status in `googletrans-curl` | Recommended Action (`4.1.2`) |
|--:|---------|--------|-------|---------------|------------------------------|------------------------------|
| [#455](https://github.com/ssut/py-googletrans/pull/455) | 2026-08-08 | `dependabot[bot]` | `chore(deps): bump h2 from 4.1.0 to 4.4.1` | `requirements.txt` | **Not applied** (`requirements.txt` still pins `h2==4.1.0`) | **Caution:** `h2>=4.4.0` dropped Python 3.9! Do not hard-pin `4.4.1` while supporting Python 3.8–3.9; regenerate `requirements.txt` via `uv` or drop legacy `requirements.txt` |
| [#454](https://github.com/ssut/py-googletrans/pull/454) | 2026-07-05 | `Eyad-Jawad` | `Fix requirements file conflict by regenerating it using uv` | `requirements.txt` | **STILL AFFECTED!** Our [requirements.txt](../../requirements.txt#L13-L19) still has `h11==0.16.0` alongside `httpcore==1.0.7` (which requires `h11<0.15,>=0.13`) AND `# via py-googletrans`! | **Fix in `4.1.2`:** Regenerate `requirements.txt` via `uv pip compile pyproject.toml -o requirements.txt` (or remove redundant pinned `requirements.txt` if unused) |
| [#453](https://github.com/ssut/py-googletrans/pull/453) | 2026-05-19 | `dependabot[bot]` | `chore(deps): bump idna from 3.10 to 3.15` | `requirements.txt` | **Not applied** (`requirements.txt` pins `idna==3.10`) | **Fix in `4.1.2`:** Resolved automatically when regenerating `requirements.txt` and updating `uv.lock` |
| [#452](https://github.com/ssut/py-googletrans/pull/452) | 2026-05-17 | `npt-1707` | `Fix potentially vulnerable cloned function` (CVE-2015-9251 in `jquery-3.5.1.js`) | `docs/_build/html/_static/jquery-3.5.1.js` | **STILL AFFECTED!** Prebuilt Sphinx HTML output including `docs/_build/html/_static/jquery-3.5.1.js` is still tracked in our git repository! | **Fix in `4.1.2`:** Remove `docs/_build/` from git tracking and add `docs/_build/` to `.gitignore` (generated HTML build artifacts should not be committed) |
| [#450](https://github.com/ssut/py-googletrans/pull/450) | 2025-12-05 | `kpengboy` | `Update list of languages and codes` | `client.py`, `constants.py`, `tests/test_client.py` | **Resolved (v4.1.0)** — Modern ISO 639-1 & BCP-47 codes integrated, `ee` fixed to Ewe, legacy 3-letter codes preserved as backward-compatible aliases | Verify whether any additional Google Translate languages added in 2026 (e.g., via `/translate_a/l`) are missing |
| [#449](https://github.com/ssut/py-googletrans/pull/449) | 2025-09-25 | `TimaSv-Uk` | `Update __init__.py` (`__version__` mismatch) | `googletrans/__init__.py` | **Resolved** — `__version__ = "4.1.1"` matches `pyproject.toml` | Add a deterministic unit test asserting `googletrans.__version__ == pyproject.toml version` in `4.1.2`! |

---

## 3. Notable Recently Closed Upstream Issues (2025–2026)

Several closed issues were auto-closed by `stale[bot]` without being fixed upstream and remain directly relevant to `googletrans-curl`:

| # | Closed | Title | Relevance & Action |
|--:|--------|-------|--------------------|
| [#441](https://github.com/ssut/py-googletrans/issues/441) | 2025-07-19 (`stale[bot]`) | **Doc update: new length limit 5k** | **STILL OUTDATED in `googletrans-curl`!** Both [README.md](../../README.md#L335) and [docs/index.rst](../../docs/index.rst#L36) still state `15,000` / `15k` characters. Google Translate's single-request limit is now **~5,000 characters**. **Fix docs in `4.1.2`** and consider automatic chunking in `4.2.0`! |
| [#438](https://github.com/ssut/py-googletrans/issues/438) | 2025-06-27 (`stale[bot]`) | Afar language translation not working (`aar` vs `aa`) | **Already fixed in v4.1.0** (`aa` added alongside `aar` alias). |
| [#434](https://github.com/ssut/py-googletrans/issues/434) / [#435](https://github.com/ssut/py-googletrans/issues/435) | 2025-05-06 (`stale[bot]`) | Translation quality differs from `translate.google.com` web | Community noted `gtx` sometimes yields different phrasing than web `batchexecute` or `dict-chrome-ex` / `clients5`. Supports adding configurable endpoint modes in `4.2.0` ([ADR 0003](../adr/0003-multi-endpoint-resiliency-and-fallback-strategy.md)). |
| [#433](https://github.com/ssut/py-googletrans/issues/433) | 2025-02-08 | `service_urls=['translate.google.com']` returns 403 / empty | Related to TLS fingerprinting & missing `tkk` on webapp endpoint; `curl-cffi` mitigates 403, and `gtoken.py` error handling should be tightened in `4.1.2`. |
| [#425](https://github.com/ssut/py-googletrans/issues/425) | 2025-02-04 | `httpcore._exceptions.ProtocolError: COMPRESSION_ERROR` CPU surge | `httpx` HTTP/2 transport bug; mitigated by default `curl-cffi` transport, worth noting in transport docs. |

---

## 4. `kreier/googletrans-curl` Issues & PRs

| # | Type | State | Date | Title | Summary |
|--:|------|-------|------|-------|---------|
| [#1](https://github.com/kreier/googletrans-curl/issues/1) | Issue | Closed | 2026-11-03 | Curl timeout - related to IPv4 or IPv6? | 30s DNS timeout (`CurlError` 28) on networks with broken IPv6 resolution |
| [#2](https://github.com/kreier/googletrans-curl/pull/2) | PR | Merged | 2026-11-03 | `fix: resolve libcurl DNS timeout by supporting IPv4 and curl_options (fixes #1)` | Released in `v4.1.1` (`ipv4=True`, `ip_resolve`, `curl_options`, `CurlOpt`, CLI `-4`) |

---

## 5. Repository Documentation & Consistency Audit (Action Items for `4.1.2`)

Reviewing all documentation and packaging files across `kreier/googletrans-curl` uncovered the following concrete inconsistencies that should be cleaned up in **`4.1.2`**:

| File | Inconsistency / Gap Found | Recommended Fix (`4.1.2`) |
|------|---------------------------|---------------------------|
| [README.md](../../README.md) | Still claims ~15,000 character limit (line 335); lacks links to `docs/research/` & `docs/adr/` | Update character limit to ~5,000 chars (per Issue #441); add Research & Architecture links (troubleshooting section already added 2026-11-25) |
| [docs/index.rst](../../docs/index.rst) | 1. Still says `~15k characters` (line 36).<br>2. Still links to `https://github.com/ssut/py-googletrans/blob/master/googletrans/constants.py#L3:1` (line 209).<br>3. `literalinclude` lines `70-182` for `LANGUAGES` are stale after v4.1.0 language updates.<br>4. Missing `ipv4=True`, `transport`, `impersonate`, and `googletrans` uninstall troubleshooting. | Update `docs/index.rst` to match `README.md`, fix `literalinclude` ranges and repo links, document `ipv4`/`transport` |
| [CONTRIBUTING.md](../../CONTRIBUTING.md) | Completely un-updated from upstream ~2017: references `git clone https://github.com/ssut/py-googletrans`, `coveralls==1.1`, `master` branch, `Travis CI`, and missing `ISSUE_TEMPLATE.md` | Rewrite for `kreier/googletrans-curl` (`uv`, `pytest -m "not live"`, `ruff check`, `main` branch, GitHub Actions CI, link to `AGENTS.md`) |
| [requirements.txt](../../requirements.txt) | Has upstream PR #454 conflict (`h11==0.16.0` vs `httpcore==1.0.7`), stale `idna==3.10`/`h2==4.1.0`, and `# via py-googletrans (pyproject.toml)` comments | Regenerate cleanly via `uv pip compile pyproject.toml -o requirements.txt` (respecting Python version compatibility) or clarify its role |
| `docs/_build/` | Pre-built HTML artifacts tracked in git, containing vulnerable `jquery-3.5.1.js` (CVE-2015-9251, upstream PR #452) | `git rm -r docs/_build` and add `docs/_build/` to `.gitignore` |
| `.travis.yml` | Obsolete legacy Travis CI config (replaced by `.github/workflows/ci.yml`) | Remove `.travis.yml` in `4.1.2` |
| [CHANGELOG.md](../../CHANGELOG.md) | Accurate through `4.1.1`, though `ROADMAP.md` previously jumped from `4.1.1` directly to `4.2.0` | Add `4.1.2` milestone in `ROADMAP.md` and keep `CHANGELOG.md` synced upon release |
| [UPSTREAM.md](../../UPSTREAM.md) | Lacks links to the new fork/branch/issue research reports and current upstream sync status | Update `UPSTREAM.md` with current sync status and links to `docs/research/` |
| `googletrans/__init__.py` vs `pyproject.toml` | Currently synced (`4.1.1`), but no automated test guards against version drift (upstream PR #449 happened because of drift) | Add deterministic unit test checking `__version__` matches `pyproject.toml` |
