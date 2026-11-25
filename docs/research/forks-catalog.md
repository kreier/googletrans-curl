# Complete Catalog of `ssut/py-googletrans` Forks

> **Snapshot Date:** 2026-11-25 | **Upstream Baseline:** `ssut/py-googletrans@db0567f` (v4.0.2)
> **Companion Analysis:** See [forks-analysis.md](./forks-analysis.md) for thematic insights, candidate features, and strategic takeaways.

## Count Reconciliation

- **GitHub `forks_count` (network counter):** `740` (includes private forks, nested forks-of-forks, and deleted/re-parented network entries)
- **Accessible direct public forks (GitHub REST API):** `699`
  - **Category A — Truly Modified Forks (`ahead_by > 0` on default or feature branch):** `126` (`18.0%`)
  - **Category B — Synced-Only / No Unique Commits (`pushed_at > created_at`, `ahead_by == 0`):** `42` (`6.0%`)
  - **Category C — Never Modified After Fork (`pushed_at <= created_at`):** `531` (`76.0%`)
- **Nested Forks-of-Forks (`forks_count > 0` among direct forks):** `92` across `20` forks

## Distribution by Creation Year

| Year | Total Direct Forks | Truly Modified (`ahead > 0`) | Synced Only (`ahead == 0`) | Never Modified (`pushed <= created`) |
|------|-------------------:|-----------------------------:|---------------------------:|-------------------------------------:|
| 2015 | 8 | 0 | 2 | 6 |
| 2016 | 3 | 0 | 0 | 3 |
| 2017 | 48 | 0 | 11 | 37 |
| 2018 | 85 | 16 | 4 | 65 |
| 2019 | 98 | 10 | 2 | 86 |
| 2020 | 111 | 17 | 3 | 91 |
| 2021 | 72 | 13 | 3 | 56 |
| 2022 | 64 | 13 | 2 | 49 |
| 2023 | 103 | 21 | 8 | 74 |
| 2024 | 59 | 21 | 5 | 33 |
| 2025 | 31 | 8 | 2 | 21 |
| 2026 | 17 | 7 | 0 | 10 |
| **Total** | **699** | **126** | **42** | **531** |

## API Model & HTTP Library Breakdown (126 Truly Modified Forks)

| API Paradigm | Count | Share |
|--------------|------:|------:|
| `v3-sync` | 101 | 80.2% |
| `v4-async` | 23 | 18.3% |
| `both (async+sync)` | 1 | 0.8% |
| `no_client_py` | 1 | 0.8% |

| HTTP Client Library (detected via imports) | Count |
|--------------------------------------------|------:|
| `httpx+httpcore` | 64 |
| `requests` | 32 |
| `httpx` | 24 |
| `aiohttp` | 4 |
| `curl_cffi+httpx+requests` | 1 |
| `unknown` | 1 |

---

## Category A: All 126 Modified Forks (Sorted by Last Push, Newest First)

| # | Repository | Stars | Created | Last Push | Ahead / Behind | API Model | HTTP Lib | Nature of Changes | Representative Commit(s) |
|--:|------------|------:|---------|-----------|---------------:|-----------|----------|-------------------|--------------------------|
| 1 | [kreier/googletrans-curl](https://github.com/kreier/googletrans-curl) | 12 | 2026-10-07 | 2026-11-05 | +14 / -0 | `both (async+sync)` | `curl_cffi+httpx` | curl-cffi transport & dual sync/async, deps/packaging, languages/constants, batch/chunking, docs/CI/tests | chore: bump version to 4.0.3 and add curl_cffi support; feat: establish googletrans-curl 4.0.3 drop-in package |
| 2 | [a-j-albert/py-googletrans-fork](https://github.com/a-j-albert/py-googletrans-fork) | 0 | 2026-08-01 | 2026-08-01 | +1 / -0 | `v4-async` | `httpx` | edits (.gitignore, googletrans/client.py) | In _translate |
| 3 | [Eyad-Jawad/py-googletrans](https://github.com/Eyad-Jawad/py-googletrans) | 0 | 2026-07-05 | 2026-07-05 | +1 / -0 (`fixRequirementsConflict`) | `v4-async` | `httpx` | deps/packaging | Fix requirements file conflict by regenerating it using |
| 4 | [shhommychon/py-papagotrans](https://github.com/shhommychon/py-papagotrans) | 0 | 2026-06-03 | 2026-06-03 | +3 / -0 (`develop`) | `v4-async` | `httpx` | batch/chunking | Initial commit; Merge commit db0567f from community/main |
| 5 | [npt-1707/py-googletrans](https://github.com/npt-1707/py-googletrans) | 0 | 2026-05-17 | 2026-05-17 | +1 / -0 (`fix_CVE-2015-9251`) | `v4-async` | `httpx` | HTML translation, docs/CI/tests | docs/_build/html/_static/jquery-3.5.1.js: Ajax: Mitigat |
| 6 | [nvfungamer-gif/py-googletrans](https://github.com/nvfungamer-gif/py-googletrans) | 0 | 2026-05-15 | 2026-05-15 | +1 / -0 (`patch-1`) | `v4-async` | `httpx` | docs/CI/tests | Update report.yml |
| 7 | [6801318d8d/py-googletrans](https://github.com/6801318d8d/py-googletrans) | 0 | 2026-01-21 | 2026-01-21 | +1 / -0 (`patch-1`) | `v4-async` | `httpx` | edits (README.rst) | Remove signs from code (more easire to copy-paste) |
| 8 | [kpengboy/py-googletrans](https://github.com/kpengboy/py-googletrans) | 0 | 2025-12-04 | 2025-12-05 | +1 / -0 (`update-lang-codes`) | `v4-async` | `httpx` | languages/constants | Update list of languages and codes |
| 9 | [piyushgarg/py-googletrans](https://github.com/piyushgarg/py-googletrans) | 0 | 2025-11-05 | 2025-11-05 | +4 / -0 | `v4-async` | `httpx` | edits (translate) | Correct result formatting in translate function; Convert translate function to use async/await |
| 10 | [michsethowusu/py-googletrans](https://github.com/michsethowusu/py-googletrans) | 0 | 2025-10-09 | 2025-10-10 | +2 / -0 | `v4-async` | `httpx` | languages/constants | Update constants.py; updated langs |
| 11 | [khof312/py-googletrans](https://github.com/khof312/py-googletrans) | 0 | 2025-09-30 | 2025-09-30 | +1 / -0 (`patch-1`) | `v4-async` | `httpx` | edits (googletrans/__init__.py) | Update __init__.py |
| 12 | [TimaSv-Uk/py-googletrans](https://github.com/TimaSv-Uk/py-googletrans) | 0 | 2025-09-25 | 2025-09-25 | +1 / -0 (`patch-1`) | `v4-async` | `httpx` | edits (googletrans/__init__.py) | Update __init__.py |
| 13 | [massifsurfer/py-googletrans](https://github.com/massifsurfer/py-googletrans) | 0 | 2025-05-13 | 2025-05-13 | +1 / -0 (`patch-1`) | `v4-async` | `httpx` | languages/constants | Update constants.py |
| 14 | [AxesAccess/py-googletrans](https://github.com/AxesAccess/py-googletrans) | 0 | 2025-05-02 | 2025-05-02 | +2 / -0 | `v4-async` | `httpx` | deps/packaging, batch/chunking | Update __version__ to 4.0.2; Merge pull request #1 from AxesAccess/update-version |
| 15 | [raf-sh/py-googletrans](https://github.com/raf-sh/py-googletrans) | 0 | 2025-04-12 | 2025-04-12 | +1 / -7 (`rsh/add-all-supported-languages`) | `v4-async` | `httpx` | languages/constants | Add all languages |
| 16 | [ivan-khomich/aiogtrans](https://github.com/ivan-khomich/aiogtrans) | 0 | 2024-07-03 | 2025-01-13 | +102 / -15 | `v4-async` | `httpx` | RPC batchexecute / 4.0.0-rc1, async rewrite, gtoken/TKK fix, deps/packaging, batch/chunking, CLI, docs/CI/tests | Remove majority of things that we don't need; Push? |
| 17 | [adityaprasad502/yafgt](https://github.com/adityaprasad502/yafgt) | 0 | 2022-12-24 | 2024-11-27 | +28 / -65 | `v4-async` | `httpx` | async rewrite, gtoken/TKK fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 18 | [c-goosen/py-googletrans](https://github.com/c-goosen/py-googletrans) | 0 | 2023-09-30 | 2024-10-16 | +19 / -13 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, proxy/SSL/network, batch/chunking, CLI, error handling, endpoint/service URL, docs/CI/tests | feat: enhance use of direct api (#237); refactor(gtoken): descriptive error message (#234) |
| 19 | [locolemat/py-googletrans](https://github.com/locolemat/py-googletrans) | 0 | 2024-09-23 | 2024-09-23 | +2 / -13 | `v3-sync` | `httpx+httpcore` | docs/CI/tests | Update README.rst; Cleaning up some official files |
| 20 | [Suro4ek/py-googletrans](https://github.com/Suro4ek/py-googletrans) | 0 | 2024-09-09 | 2024-09-23 | +2 / -13 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, languages/constants | edit sah; update |
| 21 | [sam-0706/py-googletrans-personal](https://github.com/sam-0706/py-googletrans-personal) | 0 | 2024-08-20 | 2024-08-20 | +2 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, deps/packaging | first contribution; Update setup.py |
| 22 | [pranavhk15/py-googletrans](https://github.com/pranavhk15/py-googletrans) | 0 | 2024-08-10 | 2024-08-10 | +3 / -15 | `v3-sync` | `httpx` | deps/packaging, CLI | Update setup.py; Update client.py |
| 23 | [lizzie8023/py-googletrans](https://github.com/lizzie8023/py-googletrans) | 0 | 2024-07-31 | 2024-07-31 | +1 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | Update Pipfile |
| 24 | [Manka-Muakido/py-googletrans](https://github.com/Manka-Muakido/py-googletrans) | 0 | 2022-05-02 | 2024-06-24 | +4 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1 | Fix string with breakline/spaces ; 1 |
| 25 | [erikriver/py-googletrans](https://github.com/erikriver/py-googletrans) | 0 | 2024-06-08 | 2024-06-08 | +8 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, gtoken/TKK fix, deps/packaging, CLI | remove legacy httpx library typing code; Updated httpx version |
| 26 | [bobby728/py-googletrans](https://github.com/bobby728/py-googletrans) | 0 | 2024-06-08 | 2024-06-08 | +1 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | Update httpx dependency to be compatible with other pac |
| 27 | [python-fixed-modules/googletrans](https://github.com/python-fixed-modules/googletrans) | 0 | 2024-06-05 | 2024-06-05 | +3 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, deps/packaging, CLI | Update setup.py; Update client.py |
| 28 | [brianjp93/py-googletrans](https://github.com/brianjp93/py-googletrans) | 0 | 2024-06-01 | 2024-06-01 | +3 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | Loosen requirement; hack |
| 29 | [Jelouh/py-googletrans](https://github.com/Jelouh/py-googletrans) | 0 | 2024-05-18 | 2024-05-18 | +1 / -15 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, error handling | Bug fixed AttributeError in RE_TKK.search |
| 30 | [Arfs6/py-googletrans](https://github.com/Arfs6/py-googletrans) | 0 | 2024-05-13 | 2024-05-14 | +4 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | deleted pipfiles and updated setup.py; changed version specifier for httpx from >= to == |
| 31 | [bllendev/py-googletrans](https://github.com/bllendev/py-googletrans) | 2 | 2023-04-18 | 2024-05-11 | +30 / -15 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, batch/chunking, error handling, docs/CI/tests | running tests, installed coverage and pytest in pipfile; passing tests ! |
| 32 | [Abemelekermi/py-googletrans](https://github.com/Abemelekermi/py-googletrans) | 1 | 2024-05-07 | 2024-05-07 | +1 / -15 (`language_list_fix`) | `v3-sync` | `httpx+httpcore` | languages/constants | added oromo language into LANGUAGES list |
| 33 | [Priyanshu-hawk/py-googletrans_patch](https://github.com/Priyanshu-hawk/py-googletrans_patch) | 0 | 2024-03-22 | 2024-05-05 | +3 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, CLI | Update client.py; Update Pipfile |
| 34 | [kongonggong/aiogtrans](https://github.com/kongonggong/aiogtrans) | 0 | 2024-05-02 | 2024-05-02 | +68 / -15 | `v4-async` | `httpx` | RPC batchexecute / 4.0.0-rc1, async rewrite, gtoken/TKK fix, deps/packaging, batch/chunking, CLI, docs/CI/tests | Remove majority of things that we don't need; Push? |
| 35 | [ShivangKakkar/googletrans](https://github.com/ShivangKakkar/googletrans) | 52 | 2022-04-13 | 2024-04-28 | +33 / -16 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, gtoken/TKK fix, deps/packaging, CLI, error handling, endpoint/service URL, docs/CI/tests | feat: enhance use of direct api (#237); refactor(gtoken): descriptive error message (#234) |
| 36 | [govind636/py-googletrans](https://github.com/govind636/py-googletrans) | 0 | 2024-03-18 | 2024-03-20 | +4 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, CLI | Update setup.py; Update client.py |
| 37 | [MikeSoft/py-googletrans](https://github.com/MikeSoft/py-googletrans) | 0 | 2024-03-15 | 2024-03-15 | +2 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | Update setup.py; Update setup.py |
| 38 | [aobolensk/aiogoogletrans](https://github.com/aobolensk/aiogoogletrans) | 0 | 2023-02-10 | 2024-03-08 | +28 / -65 | `v4-async` | `httpx` | async rewrite, gtoken/TKK fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 39 | [gaetan1903/py-googletrans](https://github.com/gaetan1903/py-googletrans) | 0 | 2022-02-07 | 2024-03-02 | +4 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, batch/chunking | Force Make Work on httpx>0.13.3; Force Make Work on httpx>0.13.3 |
| 40 | [ssealionn/hangzhoutalktest](https://github.com/ssealionn/hangzhoutalktest) | 0 | 2024-02-22 | 2024-02-27 | +1 / -15 | `v3-sync` | `httpx+httpcore` | languages/constants | Update constants.py |
| 41 | [leen2233/py-googletrans](https://github.com/leen2233/py-googletrans) | 0 | 2024-02-18 | 2024-02-18 | +1 / -15 (`patch-1`) | `v3-sync` | `httpx+httpcore` | languages/constants | Update constants.py, add turkmen language to languages |
| 42 | [KarwanKhalid/py-googletrans](https://github.com/KarwanKhalid/py-googletrans) | 0 | 2024-01-17 | 2024-01-17 | +1 / -15 | `v3-sync` | `httpx+httpcore` | languages/constants | Update constants.py |
| 43 | [fauzaanu/py-googletrans](https://github.com/fauzaanu/py-googletrans) | 0 | 2023-04-10 | 2024-01-15 | +21 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, gtoken/TKK fix, deps/packaging, languages/constants, CLI, docs/CI/tests | Update constants.py; Update client.py |
| 44 | [doublethinklab/py-googletrans](https://github.com/doublethinklab/py-googletrans) | 0 | 2024-01-02 | 2024-01-04 | +5 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, batch/chunking | Upgrade httpx; Bump version |
| 45 | [Amark19/py-googletrans](https://github.com/Amark19/py-googletrans) | 0 | 2023-11-26 | 2023-11-26 | +2 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | Update setup.py; Update setup.py |
| 46 | [luvwinnie/py-googletrans](https://github.com/luvwinnie/py-googletrans) | 0 | 2023-11-15 | 2023-11-15 | +1 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | update the httpx and httpcore |
| 47 | [rishiraj/py-googletrans](https://github.com/rishiraj/py-googletrans) | 0 | 2023-11-15 | 2023-11-15 | +2 / -15 | `v3-sync` | `httpx+httpcore` | edits (Pipfile, googletrans/client.py) | fix shit; fix more shit |
| 48 | [talolard/py-googletrans](https://github.com/talolard/py-googletrans) | 0 | 2023-11-14 | 2023-11-14 | +3 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | Update Pipfile; Update Pipfile |
| 49 | [CyberAristocracy/pyaiogoogletrans](https://github.com/CyberAristocracy/pyaiogoogletrans) | 0 | 2023-10-04 | 2023-10-25 | +28 / -15 | `v3-sync` | `httpx` | RPC batchexecute / 4.0.0-rc1, async rewrite, gtoken/TKK fix, batch/chunking, CLI, error handling, endpoint/service URL, docs/CI/tests | feat: enhance use of direct api (#237); refactor(gtoken): descriptive error message (#234) |
| 50 | [Pandaaaa906/py-googletrans](https://github.com/Pandaaaa906/py-googletrans) | 0 | 2020-09-08 | 2023-10-09 | +6 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, batch/chunking | Force Make Work on httpx>0.13.3; Force Make Work on httpx>0.13.3 |
| 51 | [redaiq90/py-googletrans](https://github.com/redaiq90/py-googletrans) | 0 | 2023-09-29 | 2023-09-29 | +2 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, CLI | Update client.py; Update setup.py |
| 52 | [Worrarat1/py-googletrans](https://github.com/Worrarat1/py-googletrans) | 0 | 2023-09-07 | 2023-09-07 | +3 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, CLI | Update setup.py; Update client.py |
| 53 | [joseprzmoreno/py-googletrans](https://github.com/joseprzmoreno/py-googletrans) | 0 | 2023-07-02 | 2023-07-02 | +1 / -15 | `v3-sync` | `httpx+httpcore` | languages/constants | Newly added languages |
| 54 | [w11114m/googletrans](https://github.com/w11114m/googletrans) | 0 | 2023-06-29 | 2023-06-29 | +7 / -16 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, proxy/SSL/network, CLI, error handling, endpoint/service URL | feat: enhance use of direct api (#237); refactor(gtoken): descriptive error message (#234) |
| 55 | [parkeunsang/py-googletrans](https://github.com/parkeunsang/py-googletrans) | 0 | 2023-06-25 | 2023-06-25 | +1 / -15 (`feature/httpx-sync`) | `v3-sync` | `httpx+httpcore` | deps/packaging | remove legacy httpx library typing code |
| 56 | [541n7215/py-googletrans](https://github.com/541n7215/py-googletrans) | 0 | 2019-12-20 | 2023-06-11 | +1 / -46 (`dependabot/pip/pyyaml-5.1`) | `v3-sync` | `requests` | deps/packaging | Bump pyyaml from 3.12 to 5.1 |
| 57 | [el1sha256/py-googletrans](https://github.com/el1sha256/py-googletrans) | 0 | 2023-04-28 | 2023-04-28 | +1 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging | change requirements |
| 58 | [arpitjain799/py-googletrans](https://github.com/arpitjain799/py-googletrans) | 0 | 2023-04-26 | 2023-04-27 | +3 / -15 | `v3-sync` | `httpx+httpcore` | docs/CI/tests | Added CodeQL code; Delete .github/workflows/codeql.yml |
| 59 | [HellBoy-OP/py-googletrans](https://github.com/HellBoy-OP/py-googletrans) | 1 | 2023-04-15 | 2023-04-15 | +5 / -15 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, languages/constants, CLI | Update client.py; Update constants.py |
| 60 | [sandy1709/py-googletrans](https://github.com/sandy1709/py-googletrans) | 0 | 2021-12-10 | 2023-04-03 | +7 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, batch/chunking | Force Make Work on httpx>0.13.3; Force Make Work on httpx>0.13.3 |
| 61 | [hnguyen1910/py-googletrans](https://github.com/hnguyen1910/py-googletrans) | 0 | 2023-03-20 | 2023-03-25 | +13 / -15 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, languages/constants, batch/chunking, CLI, docs/CI/tests | Update Pipfile; Update setup.py |
| 62 | [Eugene-Lam/py-googletrans](https://github.com/Eugene-Lam/py-googletrans) | 0 | 2023-03-15 | 2023-03-15 | +1 / -15 | `v3-sync` | `httpx+httpcore` | edits (Pipfile) | on9 |
| 63 | [OleksandrS0/py-googletrans](https://github.com/OleksandrS0/py-googletrans) | 0 | 2023-01-30 | 2023-01-30 | +1 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, proxy/SSL/network | httpcore.AsyncHTTPProxy line 54 |
| 64 | [ibogretsov/py-googletrans](https://github.com/ibogretsov/py-googletrans) | 0 | 2023-01-07 | 2023-01-07 | +3 / -15 (`4.0.0rc2`) | `v3-sync` | `httpx` | RPC batchexecute / 4.0.0-rc1, deps/packaging | Make code the same as in version googletrans==4.0.0rc1; Bump version httpx to version 0.23.3 |
| 65 | [patrickorlando/py-googletrans](https://github.com/patrickorlando/py-googletrans) | 0 | 2022-12-20 | 2022-12-20 | +2 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, error handling | update to 4.0.0rc1; fix exception issue |
| 66 | [bartmachielsen/py-googletrans](https://github.com/bartmachielsen/py-googletrans) | 2 | 2020-05-04 | 2022-12-08 | +1 / -45 | `v3-sync` | `requests` | edits (googletrans/utils.py) | Update utils.py |
| 67 | [lance10t/py-googletrans](https://github.com/lance10t/py-googletrans) | 0 | 2020-03-07 | 2022-12-08 | +1 / -45 (`dependabot/pip/certifi-2022.12.7`) | `v3-sync` | `requests` | deps/packaging | Bump certifi from 2017.7.27.1 to 2022.12.7 |
| 68 | [rtk-rnjn/py-googletrans](https://github.com/rtk-rnjn/py-googletrans) | 1 | 2021-08-10 | 2022-08-02 | +1 / -15 (`sourcery/master`) | `v3-sync` | `httpx+httpcore` | edits (docs/conf.py, example/translate_word_doc.py) | 'Refactored by Sourcery' |
| 69 | [devforth/aiogoogletrans](https://github.com/devforth/aiogoogletrans) | 0 | 2022-06-23 | 2022-06-28 | +30 / -65 | `v4-async` | `httpx` | async rewrite, gtoken/TKK fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, endpoint/service URL, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 70 | [anjelab04/py-googletrans](https://github.com/anjelab04/py-googletrans) | 0 | 2022-05-30 | 2022-05-30 | +1 / -15 | `v3-sync` | `httpx+httpcore` | languages/constants | Update constants.py |
| 71 | [KobyO/py-googletrans_jo](https://github.com/KobyO/py-googletrans_jo) | 1 | 2022-05-14 | 2022-05-14 | +1 / -15 | `v3-sync` | `httpx+httpcore` | languages/constants | Updated supported languages |
| 72 | [xyluo25/py-googletrans](https://github.com/xyluo25/py-googletrans) | 1 | 2019-11-08 | 2022-05-11 | +1 / -46 (`dependabot/pip/pyyaml-5.1`) | `v3-sync` | `requests` | deps/packaging | Bump pyyaml from 3.12 to 5.1 |
| 73 | [mengbiping/py-googletrans](https://github.com/mengbiping/py-googletrans) | 0 | 2022-05-07 | 2022-05-07 | +3 / -15 | `v3-sync` | `httpx` | deps/packaging, proxy/SSL/network | Allow proxies specified in str.; Upgrade to httpx 0.22 |
| 74 | [Emporus/py-googletransx](https://github.com/Emporus/py-googletransx) | 0 | 2022-04-12 | 2022-04-13 | +7 / -46 | `no_client_py` | `unknown` | unicode/emoji fix, batch/chunking, error handling | Raise HTTPError to help with debuging; Merge 6ded46511c3cd188119ffc1e3e6ad2db1d6ecdc5 into 4ae |
| 75 | [AlexDror/aiogoogletrans2](https://github.com/AlexDror/aiogoogletrans2) | 0 | 2022-02-12 | 2022-02-12 | +26 / -65 | `v4-async` | `aiohttp` | RPC batchexecute / 4.0.0-rc1, async rewrite, gtoken/TKK fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 76 | [AbirHasan2005/py-googletrans](https://github.com/AbirHasan2005/py-googletrans) | 6 | 2022-01-04 | 2022-01-04 | +2 / -15 | `v3-sync` | `httpx` | RPC batchexecute / 4.0.0-rc1 | v4.0.0rc1 (mod); Hmm |
| 77 | [tonycpsu/py-googletrans](https://github.com/tonycpsu/py-googletrans) | 0 | 2022-01-04 | 2022-01-04 | +5 / -16 (`feature/fix-httpx-dependency`) | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, CLI, error handling, endpoint/service URL | feat: enhance use of direct api (#237); refactor(gtoken): descriptive error message (#234) |
| 78 | [KazkiMatz/py-googletrans](https://github.com/KazkiMatz/py-googletrans) | 0 | 2021-12-24 | 2021-12-24 | +5 / -16 | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, CLI, error handling, endpoint/service URL | feat: enhance use of direct api (#237); refactor(gtoken): descriptive error message (#234) |
| 79 | [cemreefe/py-googletrans](https://github.com/cemreefe/py-googletrans) | 0 | 2021-12-12 | 2021-12-12 | +1 / -15 | `v3-sync` | `httpx+httpcore` | languages/constants | Update constants.py |
| 80 | [edwardyeung/py-googletrans](https://github.com/edwardyeung/py-googletrans) | 0 | 2021-12-11 | 2021-12-11 | +2 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1 | fixed bugs cause by feminine & masculine of French; Add files via upload |
| 81 | [ned-razzz/py-googletrans](https://github.com/ned-razzz/py-googletrans) | 0 | 2021-11-22 | 2021-12-08 | +2 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1 | upgrade 4.0.0; py-hanspell connecting |
| 82 | [simonpicard/py-googletrans](https://github.com/simonpicard/py-googletrans) | 0 | 2021-11-24 | 2021-11-26 | +7 / -15 | `v3-sync` | `httpx+httpcore` | RPC batchexecute / 4.0.0-rc1, error handling | pass arg and raise non generic error; v4 |
| 83 | [Arnie97/py-googletrans](https://github.com/Arnie97/py-googletrans) | 0 | 2021-10-12 | 2021-10-12 | +1 / -15 (`patch-1`) | `v3-sync` | `httpx+httpcore` | unicode/emoji fix, deps/packaging | Remove UTF-32 to UTF-16 to UTF-8 conversion |
| 84 | [noirbizarre/py-googletrans](https://github.com/noirbizarre/py-googletrans) | 0 | 2021-09-13 | 2021-09-13 | +1 / -15 (`patch-1`) | `v3-sync` | `httpx+httpcore` | deps/packaging | Fix bad httpx version in setup.py |
| 85 | [FogaProd/py-googletrans](https://github.com/FogaProd/py-googletrans) | 0 | 2021-07-26 | 2021-07-26 | +1 / -15 (`fix-domains`) | `v3-sync` | `httpx+httpcore` | edits (googletrans/constants.py) | Remove outdated translator endpoints |
| 86 | [FoundationGames/py-googletrans](https://github.com/FoundationGames/py-googletrans) | 0 | 2021-07-19 | 2021-07-19 | +1 / -15 | `v3-sync` | `httpx+httpcore` | edits (googletrans/gtoken.py) | Manually copy from an upstream PR commit from a deleted |
| 87 | [mowshon/py-googletrans](https://github.com/mowshon/py-googletrans) | 0 | 2021-05-18 | 2021-05-18 | +1 / -15 (`patch-1`) | `v3-sync` | `httpx+httpcore` | proxy/SSL/network | Fix proxy settings |
| 88 | [sergey-zakharov/py-googletrans](https://github.com/sergey-zakharov/py-googletrans) | 0 | 2021-03-15 | 2021-03-16 | +1 / -15 | `v3-sync` | `httpx+httpcore` | deps/packaging, proxy/SSL/network | httpx proxy usage fixup |
| 89 | [mymy47/py-googletrans](https://github.com/mymy47/py-googletrans) | 0 | 2020-12-08 | 2020-12-08 | +1 / -16 | `v3-sync` | `httpx+httpcore` | deps/packaging | alpha version changes |
| 90 | [wanderinghusky/py-googletrans](https://github.com/wanderinghusky/py-googletrans) | 0 | 2020-09-14 | 2020-09-15 | +3 / -20 (`verify_cert_param`) | `v3-sync` | `httpx+httpcore` | proxy/SSL/network, docs/CI/tests | Turned off verify SSL flag; Added verify as parameter |
| 91 | [adipose/py-googletrans](https://github.com/adipose/py-googletrans) | 0 | 2020-09-09 | 2020-09-09 | +1 / -22 (`patch-1`) | `v3-sync` | `httpx+httpcore` | CLI | Update client.py |
| 92 | [tbm/py-googletrans](https://github.com/tbm/py-googletrans) | 0 | 2020-09-07 | 2020-09-08 | +13 / -25 (`feature/http2`) | `v3-sync` | `httpx+httpcore` | gtoken/TKK fix, deps/packaging, languages/constants, batch/chunking, CLI, error handling, docs/CI/tests | feat(client): add http2 option; chore(deps): update httpx |
| 93 | [bittlingmayer/py-googletrans](https://github.com/bittlingmayer/py-googletrans) | 1 | 2020-07-24 | 2020-07-24 | +5 / -26 | `v3-sync` | `httpx+httpcore` | languages/constants | Add new languages rw, tt, tk; Update constants.py |
| 94 | [lostdragon/py-googletrans](https://github.com/lostdragon/py-googletrans) | 0 | 2020-06-29 | 2020-06-29 | +1 / -34 | `v3-sync` | `requests` | deps/packaging | feat: replace httpx to requests |
| 95 | [whereistejas/py-googletrans](https://github.com/whereistejas/py-googletrans) | 0 | 2020-06-24 | 2020-06-24 | +1 / -34 (`whereistejas-patch-1`) | `v3-sync` | `httpx+httpcore` | edits (googletrans/client.py) | Fix for issue #187 |
| 96 | [QixinLi/py-googletrans](https://github.com/QixinLi/py-googletrans) | 0 | 2020-06-10 | 2020-06-10 | +18 / -37 (`feature/httpx`) | `v3-sync` | `httpx+httpcore` | deps/packaging, error handling, docs/CI/tests | chore(deps): remove requests and then add httpx; chore: update dependencies in setup.py and test-require |
| 97 | [fawazahmed0/py-googletrans](https://github.com/fawazahmed0/py-googletrans) | 0 | 2020-06-08 | 2020-06-08 | +1 / -40 (`dependabot/pip/requests-2.20.0`) | `v3-sync` | `requests` | deps/packaging | Bump requests from 2.13.0 to 2.20.0 |
| 98 | [Djailla/py-googletrans](https://github.com/Djailla/py-googletrans) | 0 | 2020-06-04 | 2020-06-08 | +1 / -46 (`dependabot/pip/pyyaml-5.1`) | `v3-sync` | `requests` | deps/packaging | Bump pyyaml from 3.12 to 5.1 |
| 99 | [0mars/py-googletrans](https://github.com/0mars/py-googletrans) | 1 | 2020-05-26 | 2020-05-26 | +1 / -45 | `v3-sync` | `requests` | error handling | Raise HTTPError to help with debuging |
| 100 | [Alnyz/py-googletrans](https://github.com/Alnyz/py-googletrans) | 2 | 2020-05-14 | 2020-05-14 | +1 / -45 | `v3-sync` | `requests` | gtoken/TKK fix | update gtoken.py |
| 101 | [KristobalJunta/py-googletrans-html](https://github.com/KristobalJunta/py-googletrans-html) | 1 | 2020-05-13 | 2020-05-13 | +4 / -45 | `v3-sync` | `requests` | HTML translation, CLI | chore: update .gitignore; feat: add support for HTML translation |
| 102 | [sknnks/py-googletrans](https://github.com/sknnks/py-googletrans) | 0 | 2020-05-05 | 2020-05-05 | +4 / -45 | `v3-sync` | `requests` | endpoint/service URL, docs/CI/tests | just output translate result; use "translate.google.cn" |
| 103 | [aleksanyan/py-googletrans](https://github.com/aleksanyan/py-googletrans) | 0 | 2019-10-01 | 2020-02-08 | +2 / -46 | `v3-sync` | `requests` | unicode/emoji fix, batch/chunking, CLI | fix googletrans emoji bug; Merge pull request #1 from clinjie/master |
| 104 | [Insutanto/py-googletrans](https://github.com/Insutanto/py-googletrans) | 1 | 2019-11-13 | 2019-11-13 | +1 / -46 (`batch_trans`) | `v3-sync` | `requests` | batch/chunking | support merge batch translate request |
| 105 | [clinjie/py-googletrans](https://github.com/clinjie/py-googletrans) | 0 | 2019-09-25 | 2019-09-25 | +1 / -46 | `v3-sync` | `requests` | unicode/emoji fix | fix googletrans emoji bug |
| 106 | [ilkoretskiy/py-googletrans](https://github.com/ilkoretskiy/py-googletrans) | 0 | 2019-05-23 | 2019-05-25 | +3 / -46 | `v3-sync` | `requests` | deps/packaging, error handling | add new exceptions for too many requests error and for ; fixed a response wrong exception |
| 107 | [Husky2490/py-googletrans](https://github.com/Husky2490/py-googletrans) | 0 | 2019-05-17 | 2019-05-17 | +1 / -46 | `v3-sync` | `requests` | error handling | Raise HTTPError to help with debuging |
| 108 | [sunghyuk/py-googletrans](https://github.com/sunghyuk/py-googletrans) | 0 | 2019-04-10 | 2019-04-22 | +2 / -46 | `v3-sync` | `requests` | unicode/emoji fix, CLI | read args.text from stdin to support unix pipe; fix unicode issue |
| 109 | [annoj/py-googletrans](https://github.com/annoj/py-googletrans) | 0 | 2019-03-26 | 2019-03-26 | +1 / -46 | `v3-sync` | `requests` | docs/CI/tests | Update README.rst |
| 110 | [souranild/py-googletrans](https://github.com/souranild/py-googletrans) | 0 | 2019-01-09 | 2019-01-09 | +1 / -47 | `v3-sync` | `requests` | languages/constants | New langcodes |
| 111 | [altendky/py-googletrans](https://github.com/altendky/py-googletrans) | 0 | 2018-12-30 | 2018-12-30 | +1 / -47 (`altendky-patch-1`) | `v3-sync` | `requests` | CLI | Update client.py |
| 112 | [pbnsilva/py-googletrans](https://github.com/pbnsilva/py-googletrans) | 0 | 2018-11-30 | 2018-12-13 | +2 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | Fixes gtoken; Fixes to gtoken |
| 113 | [abedkhooli/trans](https://github.com/abedkhooli/trans) | 0 | 2018-12-03 | 2018-12-03 | +1 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | fixes token |
| 114 | [u91win/py-googletrans](https://github.com/u91win/py-googletrans) | 0 | 2018-12-03 | 2018-12-03 | +1 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | tkk change |
| 115 | [elzeard91/py-googletrans](https://github.com/elzeard91/py-googletrans) | 4 | 2018-12-01 | 2018-12-01 | +1 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | Update gtoken.py |
| 116 | [Fogapod/aiogoogletrans](https://github.com/Fogapod/aiogoogletrans) | 0 | 2018-06-15 | 2018-11-30 | +22 / -65 | `v4-async` | `aiohttp` | async rewrite, gtoken/TKK fix, unicode/emoji fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, error handling, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 117 | [awkvondo/aiogoogletrans](https://github.com/awkvondo/aiogoogletrans) | 0 | 2018-11-20 | 2018-11-30 | +20 / -65 | `v4-async` | `aiohttp` | async rewrite, gtoken/TKK fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 118 | [stephwag/py-googletrans](https://github.com/stephwag/py-googletrans) | 1 | 2018-09-21 | 2018-11-30 | +10 / -50 | `v3-sync` | `requests` | gtoken/TKK fix, proxy/SSL/network, batch/chunking, error handling | Add raise_exception option to Translator to add workaro; Fix return logic |
| 119 | [yoyonel/py-googletrans](https://github.com/yoyonel/py-googletrans) | 0 | 2018-11-29 | 2018-11-29 | +1 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | fix gToken + update .gitignore |
| 120 | [BoseCorp-Legacy/py-googletrans](https://github.com/BoseCorp-Legacy/py-googletrans) | 48 | 2018-09-20 | 2018-11-29 | +3 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | Add handling for when TKK is already rendered; Updating per PR suggestions made by Hotox |
| 121 | [kngxscn/aiogoogletrans](https://github.com/kngxscn/aiogoogletrans) | 0 | 2018-10-26 | 2018-11-02 | +19 / -65 | `v4-async` | `aiohttp` | async rewrite, gtoken/TKK fix, deps/packaging, languages/constants, proxy/SSL/network, batch/chunking, CLI, docs/CI/tests | Move googletrans to aiogoogletrans; aiogoogletrans: First commit |
| 122 | [StepicOrg/py-googletrans](https://github.com/StepicOrg/py-googletrans) | 0 | 2018-09-26 | 2018-09-26 | +1 / -50 (`edy`) | `v3-sync` | `requests` | gtoken/TKK fix | Add handling for when TKK is already rendered |
| 123 | [thanh109/py-googletrans-new](https://github.com/thanh109/py-googletrans-new) | 0 | 2018-09-22 | 2018-09-22 | +1 / -50 | `v3-sync` | `requests` | gtoken/TKK fix | Update gtoken.py |
| 124 | [Roadcrosser/py-googletrans](https://github.com/Roadcrosser/py-googletrans) | 1 | 2018-09-01 | 2018-09-01 | +2 / -50 | `v3-sync` | `requests` | gtoken/TKK fix, unicode/emoji fix | Fix token generation for text > 0x10000; Missed a var rename |
| 125 | [Andru1999/py-googletrans](https://github.com/Andru1999/py-googletrans) | 0 | 2018-08-25 | 2018-08-25 | +1 / -50 (`patch-1`) | `v3-sync` | `requests` | batch/chunking, error handling | Fix error with big message for translation. |
| 126 | [iamanam/py-googletrans](https://github.com/iamanam/py-googletrans) | 0 | 2018-05-24 | 2018-05-25 | +2 / -52 | `v3-sync` | `requests` | docs/CI/tests | improved readme and addeded a print command to check ch; removed console log |

---

## Category B: Synced-Only Forks (`pushed_at > created_at`, 0 Commits Ahead) — 42 Forks

These forks were updated after creation (e.g., synced with upstream `main`/`master` or branch metadata updated) but contain **0 unique commits ahead** of `ssut/py-googletrans:main`.

| # | Repository | Stars | Created | Last Push | Behind | Status |
|--:|------------|------:|---------|-----------|-------:|--------|
| 1 | [gentom/py-googletrans](https://github.com/gentom/py-googletrans) | 0 | 2017-11-29 | 2026-01-31 | -0 | `compare_err_0` |
| 2 | [jb-tech1999/py-googletrans](https://github.com/jb-tech1999/py-googletrans) | 0 | 2024-11-20 | 2025-12-05 | -0 | `identical` |
| 3 | [Muratcan36/py-googletrans](https://github.com/Muratcan36/py-googletrans) | 0 | 2025-04-20 | 2025-04-20 | -1 | `behind` |
| 4 | [JasonnnW3000/py-googletrans](https://github.com/JasonnnW3000/py-googletrans) | 0 | 2025-01-01 | 2025-01-01 | -0 | `compare_err_404` |
| 5 | [Siddhesh-Agarwal/pygoogletrans](https://github.com/Siddhesh-Agarwal/pygoogletrans) | 0 | 2024-05-05 | 2024-12-27 | -7 | `behind` |
| 6 | [keyog0/py-googletrans](https://github.com/keyog0/py-googletrans) | 1 | 2024-12-17 | 2024-12-17 | -7 | `behind` |
| 7 | [leftomelas/py-googletrans](https://github.com/leftomelas/py-googletrans) | 0 | 2023-07-20 | 2024-10-19 | -12 | `behind` |
| 8 | [kp-forks/py-googletrans](https://github.com/kp-forks/py-googletrans) | 0 | 2019-05-02 | 2024-10-18 | -12 | `behind` |
| 9 | [rsoorajs/py-googletrans](https://github.com/rsoorajs/py-googletrans) | 0 | 2021-02-11 | 2024-10-17 | -12 | `behind` |
| 10 | [mqt635/py-googletrans](https://github.com/mqt635/py-googletrans) | 0 | 2021-03-10 | 2024-08-29 | -13 | `behind` |
| 11 | [darinchau/py-googletrans](https://github.com/darinchau/py-googletrans) | 0 | 2024-06-09 | 2024-06-10 | -15 | `behind` |
| 12 | [Philip-Greyson/py-googletrans](https://github.com/Philip-Greyson/py-googletrans) | 0 | 2024-02-27 | 2024-02-27 | -15 | `behind` |
| 13 | [BettyeWill/py-googletrans](https://github.com/BettyeWill/py-googletrans) | 0 | 2023-09-10 | 2023-10-17 | -0 | `compare_err_404` |
| 14 | [ShanyAltenwerth/py-googletrans](https://github.com/ShanyAltenwerth/py-googletrans) | 0 | 2023-09-13 | 2023-10-01 | -0 | `compare_err_404` |
| 15 | [RashadTillman/py-googletrans](https://github.com/RashadTillman/py-googletrans) | 0 | 2023-08-12 | 2023-08-25 | -0 | `compare_err_404` |
| 16 | [LeifCormier/py-googletrans](https://github.com/LeifCormier/py-googletrans) | 0 | 2023-08-21 | 2023-08-24 | -0 | `compare_err_404` |
| 17 | [MagnusFerry/py-googletrans](https://github.com/MagnusFerry/py-googletrans) | 0 | 2023-07-28 | 2023-08-17 | -0 | `compare_err_404` |
| 18 | [SimeonAnderson/py-googletrans](https://github.com/SimeonAnderson/py-googletrans) | 0 | 2023-08-02 | 2023-08-08 | -0 | `compare_err_404` |
| 19 | [MittieRodriguez/py-googletrans](https://github.com/MittieRodriguez/py-googletrans) | 0 | 2023-08-08 | 2023-08-08 | -0 | `compare_err_404` |
| 20 | [webhacking/py-googletrans](https://github.com/webhacking/py-googletrans) | 0 | 2015-12-21 | 2023-04-03 | -0 | `compare_err_0` |
| 21 | [jk6521/py-googletrans](https://github.com/jk6521/py-googletrans) | 0 | 2022-05-20 | 2023-04-03 | -15 | `behind` |
| 22 | [bouxin/py-googletrans](https://github.com/bouxin/py-googletrans) | 0 | 2020-11-30 | 2023-02-16 | -15 | `behind` |
| 23 | [missemily22/py-googletrans](https://github.com/missemily22/py-googletrans) | 0 | 2022-10-09 | 2022-11-27 | -0 | `compare_err_404` |
| 24 | [mufeedali/py-googletrans](https://github.com/mufeedali/py-googletrans) | 0 | 2021-02-20 | 2021-08-25 | -16 | `behind` |
| 25 | [alainrouillon/py-googletrans](https://github.com/alainrouillon/py-googletrans) | 4 | 2020-11-13 | 2020-11-13 | -16 | `behind` |
| 26 | [bionicBUG/py-googletrans](https://github.com/bionicBUG/py-googletrans) | 0 | 2020-07-03 | 2020-07-03 | -34 | `behind` |
| 27 | [Shantanu35/py-googletrans](https://github.com/Shantanu35/py-googletrans) | 0 | 2019-09-15 | 2019-10-04 | -46 | `behind` |
| 28 | [luminousmen/py-googletrans](https://github.com/luminousmen/py-googletrans) | 0 | 2017-12-20 | 2018-12-26 | -0 | `compare_err_0` |
| 29 | [Paethon/py-googletrans](https://github.com/Paethon/py-googletrans) | 0 | 2018-06-11 | 2018-06-11 | -52 | `behind` |
| 30 | [jmolinski/py-googletrans](https://github.com/jmolinski/py-googletrans) | 0 | 2018-04-02 | 2018-04-02 | -54 | `behind` |
| 31 | [elysium31/aiogoogletrans](https://github.com/elysium31/aiogoogletrans) | 0 | 2018-02-12 | 2018-02-12 | -0 | `compare_err_0` |
| 32 | [ademz/py-googletrans](https://github.com/ademz/py-googletrans) | 0 | 2018-02-05 | 2018-02-05 | -0 | `compare_err_0` |
| 33 | [MSusik/py-googletrans](https://github.com/MSusik/py-googletrans) | 0 | 2017-12-29 | 2018-01-02 | -0 | `compare_err_0` |
| 34 | [cove9988/py-googletrans](https://github.com/cove9988/py-googletrans) | 0 | 2017-10-25 | 2017-10-25 | -0 | `compare_err_0` |
| 35 | [universeroc/py-googletrans](https://github.com/universeroc/py-googletrans) | 0 | 2017-10-23 | 2017-10-23 | -0 | `compare_err_0` |
| 36 | [AlvinZhu/py-googletrans](https://github.com/AlvinZhu/py-googletrans) | 0 | 2017-04-05 | 2017-10-07 | -0 | `compare_err_0` |
| 37 | [blvming/py-googletrans](https://github.com/blvming/py-googletrans) | 0 | 2017-09-24 | 2017-09-24 | -0 | `compare_err_0` |
| 38 | [kaxap/py-googletrans](https://github.com/kaxap/py-googletrans) | 1 | 2017-08-16 | 2017-08-16 | -0 | `compare_err_0` |
| 39 | [jfblomgren/py-googletrans](https://github.com/jfblomgren/py-googletrans) | 0 | 2017-08-06 | 2017-08-09 | -0 | `compare_err_0` |
| 40 | [vuolter/py-googletrans](https://github.com/vuolter/py-googletrans) | 0 | 2017-06-01 | 2017-06-05 | -0 | `compare_err_0` |
| 41 | [AxelAir/py-googletrans](https://github.com/AxelAir/py-googletrans) | 0 | 2017-03-23 | 2017-03-23 | -0 | `compare_err_0` |
| 42 | [josemoralesp/py-googletrans](https://github.com/josemoralesp/py-googletrans) | 1 | 2015-07-16 | 2015-07-16 | -0 | `compare_err_0` |

---

## Nested Fork Hubs (92 Child Forks Across 20 Direct Forks)

| Direct Fork | Child Forks |
|-------------|------------:|
| [BoseCorp-Legacy/py-googletrans](https://github.com/BoseCorp-Legacy/py-googletrans) | 28 |
| [ShivangKakkar/googletrans](https://github.com/ShivangKakkar/googletrans) | 24 |
| [gaetan1903/py-googletrans](https://github.com/gaetan1903/py-googletrans) | 9 |
| [sandy1709/py-googletrans](https://github.com/sandy1709/py-googletrans) | 8 |
| [alainrouillon/py-googletrans](https://github.com/alainrouillon/py-googletrans) | 5 |
| [stephwag/py-googletrans](https://github.com/stephwag/py-googletrans) | 3 |
| [AbirHasan2005/py-googletrans](https://github.com/AbirHasan2005/py-googletrans) | 2 |
| [0mars/py-googletrans](https://github.com/0mars/py-googletrans) | 1 |
| [HellBoy-OP/py-googletrans](https://github.com/HellBoy-OP/py-googletrans) | 1 |
| [Insutanto/py-googletrans](https://github.com/Insutanto/py-googletrans) | 1 |
| [Shantanu35/py-googletrans](https://github.com/Shantanu35/py-googletrans) | 1 |
| [abedkhooli/trans](https://github.com/abedkhooli/trans) | 1 |
| [bllendev/py-googletrans](https://github.com/bllendev/py-googletrans) | 1 |
| [c-goosen/py-googletrans](https://github.com/c-goosen/py-googletrans) | 1 |
| [clinjie/py-googletrans](https://github.com/clinjie/py-googletrans) | 1 |
| [dalavanmanphonsy/py-googletrans](https://github.com/dalavanmanphonsy/py-googletrans) | 1 |
| [kaxap/py-googletrans](https://github.com/kaxap/py-googletrans) | 1 |
| [kreier/googletrans-curl](https://github.com/kreier/googletrans-curl) | 1 |
| [luminousmen/py-googletrans](https://github.com/luminousmen/py-googletrans) | 1 |
| [u91win/py-googletrans](https://github.com/u91win/py-googletrans) | 1 |

---

## Category C: Unmodified Forks (`pushed_at <= created_at`) — 531 Forks

These 531 forks were never pushed to after being forked from `ssut/py-googletrans`. Listed chronologically (newest first).

<details>
<summary>Expand full table of all 531 unmodified forks</summary>

| # | Repository | Stars | Created | Upstream Push Snapshot |
|--:|------------|------:|---------|------------------------|
| 1 | [thanhlongpz/py-googletrans](https://github.com/thanhlongpz/py-googletrans) | 0 | 2026-11-18 | 2026-08-08 |
| 2 | [luthfidhani/py-googletrans](https://github.com/luthfidhani/py-googletrans) | 0 | 2026-11-09 | 2026-08-08 |
| 3 | [trevormcclellan/py-googletrans](https://github.com/trevormcclellan/py-googletrans) | 0 | 2026-09-24 | 2026-08-08 |
| 4 | [JUNEBusiness/py-googletrans](https://github.com/JUNEBusiness/py-googletrans) | 0 | 2026-07-22 | 2026-05-19 |
| 5 | [FredGml/py-googletrans](https://github.com/FredGml/py-googletrans) | 0 | 2026-07-08 | 2026-05-19 |
| 6 | [amyrasanjna/py-googletrans](https://github.com/amyrasanjna/py-googletrans) | 0 | 2026-06-30 | 2026-05-19 |
| 7 | [mzwonz/colio](https://github.com/mzwonz/colio) | 0 | 2026-05-07 | 2025-04-25 |
| 8 | [ksnxp/colio](https://github.com/ksnxp/colio) | 0 | 2026-05-06 | 2025-04-25 |
| 9 | [lee8jh8/py-googletrans](https://github.com/lee8jh8/py-googletrans) | 0 | 2026-02-09 | 2025-04-25 |
| 10 | [tmxhub/py-googletrans](https://github.com/tmxhub/py-googletrans) | 0 | 2026-01-16 | 2025-04-25 |
| 11 | [Madleyym/py-googletrans](https://github.com/Madleyym/py-googletrans) | 0 | 2025-12-08 | 2025-04-25 |
| 12 | [vesjhw/py-googletrans](https://github.com/vesjhw/py-googletrans) | 0 | 2025-11-11 | 2025-04-25 |
| 13 | [vincentgong7/py-googletrans](https://github.com/vincentgong7/py-googletrans) | 0 | 2025-09-28 | 2025-04-25 |
| 14 | [tiomfree/py-googletrans](https://github.com/tiomfree/py-googletrans) | 0 | 2025-09-02 | 2025-04-25 |
| 15 | [wqsdcz/py-googletrans](https://github.com/wqsdcz/py-googletrans) | 0 | 2025-08-21 | 2025-04-25 |
| 16 | [LizzieLearns/py-googletrans](https://github.com/LizzieLearns/py-googletrans) | 0 | 2025-08-16 | 2025-04-25 |
| 17 | [nhh6ijgyuffu/py-googletrans](https://github.com/nhh6ijgyuffu/py-googletrans) | 0 | 2025-08-10 | 2025-04-25 |
| 18 | [sdrtg5256/py-googletrans](https://github.com/sdrtg5256/py-googletrans) | 0 | 2025-06-18 | 2025-04-25 |
| 19 | [Apakottur/py-googletrans](https://github.com/Apakottur/py-googletrans) | 1 | 2025-06-12 | 2025-04-25 |
| 20 | [foden303/py-googletrans](https://github.com/foden303/py-googletrans) | 0 | 2025-04-28 | 2025-04-25 |
| 21 | [mehediishere/py-googletrans](https://github.com/mehediishere/py-googletrans) | 0 | 2025-04-25 | 2025-04-25 |
| 22 | [duoluoluo/py-googletrans](https://github.com/duoluoluo/py-googletrans) | 0 | 2025-04-20 | 2025-03-05 |
| 23 | [sanyaade-teachings/py-googletrans](https://github.com/sanyaade-teachings/py-googletrans) | 0 | 2025-04-05 | 2025-03-05 |
| 24 | [hoathienvu8x/py-googletrans](https://github.com/hoathienvu8x/py-googletrans) | 0 | 2025-04-04 | 2025-03-05 |
| 25 | [elverlin/py-googletrans](https://github.com/elverlin/py-googletrans) | 0 | 2025-03-22 | 2025-03-05 |
| 26 | [RomySaputraSihananda/py-googletrans](https://github.com/RomySaputraSihananda/py-googletrans) | 0 | 2025-03-19 | 2025-03-05 |
| 27 | [allan-js/py-googletrans](https://github.com/allan-js/py-googletrans) | 0 | 2025-03-10 | 2025-03-05 |
| 28 | [YvanKOB/py-googletrans](https://github.com/YvanKOB/py-googletrans) | 0 | 2025-03-06 | 2025-03-05 |
| 29 | [231975/py-googletrans](https://github.com/231975/py-googletrans) | 0 | 2025-02-21 | 2025-01-03 |
| 30 | [Chenkeyi43/py-googletrans](https://github.com/Chenkeyi43/py-googletrans) | 0 | 2025-01-17 | 2025-01-03 |
| 31 | [Random-Ignore/py-googletrans](https://github.com/Random-Ignore/py-googletrans) | 0 | 2025-01-05 | 2025-01-03 |
| 32 | [Bhushankadam17/py-googletrans](https://github.com/Bhushankadam17/py-googletrans) | 0 | 2024-12-26 | 2024-12-13 |
| 33 | [panzheng2018/py-googletrans](https://github.com/panzheng2018/py-googletrans) | 0 | 2024-12-19 | 2024-12-13 |
| 34 | [Vinitrajputt/py-googletrans](https://github.com/Vinitrajputt/py-googletrans) | 0 | 2024-11-29 | 2024-11-23 |
| 35 | [asa358asa/py-googletrans](https://github.com/asa358asa/py-googletrans) | 0 | 2024-11-28 | 2024-11-23 |
| 36 | [luckmoshy/py-googletrans](https://github.com/luckmoshy/py-googletrans) | 0 | 2024-11-28 | 2024-11-23 |
| 37 | [ShowMeTheMoney2023/py-googletrans](https://github.com/ShowMeTheMoney2023/py-googletrans) | 0 | 2024-11-26 | 2024-11-23 |
| 38 | [PriyoRaven/py-googletrans](https://github.com/PriyoRaven/py-googletrans) | 0 | 2024-11-14 | 2024-11-12 |
| 39 | [AragornJIA/py-googletrans](https://github.com/AragornJIA/py-googletrans) | 0 | 2024-11-05 | 2024-10-16 |
| 40 | [jonbesga/py-googletrans](https://github.com/jonbesga/py-googletrans) | 0 | 2024-09-17 | 2024-08-27 |
| 41 | [ukohaemmanuel/py-googletrans](https://github.com/ukohaemmanuel/py-googletrans) | 0 | 2024-09-10 | 2024-08-27 |
| 42 | [HERIUN/py-googletrans](https://github.com/HERIUN/py-googletrans) | 0 | 2024-09-03 | 2024-08-27 |
| 43 | [Smrithishera/py-googletrans](https://github.com/Smrithishera/py-googletrans) | 0 | 2024-08-25 | 2024-05-18 |
| 44 | [maxtacu/py-googletrans](https://github.com/maxtacu/py-googletrans) | 0 | 2024-08-23 | 2024-05-18 |
| 45 | [ya-lobur/py-googletrans](https://github.com/ya-lobur/py-googletrans) | 0 | 2024-08-20 | 2024-05-18 |
| 46 | [KyushMaske/py-googletrans](https://github.com/KyushMaske/py-googletrans) | 0 | 2024-07-29 | 2024-05-18 |
| 47 | [hajrisalobaidi/py-googletrans](https://github.com/hajrisalobaidi/py-googletrans) | 0 | 2024-07-21 | 2024-05-18 |
| 48 | [dragonix-11/py-googletrans](https://github.com/dragonix-11/py-googletrans) | 1 | 2024-07-17 | 2024-05-18 |
| 49 | [GongDiXin/py-googletrans](https://github.com/GongDiXin/py-googletrans) | 0 | 2024-06-19 | 2024-05-18 |
| 50 | [Falke26/py-googletrans](https://github.com/Falke26/py-googletrans) | 0 | 2024-06-19 | 2024-05-18 |
| 51 | [khanhi2r/py-googletrans](https://github.com/khanhi2r/py-googletrans) | 0 | 2024-06-06 | 2024-05-18 |
| 52 | [wangshuniguang/py-googletrans](https://github.com/wangshuniguang/py-googletrans) | 0 | 2024-06-02 | 2024-05-18 |
| 53 | [austonricardo/py-googletrans](https://github.com/austonricardo/py-googletrans) | 0 | 2024-05-04 | 2024-02-18 |
| 54 | [alicetang0618/py-googletrans](https://github.com/alicetang0618/py-googletrans) | 0 | 2024-04-22 | 2024-02-18 |
| 55 | [marktwlight/py-googletrans](https://github.com/marktwlight/py-googletrans) | 0 | 2024-04-08 | 2024-02-18 |
| 56 | [bjclayton/py-googletrans](https://github.com/bjclayton/py-googletrans) | 0 | 2024-03-20 | 2024-02-18 |
| 57 | [CoderXHitler/py-googletrans](https://github.com/CoderXHitler/py-googletrans) | 0 | 2024-02-25 | 2024-02-18 |
| 58 | [nguyenduclongwin/py-googletrans](https://github.com/nguyenduclongwin/py-googletrans) | 0 | 2024-02-17 | 2023-10-04 |
| 59 | [lasotaagency/py-googletrans](https://github.com/lasotaagency/py-googletrans) | 0 | 2024-01-30 | 2023-10-04 |
| 60 | [ha4c3kr/py-googletrans](https://github.com/ha4c3kr/py-googletrans) | 0 | 2024-01-25 | 2023-10-04 |
| 61 | [szdree/py-googletrans](https://github.com/szdree/py-googletrans) | 0 | 2024-01-24 | 2023-10-04 |
| 62 | [jsk1808/py-googletrans](https://github.com/jsk1808/py-googletrans) | 0 | 2024-01-08 | 2023-10-04 |
| 63 | [newrain7803/py-googletrans](https://github.com/newrain7803/py-googletrans) | 0 | 2024-01-05 | 2023-10-04 |
| 64 | [bastibond/py-googletrans](https://github.com/bastibond/py-googletrans) | 0 | 2024-01-04 | 2023-10-04 |
| 65 | [chu8129/py-googletrans](https://github.com/chu8129/py-googletrans) | 0 | 2023-12-29 | 2023-10-04 |
| 66 | [iCodeIN/py-googletrans](https://github.com/iCodeIN/py-googletrans) | 0 | 2023-12-24 | 2023-10-04 |
| 67 | [ruibox001/py-googletrans](https://github.com/ruibox001/py-googletrans) | 0 | 2023-12-14 | 2023-10-04 |
| 68 | [vineetp6/py-googletrans](https://github.com/vineetp6/py-googletrans) | 1 | 2023-12-09 | 2023-10-04 |
| 69 | [haaba-hushmot/py-googletrans](https://github.com/haaba-hushmot/py-googletrans) | 0 | 2023-11-12 | 2023-10-04 |
| 70 | [guilhermesilveira/py-googletrans](https://github.com/guilhermesilveira/py-googletrans) | 0 | 2023-11-11 | 2023-10-04 |
| 71 | [RodrigoLeannon/py-googletrans](https://github.com/RodrigoLeannon/py-googletrans) | 0 | 2023-11-08 | 2023-10-04 |
| 72 | [chomyeong/py-googletrans](https://github.com/chomyeong/py-googletrans) | 0 | 2023-11-08 | 2023-10-04 |
| 73 | [AlveraLakin/py-googletrans](https://github.com/AlveraLakin/py-googletrans) | 0 | 2023-11-06 | 2023-10-04 |
| 74 | [OlinMurphy/py-googletrans](https://github.com/OlinMurphy/py-googletrans) | 0 | 2023-11-05 | 2023-10-04 |
| 75 | [RoxanneHansen/py-googletrans](https://github.com/RoxanneHansen/py-googletrans) | 0 | 2023-11-05 | 2023-10-04 |
| 76 | [WavaRyan/py-googletrans](https://github.com/WavaRyan/py-googletrans) | 0 | 2023-11-04 | 2023-10-04 |
| 77 | [mediabuff/py-googletrans](https://github.com/mediabuff/py-googletrans) | 0 | 2023-10-24 | 2023-10-04 |
| 78 | [ColinLuettgen/py-googletrans](https://github.com/ColinLuettgen/py-googletrans) | 0 | 2023-10-20 | 2023-10-04 |
| 79 | [DasiaGleason/py-googletrans](https://github.com/DasiaGleason/py-googletrans) | 0 | 2023-10-17 | 2023-10-04 |
| 80 | [bleach86/py-googletrans](https://github.com/bleach86/py-googletrans) | 0 | 2023-10-16 | 2023-10-04 |
| 81 | [DestanyWilderman/py-googletrans](https://github.com/DestanyWilderman/py-googletrans) | 0 | 2023-10-16 | 2023-10-04 |
| 82 | [HattieVonRueden/py-googletrans](https://github.com/HattieVonRueden/py-googletrans) | 0 | 2023-10-15 | 2023-10-04 |
| 83 | [mugishasam123/py-googletrans](https://github.com/mugishasam123/py-googletrans) | 0 | 2023-10-13 | 2023-10-04 |
| 84 | [justin2061/py-googletrans](https://github.com/justin2061/py-googletrans) | 0 | 2023-10-09 | 2023-10-04 |
| 85 | [SibylWalsh/py-googletrans](https://github.com/SibylWalsh/py-googletrans) | 0 | 2023-09-28 | 2023-06-25 |
| 86 | [EnriqueKuhlman/py-googletrans](https://github.com/EnriqueKuhlman/py-googletrans) | 0 | 2023-09-27 | 2023-06-25 |
| 87 | [NobleReichel/py-googletrans](https://github.com/NobleReichel/py-googletrans) | 0 | 2023-09-26 | 2023-06-25 |
| 88 | [MathildeJacobs/py-googletrans](https://github.com/MathildeJacobs/py-googletrans) | 0 | 2023-09-25 | 2023-06-25 |
| 89 | [RodLuettgen/py-googletrans](https://github.com/RodLuettgen/py-googletrans) | 0 | 2023-09-24 | 2023-06-25 |
| 90 | [ThelmaDickinson/py-googletrans](https://github.com/ThelmaDickinson/py-googletrans) | 0 | 2023-09-23 | 2023-06-25 |
| 91 | [EmmieHeidenreich/py-googletrans](https://github.com/EmmieHeidenreich/py-googletrans) | 0 | 2023-09-21 | 2023-06-25 |
| 92 | [JakaylaRussel/py-googletrans](https://github.com/JakaylaRussel/py-googletrans) | 0 | 2023-09-17 | 2023-06-25 |
| 93 | [AndersonKrajcik/py-googletrans](https://github.com/AndersonKrajcik/py-googletrans) | 0 | 2023-09-17 | 2023-06-25 |
| 94 | [wsl-cpu/py-googletrans](https://github.com/wsl-cpu/py-googletrans) | 0 | 2023-09-16 | 2023-06-25 |
| 95 | [JaidenConnelly/py-googletrans](https://github.com/JaidenConnelly/py-googletrans) | 0 | 2023-09-12 | 2023-06-25 |
| 96 | [MaggieKemmer/py-googletrans](https://github.com/MaggieKemmer/py-googletrans) | 0 | 2023-09-10 | 2023-06-25 |
| 97 | [NEIMAN-AI/py-googletrans](https://github.com/NEIMAN-AI/py-googletrans) | 0 | 2023-09-05 | 2023-06-25 |
| 98 | [EldoraJohnson/py-googletrans](https://github.com/EldoraJohnson/py-googletrans) | 0 | 2023-09-03 | 2023-06-25 |
| 99 | [CareyHintz/py-googletrans](https://github.com/CareyHintz/py-googletrans) | 0 | 2023-09-03 | 2023-06-25 |
| 100 | [SDarkMagic/py-googletrans](https://github.com/SDarkMagic/py-googletrans) | 0 | 2023-08-29 | 2023-06-25 |
| 101 | [DarienKrajcik/py-googletrans](https://github.com/DarienKrajcik/py-googletrans) | 0 | 2023-08-29 | 2023-06-25 |
| 102 | [LexusUllrich/py-googletrans](https://github.com/LexusUllrich/py-googletrans) | 0 | 2023-08-25 | 2023-06-25 |
| 103 | [VedaEbert/py-googletrans](https://github.com/VedaEbert/py-googletrans) | 0 | 2023-08-25 | 2023-06-25 |
| 104 | [MacyMann/py-googletrans](https://github.com/MacyMann/py-googletrans) | 0 | 2023-08-24 | 2023-06-25 |
| 105 | [EdwinNicolas/py-googletrans](https://github.com/EdwinNicolas/py-googletrans) | 0 | 2023-08-23 | 2023-06-25 |
| 106 | [EwellEmard/py-googletrans](https://github.com/EwellEmard/py-googletrans) | 0 | 2023-08-20 | 2023-06-25 |
| 107 | [PansyBernhard/py-googletrans](https://github.com/PansyBernhard/py-googletrans) | 0 | 2023-08-19 | 2023-06-25 |
| 108 | [TheHighBrid/py-googletrans](https://github.com/TheHighBrid/py-googletrans) | 0 | 2023-08-17 | 2023-06-25 |
| 109 | [KristianYundt/py-googletrans](https://github.com/KristianYundt/py-googletrans) | 0 | 2023-08-15 | 2023-06-25 |
| 110 | [WellingtonRenner/py-googletrans](https://github.com/WellingtonRenner/py-googletrans) | 0 | 2023-08-15 | 2023-06-25 |
| 111 | [CaterinaCollier/py-googletrans](https://github.com/CaterinaCollier/py-googletrans) | 0 | 2023-08-14 | 2023-06-25 |
| 112 | [liusongWtu/py-googletrans](https://github.com/liusongWtu/py-googletrans) | 0 | 2023-08-01 | 2023-06-25 |
| 113 | [kodalli/py-googletrans](https://github.com/kodalli/py-googletrans) | 0 | 2023-07-27 | 2023-06-25 |
| 114 | [junhe-S/py-googletrans](https://github.com/junhe-S/py-googletrans) | 0 | 2023-07-25 | 2023-06-25 |
| 115 | [TransLingua/py-googletrans](https://github.com/TransLingua/py-googletrans) | 0 | 2023-07-23 | 2023-06-25 |
| 116 | [vuthehuy1997/py-googletrans](https://github.com/vuthehuy1997/py-googletrans) | 0 | 2023-07-11 | 2023-06-25 |
| 117 | [rainberg/py-googletrans](https://github.com/rainberg/py-googletrans) | 0 | 2023-06-26 | 2023-06-25 |
| 118 | [ohrory218/py-googletrans](https://github.com/ohrory218/py-googletrans) | 0 | 2023-06-22 | 2023-05-02 |
| 119 | [yunho-c/py-googletrans](https://github.com/yunho-c/py-googletrans) | 0 | 2023-06-01 | 2023-05-02 |
| 120 | [lujianhb/py-googletrans](https://github.com/lujianhb/py-googletrans) | 0 | 2023-06-01 | 2023-05-02 |
| 121 | [evgenymozhaev/py-googletrans](https://github.com/evgenymozhaev/py-googletrans) | 0 | 2023-05-30 | 2023-05-02 |
| 122 | [KBDub/py-googletrans](https://github.com/KBDub/py-googletrans) | 0 | 2023-05-21 | 2023-05-02 |
| 123 | [yokwejuste/py-googletrans](https://github.com/yokwejuste/py-googletrans) | 0 | 2023-04-06 | 2023-01-16 |
| 124 | [shiy05/py-googletrans](https://github.com/shiy05/py-googletrans) | 0 | 2023-04-03 | 2023-01-16 |
| 125 | [EkberHasanov/py-googletrans](https://github.com/EkberHasanov/py-googletrans) | 1 | 2023-03-31 | 2023-01-16 |
| 126 | [KohaAloha/py-googletrans](https://github.com/KohaAloha/py-googletrans) | 0 | 2023-03-28 | 2023-01-16 |
| 127 | [skllskll/py-googletrans](https://github.com/skllskll/py-googletrans) | 0 | 2023-03-28 | 2023-01-16 |
| 128 | [huangxiaoer22/py-googletrans](https://github.com/huangxiaoer22/py-googletrans) | 0 | 2023-03-23 | 2023-01-16 |
| 129 | [seanpm2001/SSUT_Py-GoogleTrans](https://github.com/seanpm2001/SSUT_Py-GoogleTrans) | 1 | 2023-03-13 | 2023-01-16 |
| 130 | [AshuK8s/py-googletrans](https://github.com/AshuK8s/py-googletrans) | 0 | 2023-03-10 | 2023-01-16 |
| 131 | [ayselicora/py-googletrans](https://github.com/ayselicora/py-googletrans) | 0 | 2023-03-05 | 2023-01-16 |
| 132 | [Vinay-BA/py-googletrans](https://github.com/Vinay-BA/py-googletrans) | 0 | 2023-03-02 | 2023-01-16 |
| 133 | [aweone/py-googletrans](https://github.com/aweone/py-googletrans) | 0 | 2023-02-27 | 2023-01-16 |
| 134 | [narakai/py-googletrans](https://github.com/narakai/py-googletrans) | 0 | 2023-02-22 | 2023-01-16 |
| 135 | [jeluengasm/py-googletrans](https://github.com/jeluengasm/py-googletrans) | 0 | 2023-01-30 | 2023-01-16 |
| 136 | [AadityaXCode/py-googletrans](https://github.com/AadityaXCode/py-googletrans) | 0 | 2023-01-29 | 2023-01-16 |
| 137 | [sushipan/py-googletrans](https://github.com/sushipan/py-googletrans) | 0 | 2023-01-27 | 2023-01-16 |
| 138 | [longshen931/py-googletrans](https://github.com/longshen931/py-googletrans) | 0 | 2023-01-21 | 2023-01-16 |
| 139 | [Shuangcheng-Ni/py-googletrans](https://github.com/Shuangcheng-Ni/py-googletrans) | 0 | 2022-12-29 | 2022-05-30 |
| 140 | [wangminrui2022/py-googletrans](https://github.com/wangminrui2022/py-googletrans) | 0 | 2022-12-24 | 2022-05-30 |
| 141 | [PinkDiamond1/py-googletrans](https://github.com/PinkDiamond1/py-googletrans) | 0 | 2022-12-16 | 2022-05-30 |
| 142 | [raymondSeger/py-googletrans](https://github.com/raymondSeger/py-googletrans) | 0 | 2022-12-11 | 2022-05-30 |
| 143 | [leos-code/py-googletrans](https://github.com/leos-code/py-googletrans) | 0 | 2022-12-08 | 2022-05-30 |
| 144 | [zhichaoxu-shufe/py-googletrans](https://github.com/zhichaoxu-shufe/py-googletrans) | 0 | 2022-11-14 | 2022-05-30 |
| 145 | [saadbinmanjur/py-googletrans](https://github.com/saadbinmanjur/py-googletrans) | 0 | 2022-10-29 | 2022-05-30 |
| 146 | [Qin-VAITL-Process/L-engine-py-googletrans](https://github.com/Qin-VAITL-Process/L-engine-py-googletrans) | 0 | 2022-10-21 | 2022-05-30 |
| 147 | [parthokr/py-googletrans](https://github.com/parthokr/py-googletrans) | 0 | 2022-09-03 | 2022-05-30 |
| 148 | [denfrost/py-googletrans](https://github.com/denfrost/py-googletrans) | 0 | 2022-08-30 | 2022-05-30 |
| 149 | [Python-Repository-Hub/py-googletrans](https://github.com/Python-Repository-Hub/py-googletrans) | 0 | 2022-08-21 | 2022-05-30 |
| 150 | [KunPpBu/py-googletrans](https://github.com/KunPpBu/py-googletrans) | 0 | 2022-08-17 | 2022-05-30 |
| 151 | [tamsir88/py-googletrans](https://github.com/tamsir88/py-googletrans) | 0 | 2022-08-07 | 2022-05-30 |
| 152 | [ffreemt/aiogoogletrans](https://github.com/ffreemt/aiogoogletrans) | 0 | 2022-08-01 | 2022-06-29 |
| 153 | [0x0all/py-googletrans](https://github.com/0x0all/py-googletrans) | 0 | 2022-07-27 | 2022-05-30 |
| 154 | [hk199722/py-googletrans](https://github.com/hk199722/py-googletrans) | 0 | 2022-07-26 | 2022-05-30 |
| 155 | [lyndon1115/py-googletrans](https://github.com/lyndon1115/py-googletrans) | 0 | 2022-07-25 | 2022-05-30 |
| 156 | [Manu87DS/py-googletrans](https://github.com/Manu87DS/py-googletrans) | 0 | 2022-07-24 | 2022-05-30 |
| 157 | [limyfeel/py-googletrans](https://github.com/limyfeel/py-googletrans) | 0 | 2022-07-13 | 2022-05-30 |
| 158 | [nallagondu/py-googletrans](https://github.com/nallagondu/py-googletrans) | 0 | 2022-07-12 | 2022-05-30 |
| 159 | [xAbhish3k/py-googletrans](https://github.com/xAbhish3k/py-googletrans) | 0 | 2022-07-07 | 2022-05-30 |
| 160 | [Sree-cryto/py-googletrans](https://github.com/Sree-cryto/py-googletrans) | 0 | 2022-07-03 | 2022-05-30 |
| 161 | [LovesportsMcDull/py-googletrans](https://github.com/LovesportsMcDull/py-googletrans) | 0 | 2022-06-30 | 2022-05-30 |
| 162 | [chln/py-googletrans](https://github.com/chln/py-googletrans) | 0 | 2022-06-28 | 2022-05-30 |
| 163 | [Huposun/py-googletrans](https://github.com/Huposun/py-googletrans) | 0 | 2022-06-22 | 2022-05-30 |
| 164 | [eleksbai/py-googletrans](https://github.com/eleksbai/py-googletrans) | 0 | 2022-06-17 | 2022-05-30 |
| 165 | [ryananan/py-googletrans](https://github.com/ryananan/py-googletrans) | 0 | 2022-06-14 | 2022-05-30 |
| 166 | [Alvin-Nahabwe/py-googletrans](https://github.com/Alvin-Nahabwe/py-googletrans) | 0 | 2022-06-08 | 2022-05-30 |
| 167 | [xxoopl/py-googletrans](https://github.com/xxoopl/py-googletrans) | 0 | 2022-06-07 | 2022-05-30 |
| 168 | [sanjib-sonowal/walx-googletrans](https://github.com/sanjib-sonowal/walx-googletrans) | 0 | 2022-05-14 | 2022-03-12 |
| 169 | [fanza1/py-googletrans](https://github.com/fanza1/py-googletrans) | 0 | 2022-05-12 | 2022-03-12 |
| 170 | [vsundramurthy-1/py-googletrans](https://github.com/vsundramurthy-1/py-googletrans) | 0 | 2022-05-09 | 2022-03-12 |
| 171 | [5l1v3r1/py-googletrans](https://github.com/5l1v3r1/py-googletrans) | 0 | 2022-05-01 | 2022-03-12 |
| 172 | [stannam/py-googletrans](https://github.com/stannam/py-googletrans) | 0 | 2022-04-27 | 2022-03-12 |
| 173 | [raogj/py-googletrans](https://github.com/raogj/py-googletrans) | 0 | 2022-04-19 | 2022-03-12 |
| 174 | [123xuwenhao/py-googletrans](https://github.com/123xuwenhao/py-googletrans) | 0 | 2022-04-17 | 2022-03-12 |
| 175 | [infomsd/py-googletrans](https://github.com/infomsd/py-googletrans) | 0 | 2022-04-01 | 2022-03-12 |
| 176 | [kzvr/py-googletrans](https://github.com/kzvr/py-googletrans) | 0 | 2022-03-31 | 2022-03-12 |
| 177 | [hazho/py-googletrans](https://github.com/hazho/py-googletrans) | 0 | 2022-03-01 | 2021-12-18 |
| 178 | [tortuecucu/sna-googletrans](https://github.com/tortuecucu/sna-googletrans) | 0 | 2022-02-25 | 2021-12-18 |
| 179 | [FridaySoftware/py-googletrans](https://github.com/FridaySoftware/py-googletrans) | 0 | 2022-02-19 | 2021-12-18 |
| 180 | [shangdibufashi/py-googletrans](https://github.com/shangdibufashi/py-googletrans) | 0 | 2022-02-18 | 2021-12-18 |
| 181 | [sknhelp/py-googletrans](https://github.com/sknhelp/py-googletrans) | 0 | 2022-02-13 | 2021-12-18 |
| 182 | [cayolblake/py-googletrans](https://github.com/cayolblake/py-googletrans) | 0 | 2022-02-11 | 2021-12-18 |
| 183 | [pratheeshrussell1992/py-googletrans](https://github.com/pratheeshrussell1992/py-googletrans) | 0 | 2022-01-17 | 2021-12-18 |
| 184 | [Jaehyoring/py-googletrans](https://github.com/Jaehyoring/py-googletrans) | 0 | 2022-01-16 | 2021-12-18 |
| 185 | [jackhenry/py-googletrans](https://github.com/jackhenry/py-googletrans) | 0 | 2022-01-12 | 2021-12-18 |
| 186 | [Justin4Tes/py-googletrans](https://github.com/Justin4Tes/py-googletrans) | 0 | 2022-01-11 | 2021-12-18 |
| 187 | [vwvvw/py-googletrans](https://github.com/vwvvw/py-googletrans) | 0 | 2022-01-05 | 2021-12-18 |
| 188 | [domcharrier/py-googletrans](https://github.com/domcharrier/py-googletrans) | 1 | 2021-12-24 | 2021-12-18 |
| 189 | [zhangzhiyang-2020/py-googletrans](https://github.com/zhangzhiyang-2020/py-googletrans) | 0 | 2021-12-19 | 2021-12-18 |
| 190 | [totallynotadi/py-googletrans](https://github.com/totallynotadi/py-googletrans) | 0 | 2021-11-28 | 2021-10-12 |
| 191 | [haizibinbin/py-googletrans](https://github.com/haizibinbin/py-googletrans) | 0 | 2021-11-23 | 2021-10-12 |
| 192 | [aakashvaid/py-googletrans](https://github.com/aakashvaid/py-googletrans) | 0 | 2021-11-20 | 2021-10-12 |
| 193 | [aliffirdi/py-googletrans](https://github.com/aliffirdi/py-googletrans) | 0 | 2021-11-19 | 2021-10-12 |
| 194 | [Mintalix/py-googletrans](https://github.com/Mintalix/py-googletrans) | 0 | 2021-11-15 | 2021-10-12 |
| 195 | [alexpiezo/py-googletrans](https://github.com/alexpiezo/py-googletrans) | 0 | 2021-11-14 | 2021-10-12 |
| 196 | [awsassets/py-googletrans](https://github.com/awsassets/py-googletrans) | 0 | 2021-11-05 | 2021-10-12 |
| 197 | [CrackerCat/py-googletrans](https://github.com/CrackerCat/py-googletrans) | 0 | 2021-11-05 | 2021-10-12 |
| 198 | [pboudoin/py-googletrans](https://github.com/pboudoin/py-googletrans) | 0 | 2021-11-04 | 2021-10-12 |
| 199 | [sunshinewlz01/py-googletrans](https://github.com/sunshinewlz01/py-googletrans) | 1 | 2021-10-27 | 2021-10-12 |
| 200 | [ruiqurm/py-googletrans](https://github.com/ruiqurm/py-googletrans) | 0 | 2021-10-24 | 2021-10-12 |
| 201 | [wentaozone/py-googletrans](https://github.com/wentaozone/py-googletrans) | 0 | 2021-10-22 | 2021-10-12 |
| 202 | [mjstamper/py-googletrans](https://github.com/mjstamper/py-googletrans) | 0 | 2021-10-21 | 2021-10-12 |
| 203 | [yantoumu/py-googletrans](https://github.com/yantoumu/py-googletrans) | 0 | 2021-10-21 | 2021-10-12 |
| 204 | [htunhtun-lin/py-googletrans](https://github.com/htunhtun-lin/py-googletrans) | 0 | 2021-10-18 | 2021-10-12 |
| 205 | [alexdali/py-googletrans](https://github.com/alexdali/py-googletrans) | 0 | 2021-10-12 | 2021-09-04 |
| 206 | [yingzwang/py-googletrans](https://github.com/yingzwang/py-googletrans) | 0 | 2021-10-08 | 2021-09-04 |
| 207 | [AI-App/Py-GoogleTrans](https://github.com/AI-App/Py-GoogleTrans) | 0 | 2021-10-05 | 2021-09-04 |
| 208 | [phongtnit/py-googletrans](https://github.com/phongtnit/py-googletrans) | 0 | 2021-09-24 | 2021-09-04 |
| 209 | [Hallykola/py-googletrans](https://github.com/Hallykola/py-googletrans) | 0 | 2021-09-16 | 2021-09-04 |
| 210 | [dev-willcode/py-googletrans](https://github.com/dev-willcode/py-googletrans) | 0 | 2021-09-14 | 2021-09-04 |
| 211 | [jungwonjang/py-googletrans](https://github.com/jungwonjang/py-googletrans) | 0 | 2021-09-03 | 2021-07-26 |
| 212 | [MrJianLiang/py-googletrans](https://github.com/MrJianLiang/py-googletrans) | 0 | 2021-09-02 | 2021-07-26 |
| 213 | [heathenry/py-googletrans](https://github.com/heathenry/py-googletrans) | 0 | 2021-09-01 | 2021-07-26 |
| 214 | [yousongsun/py-googletrans](https://github.com/yousongsun/py-googletrans) | 0 | 2021-08-25 | 2021-07-26 |
| 215 | [trangthnguyen/py-googletrans](https://github.com/trangthnguyen/py-googletrans) | 0 | 2021-08-20 | 2021-07-26 |
| 216 | [crsegerie/py-googletrans](https://github.com/crsegerie/py-googletrans) | 0 | 2021-08-08 | 2021-07-26 |
| 217 | [hongyi-zhao/py-googletrans](https://github.com/hongyi-zhao/py-googletrans) | 0 | 2021-07-26 | 2021-07-13 |
| 218 | [Zishaanuddin/py-googletrans](https://github.com/Zishaanuddin/py-googletrans) | 0 | 2021-07-24 | 2021-07-13 |
| 219 | [ht38nhatphan/py-googletrans](https://github.com/ht38nhatphan/py-googletrans) | 0 | 2021-07-11 | 2021-05-18 |
| 220 | [un33k/py-googletrans](https://github.com/un33k/py-googletrans) | 0 | 2021-07-07 | 2021-05-18 |
| 221 | [tjudoubi/py-googletrans](https://github.com/tjudoubi/py-googletrans) | 0 | 2021-06-30 | 2021-05-18 |
| 222 | [ryzensp/py-googletrans](https://github.com/ryzensp/py-googletrans) | 0 | 2021-06-29 | 2021-05-18 |
| 223 | [CoCongV/py-googletrans](https://github.com/CoCongV/py-googletrans) | 0 | 2021-06-29 | 2021-05-18 |
| 224 | [huochequan/py-googletrans](https://github.com/huochequan/py-googletrans) | 0 | 2021-06-26 | 2021-05-18 |
| 225 | [windern/py-googletrans](https://github.com/windern/py-googletrans) | 0 | 2021-06-22 | 2021-05-18 |
| 226 | [sue602/py-googletrans](https://github.com/sue602/py-googletrans) | 0 | 2021-06-17 | 2021-05-18 |
| 227 | [geogubd/py-googletrans](https://github.com/geogubd/py-googletrans) | 0 | 2021-06-09 | 2021-05-18 |
| 228 | [cjh0613/py-googletrans](https://github.com/cjh0613/py-googletrans) | 0 | 2021-05-20 | 2021-05-18 |
| 229 | [liuyun201990/py-googletrans](https://github.com/liuyun201990/py-googletrans) | 0 | 2021-05-19 | 2021-05-18 |
| 230 | [alanpeng/py-googletrans](https://github.com/alanpeng/py-googletrans) | 0 | 2021-05-02 | 2021-03-11 |
| 231 | [Appleyc/py-googletrans](https://github.com/Appleyc/py-googletrans) | 0 | 2021-04-29 | 2021-03-11 |
| 232 | [jasondraether/py-googletrans](https://github.com/jasondraether/py-googletrans) | 0 | 2021-04-17 | 2021-03-11 |
| 233 | [xkungfu/py-googletrans](https://github.com/xkungfu/py-googletrans) | 0 | 2021-04-15 | 2021-03-11 |
| 234 | [waydelau/py-googletrans](https://github.com/waydelau/py-googletrans) | 0 | 2021-04-14 | 2021-03-11 |
| 235 | [med933/py-googletrans](https://github.com/med933/py-googletrans) | 0 | 2021-04-01 | 2021-03-11 |
| 236 | [ASOdesk/py-googletrans](https://github.com/ASOdesk/py-googletrans) | 0 | 2021-03-15 | 2021-03-11 |
| 237 | [casualuser/py-googletrans](https://github.com/casualuser/py-googletrans) | 0 | 2021-03-15 | 2021-03-11 |
| 238 | [shinyfe74/py-googletrans](https://github.com/shinyfe74/py-googletrans) | 0 | 2021-03-15 | 2021-03-11 |
| 239 | [dearsource/py-googletrans](https://github.com/dearsource/py-googletrans) | 0 | 2021-03-09 | 2021-02-20 |
| 240 | [Qoboty/py-googletrans](https://github.com/Qoboty/py-googletrans) | 0 | 2021-03-04 | 2021-02-20 |
| 241 | [jonah222/py-googletrans](https://github.com/jonah222/py-googletrans) | 0 | 2021-02-25 | 2021-02-20 |
| 242 | [khetpal1/py-googletrans](https://github.com/khetpal1/py-googletrans) | 0 | 2021-01-21 | 2020-12-09 |
| 243 | [saintsim/py-googletrans](https://github.com/saintsim/py-googletrans) | 0 | 2021-01-05 | 2020-12-09 |
| 244 | [test-orgn/py-googletrans](https://github.com/test-orgn/py-googletrans) | 0 | 2020-12-29 | 2020-12-09 |
| 245 | [codkui/py-googletrans](https://github.com/codkui/py-googletrans) | 0 | 2020-12-28 | 2020-12-09 |
| 246 | [recepozbey/py-googletrans](https://github.com/recepozbey/py-googletrans) | 0 | 2020-12-25 | 2020-12-09 |
| 247 | [persianbadboy/py-googletrans](https://github.com/persianbadboy/py-googletrans) | 0 | 2020-12-24 | 2020-12-09 |
| 248 | [xiezhuangping/py-googletrans](https://github.com/xiezhuangping/py-googletrans) | 0 | 2020-12-24 | 2020-12-09 |
| 249 | [dfp521/py-googletrans](https://github.com/dfp521/py-googletrans) | 1 | 2020-12-15 | 2020-12-09 |
| 250 | [cvrobot/py-googletrans](https://github.com/cvrobot/py-googletrans) | 0 | 2020-12-02 | 2020-11-13 |
| 251 | [chabo12345/py-googletrans](https://github.com/chabo12345/py-googletrans) | 0 | 2020-11-28 | 2020-11-13 |
| 252 | [hyeonukbhin/py-googletrans](https://github.com/hyeonukbhin/py-googletrans) | 0 | 2020-11-23 | 2020-11-13 |
| 253 | [joe12801/py-googletrans](https://github.com/joe12801/py-googletrans) | 0 | 2020-11-15 | 2020-11-13 |
| 254 | [chenguandong/py-googletrans](https://github.com/chenguandong/py-googletrans) | 0 | 2020-11-07 | 2020-10-02 |
| 255 | [sevenc-nanashi/aiogoogletrans](https://github.com/sevenc-nanashi/aiogoogletrans) | 0 | 2020-11-06 | 2018-12-09 |
| 256 | [ArseniySky/py-googletrans](https://github.com/ArseniySky/py-googletrans) | 0 | 2020-11-05 | 2020-10-02 |
| 257 | [lx-dataspider/py-googletrans](https://github.com/lx-dataspider/py-googletrans) | 0 | 2020-10-30 | 2020-10-02 |
| 258 | [NKoenig06/py-googletrans](https://github.com/NKoenig06/py-googletrans) | 0 | 2020-10-28 | 2020-10-02 |
| 259 | [amehrez/py-googletrans](https://github.com/amehrez/py-googletrans) | 0 | 2020-10-26 | 2020-10-02 |
| 260 | [houxianxin/py-googletrans](https://github.com/houxianxin/py-googletrans) | 0 | 2020-10-15 | 2020-10-02 |
| 261 | [kqtqk93/py-googletrans](https://github.com/kqtqk93/py-googletrans) | 0 | 2020-10-04 | 2020-10-02 |
| 262 | [ShawnXiao105/py-googletrans](https://github.com/ShawnXiao105/py-googletrans) | 0 | 2020-10-04 | 2020-10-02 |
| 263 | [clickinfinite/py-googletrans](https://github.com/clickinfinite/py-googletrans) | 0 | 2020-09-29 | 2020-09-15 |
| 264 | [qiguangyang/py-googletrans](https://github.com/qiguangyang/py-googletrans) | 0 | 2020-09-27 | 2020-09-15 |
| 265 | [SMS0/py-googletrans](https://github.com/SMS0/py-googletrans) | 0 | 2020-09-21 | 2020-09-15 |
| 266 | [heyun666/py-googletrans](https://github.com/heyun666/py-googletrans) | 0 | 2020-09-18 | 2020-09-15 |
| 267 | [alex-pro27/py-googletrans](https://github.com/alex-pro27/py-googletrans) | 0 | 2020-09-18 | 2020-09-15 |
| 268 | [kqtqk88/py-googletrans](https://github.com/kqtqk88/py-googletrans) | 0 | 2020-09-18 | 2020-09-15 |
| 269 | [janlycn/py-googletrans](https://github.com/janlycn/py-googletrans) | 0 | 2020-09-17 | 2020-09-15 |
| 270 | [kratos1105/py-googletrans](https://github.com/kratos1105/py-googletrans) | 0 | 2020-09-15 | 2020-09-11 |
| 271 | [KonstantinKlepikov/py-googletrans](https://github.com/KonstantinKlepikov/py-googletrans) | 1 | 2020-09-13 | 2020-09-11 |
| 272 | [kevin-catlikepuma/py-googletrans](https://github.com/kevin-catlikepuma/py-googletrans) | 0 | 2020-09-09 | 2020-09-08 |
| 273 | [splenddd/py-googletrans](https://github.com/splenddd/py-googletrans) | 0 | 2020-08-27 | 2020-07-29 |
| 274 | [jjones-jr/py-googletrans](https://github.com/jjones-jr/py-googletrans) | 0 | 2020-08-27 | 2020-07-29 |
| 275 | [RaphaelCFrajuca/py-googletrans](https://github.com/RaphaelCFrajuca/py-googletrans) | 0 | 2020-08-23 | 2020-07-29 |
| 276 | [shan3333/py-googletrans](https://github.com/shan3333/py-googletrans) | 0 | 2020-08-18 | 2020-07-29 |
| 277 | [0xhanh/py-googletrans](https://github.com/0xhanh/py-googletrans) | 0 | 2020-08-16 | 2020-07-29 |
| 278 | [Dao258/py-googletrans](https://github.com/Dao258/py-googletrans) | 0 | 2020-08-15 | 2020-07-29 |
| 279 | [movinglinguini/py-googletrans](https://github.com/movinglinguini/py-googletrans) | 0 | 2020-08-15 | 2020-07-29 |
| 280 | [sumitkhamar22/py-googletrans](https://github.com/sumitkhamar22/py-googletrans) | 0 | 2020-08-13 | 2020-07-29 |
| 281 | [openaitools/py-googletrans](https://github.com/openaitools/py-googletrans) | 0 | 2020-08-11 | 2020-07-29 |
| 282 | [tashengjinsheng/py-googletrans](https://github.com/tashengjinsheng/py-googletrans) | 0 | 2020-08-04 | 2020-07-29 |
| 283 | [trashmover/py-googletrans](https://github.com/trashmover/py-googletrans) | 0 | 2020-07-28 | 2020-07-28 |
| 284 | [zgornel/py-googletrans](https://github.com/zgornel/py-googletrans) | 0 | 2020-07-28 | 2020-07-28 |
| 285 | [gituban/py-googletrans](https://github.com/gituban/py-googletrans) | 0 | 2020-07-25 | 2020-07-24 |
| 286 | [YIZHE12/py-googletrans](https://github.com/YIZHE12/py-googletrans) | 0 | 2020-07-20 | 2020-07-11 |
| 287 | [ming123jew/py-googletrans](https://github.com/ming123jew/py-googletrans) | 0 | 2020-07-17 | 2020-07-11 |
| 288 | [JokeCorleone/py-googletrans](https://github.com/JokeCorleone/py-googletrans) | 0 | 2020-07-12 | 2020-07-11 |
| 289 | [anmolshres/py-googletrans](https://github.com/anmolshres/py-googletrans) | 0 | 2020-07-09 | 2020-07-08 |
| 290 | [Alex-Woo/py-googletrans](https://github.com/Alex-Woo/py-googletrans) | 0 | 2020-07-09 | 2020-07-08 |
| 291 | [gotid/py-googletrans](https://github.com/gotid/py-googletrans) | 0 | 2020-06-29 | 2020-06-27 |
| 292 | [gwsetra/py-googletrans](https://github.com/gwsetra/py-googletrans) | 0 | 2020-06-27 | 2020-06-27 |
| 293 | [chiaminchuang/py-googletrans](https://github.com/chiaminchuang/py-googletrans) | 0 | 2020-06-21 | 2020-06-14 |
| 294 | [kbugstar/py-googletrans](https://github.com/kbugstar/py-googletrans) | 0 | 2020-06-14 | 2020-06-11 |
| 295 | [dunn5/py-googletrans](https://github.com/dunn5/py-googletrans) | 0 | 2020-06-09 | 2020-06-09 |
| 296 | [corey886/py-googletrans](https://github.com/corey886/py-googletrans) | 0 | 2020-06-01 | 2020-05-18 |
| 297 | [Oscarjia/py-googletrans](https://github.com/Oscarjia/py-googletrans) | 0 | 2020-05-29 | 2020-05-18 |
| 298 | [wangjiahong/py-googletrans](https://github.com/wangjiahong/py-googletrans) | 0 | 2020-05-21 | 2020-05-18 |
| 299 | [dhlee347/py-googletrans](https://github.com/dhlee347/py-googletrans) | 0 | 2020-05-19 | 2020-05-18 |
| 300 | [msgpo/py-googletrans](https://github.com/msgpo/py-googletrans) | 0 | 2020-05-18 | 2020-05-10 |
| 301 | [SAGIRI-kawaii/py-googletrans](https://github.com/SAGIRI-kawaii/py-googletrans) | 0 | 2020-05-14 | 2020-05-10 |
| 302 | [ixna/py-googletrans](https://github.com/ixna/py-googletrans) | 0 | 2020-05-11 | 2020-05-10 |
| 303 | [gentlegant/py-googletrans](https://github.com/gentlegant/py-googletrans) | 0 | 2020-05-08 | 2020-05-04 |
| 304 | [Iskyco/py-googletrans](https://github.com/Iskyco/py-googletrans) | 0 | 2020-04-25 | 2020-04-06 |
| 305 | [HJ23/py-googletrans](https://github.com/HJ23/py-googletrans) | 0 | 2020-04-20 | 2020-04-06 |
| 306 | [iqbalnafeez/py-googletrans](https://github.com/iqbalnafeez/py-googletrans) | 0 | 2020-04-17 | 2020-04-06 |
| 307 | [Calvitix/py-googletrans](https://github.com/Calvitix/py-googletrans) | 0 | 2020-04-16 | 2020-04-06 |
| 308 | [bihicheng/py-googletrans](https://github.com/bihicheng/py-googletrans) | 0 | 2020-04-16 | 2020-04-06 |
| 309 | [ufoq/py-googletrans](https://github.com/ufoq/py-googletrans) | 0 | 2020-04-15 | 2020-04-06 |
| 310 | [xdash/py-googletrans](https://github.com/xdash/py-googletrans) | 1 | 2020-04-13 | 2020-04-06 |
| 311 | [farxial-forks-collection/py-googletrans](https://github.com/farxial-forks-collection/py-googletrans) | 0 | 2020-04-10 | 2020-04-06 |
| 312 | [mjohh/py-googletrans](https://github.com/mjohh/py-googletrans) | 0 | 2020-04-06 | 2020-02-08 |
| 313 | [gitgrupoift/py-googletrans](https://github.com/gitgrupoift/py-googletrans) | 0 | 2020-03-16 | 2020-02-08 |
| 314 | [redstorm82/py-googletrans](https://github.com/redstorm82/py-googletrans) | 0 | 2020-03-14 | 2020-02-08 |
| 315 | [bloodpet/py-googletrans](https://github.com/bloodpet/py-googletrans) | 0 | 2020-03-13 | 2020-02-08 |
| 316 | [gsolohy/py-googletrans](https://github.com/gsolohy/py-googletrans) | 0 | 2020-03-11 | 2020-02-08 |
| 317 | [UncleEngineer/py-googletrans](https://github.com/UncleEngineer/py-googletrans) | 2 | 2020-03-06 | 2020-02-08 |
| 318 | [Leen2019/py-googletrans](https://github.com/Leen2019/py-googletrans) | 0 | 2020-03-05 | 2020-02-08 |
| 319 | [poiuyddd/py-googletrans](https://github.com/poiuyddd/py-googletrans) | 0 | 2020-03-03 | 2020-02-08 |
| 320 | [GFSDevOpsRay/py-googletrans](https://github.com/GFSDevOpsRay/py-googletrans) | 0 | 2020-02-25 | 2020-02-08 |
| 321 | [yusoffab/py-googletrans](https://github.com/yusoffab/py-googletrans) | 0 | 2020-02-07 | 2020-02-06 |
| 322 | [phisith/py-googletrans-1](https://github.com/phisith/py-googletrans-1) | 0 | 2020-02-06 | 2020-02-06 |
| 323 | [Jokertion/py-googletrans](https://github.com/Jokertion/py-googletrans) | 0 | 2020-02-05 | 2020-01-10 |
| 324 | [chuangzhanji/py-googletrans](https://github.com/chuangzhanji/py-googletrans) | 0 | 2020-01-31 | 2020-01-10 |
| 325 | [linhuaiyi/py-googletrans](https://github.com/linhuaiyi/py-googletrans) | 0 | 2020-01-20 | 2020-01-10 |
| 326 | [zhaotianhang/py-googletrans](https://github.com/zhaotianhang/py-googletrans) | 0 | 2020-01-17 | 2020-01-10 |
| 327 | [pradeep5267/py-googletrans](https://github.com/pradeep5267/py-googletrans) | 0 | 2020-01-15 | 2020-01-10 |
| 328 | [gentlemanwang/py-googletrans](https://github.com/gentlemanwang/py-googletrans) | 0 | 2020-01-13 | 2020-01-10 |
| 329 | [j-usti-n/py-googletrans](https://github.com/j-usti-n/py-googletrans) | 0 | 2020-01-12 | 2020-01-10 |
| 330 | [ProgrammingMuffin/py-googletrans](https://github.com/ProgrammingMuffin/py-googletrans) | 0 | 2020-01-08 | 2019-11-13 |
| 331 | [liruixuan-xidian/py-googletrans](https://github.com/liruixuan-xidian/py-googletrans) | 0 | 2020-01-07 | 2019-11-13 |
| 332 | [amlogic-storage/py-googletrans](https://github.com/amlogic-storage/py-googletrans) | 0 | 2020-01-07 | 2019-11-13 |
| 333 | [darksheng/py-googletrans](https://github.com/darksheng/py-googletrans) | 0 | 2020-01-07 | 2019-11-13 |
| 334 | [jackson-forks/py-googletransx](https://github.com/jackson-forks/py-googletransx) | 0 | 2020-01-02 | 2019-11-24 |
| 335 | [TheoOliveira/py-googletrans](https://github.com/TheoOliveira/py-googletrans) | 1 | 2019-12-29 | 2019-11-13 |
| 336 | [Bruise-Lee/py-googletrans](https://github.com/Bruise-Lee/py-googletrans) | 0 | 2019-12-18 | 2019-11-13 |
| 337 | [qiaofeiw/py-googletrans](https://github.com/qiaofeiw/py-googletrans) | 0 | 2019-12-17 | 2019-11-13 |
| 338 | [haozijie/py-googletrans](https://github.com/haozijie/py-googletrans) | 0 | 2019-11-28 | 2019-11-13 |
| 339 | [huang007guo/py-googletrans](https://github.com/huang007guo/py-googletrans) | 1 | 2019-11-27 | 2019-11-13 |
| 340 | [mosjin/py-googletrans](https://github.com/mosjin/py-googletrans) | 0 | 2019-11-18 | 2019-11-13 |
| 341 | [JokerHB/py-googletrans](https://github.com/JokerHB/py-googletrans) | 0 | 2019-11-18 | 2019-11-13 |
| 342 | [xunge/py-googletrans](https://github.com/xunge/py-googletrans) | 0 | 2019-11-14 | 2019-11-13 |
| 343 | [samarpw/py-googletrans](https://github.com/samarpw/py-googletrans) | 0 | 2019-11-12 | 2019-10-18 |
| 344 | [maxkao/py-googletrans](https://github.com/maxkao/py-googletrans) | 0 | 2019-11-10 | 2019-10-18 |
| 345 | [Ian-Jhon/py-googletrans](https://github.com/Ian-Jhon/py-googletrans) | 0 | 2019-11-07 | 2019-10-18 |
| 346 | [k1995/py-googletrans](https://github.com/k1995/py-googletrans) | 1 | 2019-11-05 | 2019-10-18 |
| 347 | [boun7yhunt3r/py-googletrans](https://github.com/boun7yhunt3r/py-googletrans) | 0 | 2019-10-29 | 2019-10-18 |
| 348 | [luoyu1993/py-googletrans](https://github.com/luoyu1993/py-googletrans) | 0 | 2019-10-26 | 2019-10-18 |
| 349 | [myfreax/py-googletrans](https://github.com/myfreax/py-googletrans) | 0 | 2019-10-26 | 2019-10-18 |
| 350 | [disk-kk/py-googletrans](https://github.com/disk-kk/py-googletrans) | 0 | 2019-10-23 | 2019-10-18 |
| 351 | [silent790/py-googletrans](https://github.com/silent790/py-googletrans) | 0 | 2019-10-22 | 2019-10-18 |
| 352 | [dreamingo/py-googletrans](https://github.com/dreamingo/py-googletrans) | 0 | 2019-10-19 | 2019-10-18 |
| 353 | [gxmh/py-googletrans](https://github.com/gxmh/py-googletrans) | 0 | 2019-10-16 | 2019-10-02 |
| 354 | [robsheline/py-googletrans](https://github.com/robsheline/py-googletrans) | 0 | 2019-10-13 | 2019-10-02 |
| 355 | [rankuptuts/py-googletrans](https://github.com/rankuptuts/py-googletrans) | 1 | 2019-10-12 | 2019-10-02 |
| 356 | [licshire/py-googletrans](https://github.com/licshire/py-googletrans) | 0 | 2019-10-09 | 2019-10-02 |
| 357 | [Mario49253/py-googletrans](https://github.com/Mario49253/py-googletrans) | 0 | 2019-10-09 | 2019-10-02 |
| 358 | [AleEro/py-googletrans](https://github.com/AleEro/py-googletrans) | 0 | 2019-10-01 | 2019-09-25 |
| 359 | [Messiff10/py-googletrans](https://github.com/Messiff10/py-googletrans) | 0 | 2019-09-29 | 2019-09-25 |
| 360 | [Sadam1195/py-googletrans](https://github.com/Sadam1195/py-googletrans) | 0 | 2019-09-16 | 2019-05-17 |
| 361 | [xiaxichen/py-googletrans](https://github.com/xiaxichen/py-googletrans) | 0 | 2019-09-03 | 2019-05-17 |
| 362 | [starmee/py-googletrans](https://github.com/starmee/py-googletrans) | 0 | 2019-09-02 | 2019-05-17 |
| 363 | [NiBin90/py-googletrans](https://github.com/NiBin90/py-googletrans) | 1 | 2019-08-27 | 2019-05-17 |
| 364 | [boddy/py-googletrans](https://github.com/boddy/py-googletrans) | 0 | 2019-08-26 | 2019-05-17 |
| 365 | [coolzoom/py-googletrans](https://github.com/coolzoom/py-googletrans) | 0 | 2019-08-23 | 2019-05-17 |
| 366 | [jesselau76/py-googletrans](https://github.com/jesselau76/py-googletrans) | 0 | 2019-08-22 | 2019-05-17 |
| 367 | [Neurosploit/py-googletrans](https://github.com/Neurosploit/py-googletrans) | 0 | 2019-08-18 | 2019-05-17 |
| 368 | [PathFinderMRX/py-googletrans](https://github.com/PathFinderMRX/py-googletrans) | 0 | 2019-08-12 | 2019-05-17 |
| 369 | [mysonhushu/py-googletrans](https://github.com/mysonhushu/py-googletrans) | 0 | 2019-08-08 | 2019-05-17 |
| 370 | [joytianya/py-googletrans](https://github.com/joytianya/py-googletrans) | 0 | 2019-08-04 | 2019-05-17 |
| 371 | [bygreencn/py-googletrans](https://github.com/bygreencn/py-googletrans) | 0 | 2019-07-21 | 2019-05-17 |
| 372 | [PaleCosmos/py-googletrans](https://github.com/PaleCosmos/py-googletrans) | 0 | 2019-07-20 | 2019-05-17 |
| 373 | [PresleyHank/py-googletrans](https://github.com/PresleyHank/py-googletrans) | 0 | 2019-07-18 | 2019-05-17 |
| 374 | [dohuuhung/py-googletrans](https://github.com/dohuuhung/py-googletrans) | 0 | 2019-07-15 | 2019-05-17 |
| 375 | [litttley/py-googletrans](https://github.com/litttley/py-googletrans) | 0 | 2019-07-14 | 2019-05-17 |
| 376 | [ochui/py-googletrans](https://github.com/ochui/py-googletrans) | 0 | 2019-07-03 | 2019-05-17 |
| 377 | [ppos78/py-googletrans](https://github.com/ppos78/py-googletrans) | 0 | 2019-06-30 | 2019-05-17 |
| 378 | [kevin-jfzhu/py-googletrans](https://github.com/kevin-jfzhu/py-googletrans) | 0 | 2019-06-28 | 2019-05-17 |
| 379 | [NoElyz/py-googletrans](https://github.com/NoElyz/py-googletrans) | 0 | 2019-06-27 | 2019-05-17 |
| 380 | [kamlesh11081997/py-googletrans](https://github.com/kamlesh11081997/py-googletrans) | 0 | 2019-06-27 | 2019-05-17 |
| 381 | [MrZ-777/py-googletrans](https://github.com/MrZ-777/py-googletrans) | 0 | 2019-06-18 | 2019-05-17 |
| 382 | [MyDataSource/py-googletrans](https://github.com/MyDataSource/py-googletrans) | 0 | 2019-06-18 | 2019-05-17 |
| 383 | [xxxyh/py-googletrans](https://github.com/xxxyh/py-googletrans) | 0 | 2019-06-10 | 2019-05-17 |
| 384 | [litgupta/py-googletrans](https://github.com/litgupta/py-googletrans) | 0 | 2019-06-03 | 2019-05-17 |
| 385 | [kivvf/py-googletrans](https://github.com/kivvf/py-googletrans) | 0 | 2019-06-03 | 2019-05-17 |
| 386 | [shaoliangliang1996/py-googletrans](https://github.com/shaoliangliang1996/py-googletrans) | 0 | 2019-05-26 | 2019-05-17 |
| 387 | [jackyli0318/py-googletrans](https://github.com/jackyli0318/py-googletrans) | 0 | 2019-05-17 | 2019-05-17 |
| 388 | [3dboxdiy/py-googletrans](https://github.com/3dboxdiy/py-googletrans) | 0 | 2019-04-29 | 2019-04-14 |
| 389 | [Helly0000/py-googletrans](https://github.com/Helly0000/py-googletrans) | 0 | 2019-04-17 | 2019-04-14 |
| 390 | [lgqhawk/py-googletrans](https://github.com/lgqhawk/py-googletrans) | 0 | 2019-04-16 | 2019-04-14 |
| 391 | [TriNew/py-googletrans](https://github.com/TriNew/py-googletrans) | 0 | 2019-04-14 | 2019-04-14 |
| 392 | [heraldguo/py-googletrans](https://github.com/heraldguo/py-googletrans) | 0 | 2019-04-11 | 2019-02-05 |
| 393 | [laozhuang727/py-googletrans](https://github.com/laozhuang727/py-googletrans) | 0 | 2019-03-20 | 2019-02-05 |
| 394 | [rate1/py-googletrans](https://github.com/rate1/py-googletrans) | 0 | 2019-03-18 | 2019-02-05 |
| 395 | [aliang233/py-googletrans](https://github.com/aliang233/py-googletrans) | 0 | 2019-03-13 | 2019-02-05 |
| 396 | [dragoon87/py-googletrans](https://github.com/dragoon87/py-googletrans) | 0 | 2019-03-11 | 2019-02-05 |
| 397 | [dmftdev/py-googletrans](https://github.com/dmftdev/py-googletrans) | 0 | 2019-03-10 | 2019-02-05 |
| 398 | [Helanyin/py-googletrans](https://github.com/Helanyin/py-googletrans) | 0 | 2019-03-01 | 2019-02-05 |
| 399 | [yeluo-vinager/py-googletrans](https://github.com/yeluo-vinager/py-googletrans) | 1 | 2019-03-01 | 2019-02-05 |
| 400 | [frank0519/py-googletrans](https://github.com/frank0519/py-googletrans) | 0 | 2019-02-28 | 2019-02-05 |
| 401 | [lifu521/py-googletrans](https://github.com/lifu521/py-googletrans) | 0 | 2019-02-27 | 2019-02-05 |
| 402 | [hiancdtrsnm/py-googletrans](https://github.com/hiancdtrsnm/py-googletrans) | 0 | 2019-02-26 | 2019-02-05 |
| 403 | [j151366/py-googletrans](https://github.com/j151366/py-googletrans) | 0 | 2019-02-26 | 2019-02-05 |
| 404 | [dabing54/py-googletrans](https://github.com/dabing54/py-googletrans) | 0 | 2019-02-24 | 2019-02-05 |
| 405 | [safly/py-googletrans](https://github.com/safly/py-googletrans) | 0 | 2019-02-21 | 2019-02-05 |
| 406 | [chaossir/py-googletrans](https://github.com/chaossir/py-googletrans) | 0 | 2019-02-18 | 2019-02-05 |
| 407 | [lishiji1992/py-googletrans](https://github.com/lishiji1992/py-googletrans) | 0 | 2019-02-18 | 2019-02-05 |
| 408 | [BioWar/py-googletrans](https://github.com/BioWar/py-googletrans) | 0 | 2019-01-31 | 2019-01-16 |
| 409 | [lcy871010/py-googletrans](https://github.com/lcy871010/py-googletrans) | 0 | 2019-01-30 | 2019-01-16 |
| 410 | [sahwar/py-googletrans](https://github.com/sahwar/py-googletrans) | 0 | 2019-01-30 | 2019-01-16 |
| 411 | [Allencod/py-googletrans](https://github.com/Allencod/py-googletrans) | 0 | 2019-01-28 | 2019-01-16 |
| 412 | [gftgpu/py-googletrans](https://github.com/gftgpu/py-googletrans) | 0 | 2019-01-21 | 2019-01-16 |
| 413 | [brzx/py-googletrans](https://github.com/brzx/py-googletrans) | 0 | 2019-01-17 | 2019-01-16 |
| 414 | [cononchu/py-googletrans](https://github.com/cononchu/py-googletrans) | 0 | 2019-01-16 | 2019-01-16 |
| 415 | [webzuolink/py-googletrans](https://github.com/webzuolink/py-googletrans) | 0 | 2019-01-16 | 2019-01-16 |
| 416 | [qovalenko/py-googletrans](https://github.com/qovalenko/py-googletrans) | 1 | 2019-01-11 | 2018-12-26 |
| 417 | [CollectionProject/py-googletrans](https://github.com/CollectionProject/py-googletrans) | 0 | 2019-01-10 | 2018-12-26 |
| 418 | [lxx719/py-googletrans](https://github.com/lxx719/py-googletrans) | 0 | 2019-01-07 | 2018-12-26 |
| 419 | [minghao2016/py-googletrans](https://github.com/minghao2016/py-googletrans) | 0 | 2019-01-04 | 2018-12-26 |
| 420 | [nn240737006/py-googletrans](https://github.com/nn240737006/py-googletrans) | 0 | 2019-01-02 | 2018-12-26 |
| 421 | [cuongpianna/py-googletrans](https://github.com/cuongpianna/py-googletrans) | 0 | 2018-12-26 | 2018-12-19 |
| 422 | [comedsh/py-googletrans](https://github.com/comedsh/py-googletrans) | 0 | 2018-12-23 | 2018-12-19 |
| 423 | [raofei/py-googletrans](https://github.com/raofei/py-googletrans) | 0 | 2018-12-16 | 2018-12-01 |
| 424 | [Solanaviel/py-googletrans](https://github.com/Solanaviel/py-googletrans) | 0 | 2018-12-13 | 2018-12-01 |
| 425 | [ohmycloud/py-googletrans](https://github.com/ohmycloud/py-googletrans) | 0 | 2018-12-10 | 2018-12-01 |
| 426 | [piterskiy/py-googletrans](https://github.com/piterskiy/py-googletrans) | 0 | 2018-12-05 | 2018-12-01 |
| 427 | [ahmadprince007/py-googletrans](https://github.com/ahmadprince007/py-googletrans) | 0 | 2018-12-04 | 2017-04-23 |
| 428 | [shyamalschandra/py-googletrans](https://github.com/shyamalschandra/py-googletrans) | 0 | 2018-11-27 | 2018-09-24 |
| 429 | [loretoparisi/py-googletrans](https://github.com/loretoparisi/py-googletrans) | 0 | 2018-11-27 | 2018-09-24 |
| 430 | [hhaoao/py-googletrans](https://github.com/hhaoao/py-googletrans) | 0 | 2018-11-22 | 2018-09-24 |
| 431 | [marchezinixd/py-googletrans](https://github.com/marchezinixd/py-googletrans) | 0 | 2018-11-09 | 2018-09-24 |
| 432 | [cc8848/py-googletrans](https://github.com/cc8848/py-googletrans) | 0 | 2018-11-07 | 2018-09-24 |
| 433 | [gclxry/py-googletrans](https://github.com/gclxry/py-googletrans) | 0 | 2018-11-04 | 2018-09-24 |
| 434 | [tgi01054/py-googletrans](https://github.com/tgi01054/py-googletrans) | 0 | 2018-11-02 | 2018-09-24 |
| 435 | [dstroe2000/py-googletrans](https://github.com/dstroe2000/py-googletrans) | 0 | 2018-10-28 | 2018-09-24 |
| 436 | [seodashu/py-googletrans](https://github.com/seodashu/py-googletrans) | 0 | 2018-10-15 | 2018-09-24 |
| 437 | [nmrkic/py-googletrans](https://github.com/nmrkic/py-googletrans) | 0 | 2018-10-11 | 2018-09-24 |
| 438 | [dsbyprateekg/py-googletrans](https://github.com/dsbyprateekg/py-googletrans) | 0 | 2018-09-25 | 2018-09-24 |
| 439 | [ardate/py-googletrans](https://github.com/ardate/py-googletrans) | 0 | 2018-09-24 | 2018-09-24 |
| 440 | [WooZoo86/py-googletrans](https://github.com/WooZoo86/py-googletrans) | 0 | 2018-09-21 | 2018-09-20 |
| 441 | [Tugw/py-googletrans](https://github.com/Tugw/py-googletrans) | 0 | 2018-09-10 | 2018-09-01 |
| 442 | [jarodecho/py-googletrans](https://github.com/jarodecho/py-googletrans) | 0 | 2018-09-09 | 2018-09-01 |
| 443 | [randy-ran/py-googletrans](https://github.com/randy-ran/py-googletrans) | 0 | 2018-09-07 | 2018-09-01 |
| 444 | [magicknight/py-googletrans](https://github.com/magicknight/py-googletrans) | 0 | 2018-09-03 | 2018-09-01 |
| 445 | [izhangh/py-googletrans](https://github.com/izhangh/py-googletrans) | 0 | 2018-09-01 | 2018-08-25 |
| 446 | [zebrahippo/py-googletrans](https://github.com/zebrahippo/py-googletrans) | 0 | 2018-08-28 | 2018-08-25 |
| 447 | [thefujinn/py-googletrans](https://github.com/thefujinn/py-googletrans) | 0 | 2018-08-21 | 2018-06-12 |
| 448 | [secp8x32/py-googletrans](https://github.com/secp8x32/py-googletrans) | 0 | 2018-08-16 | 2018-06-12 |
| 449 | [mohuilin/py-googletrans](https://github.com/mohuilin/py-googletrans) | 0 | 2018-08-13 | 2018-06-12 |
| 450 | [tejasmhos/py-googletrans](https://github.com/tejasmhos/py-googletrans) | 0 | 2018-08-09 | 2018-06-12 |
| 451 | [zv100558snv/py-googletrans](https://github.com/zv100558snv/py-googletrans) | 0 | 2018-08-07 | 2018-06-12 |
| 452 | [iROOT/py-googletrans](https://github.com/iROOT/py-googletrans) | 0 | 2018-07-23 | 2018-06-12 |
| 453 | [yanchunlei/py-googletrans](https://github.com/yanchunlei/py-googletrans) | 0 | 2018-07-22 | 2018-06-12 |
| 454 | [codecopy/py-googletrans](https://github.com/codecopy/py-googletrans) | 0 | 2018-07-21 | 2018-06-12 |
| 455 | [phildani7/py-googletrans](https://github.com/phildani7/py-googletrans) | 0 | 2018-07-18 | 2018-06-12 |
| 456 | [DecPaul/py-googletrans](https://github.com/DecPaul/py-googletrans) | 0 | 2018-07-17 | 2018-06-12 |
| 457 | [kep-w/py-googletrans](https://github.com/kep-w/py-googletrans) | 0 | 2018-07-16 | 2018-06-12 |
| 458 | [SekouD/py-googletrans](https://github.com/SekouD/py-googletrans) | 0 | 2018-07-13 | 2018-06-12 |
| 459 | [jackwang9494/py-googletrans](https://github.com/jackwang9494/py-googletrans) | 0 | 2018-07-06 | 2018-06-12 |
| 460 | [handsomeRobot/py-googletrans](https://github.com/handsomeRobot/py-googletrans) | 0 | 2018-06-28 | 2018-06-12 |
| 461 | [huangliangjun/py-googletrans](https://github.com/huangliangjun/py-googletrans) | 0 | 2018-06-25 | 2018-06-12 |
| 462 | [sbmaruf/py-googletrans](https://github.com/sbmaruf/py-googletrans) | 0 | 2018-06-24 | 2018-06-12 |
| 463 | [wangzichao2018/py-googletrans](https://github.com/wangzichao2018/py-googletrans) | 0 | 2018-06-12 | 2018-06-11 |
| 464 | [burstzp/py-googletrans](https://github.com/burstzp/py-googletrans) | 0 | 2018-06-09 | 2018-05-06 |
| 465 | [happy-forks/py-googletrans](https://github.com/happy-forks/py-googletrans) | 0 | 2018-06-06 | 2018-05-06 |
| 466 | [rsmahmud/py-googletrans](https://github.com/rsmahmud/py-googletrans) | 0 | 2018-06-03 | 2018-05-06 |
| 467 | [JeffreyBool/py-googletrans](https://github.com/JeffreyBool/py-googletrans) | 0 | 2018-06-01 | 2018-05-06 |
| 468 | [ljcljc/py-googletrans](https://github.com/ljcljc/py-googletrans) | 0 | 2018-05-21 | 2018-05-06 |
| 469 | [noobzsh/py-googletrans](https://github.com/noobzsh/py-googletrans) | 0 | 2018-05-10 | 2018-05-06 |
| 470 | [TonyInGitHub/py-googletrans](https://github.com/TonyInGitHub/py-googletrans) | 0 | 2018-04-28 | 2018-04-02 |
| 471 | [Bio-MingChen/py-googletrans](https://github.com/Bio-MingChen/py-googletrans) | 0 | 2018-04-20 | 2018-04-02 |
| 472 | [excelsimon/py-googletrans](https://github.com/excelsimon/py-googletrans) | 0 | 2018-04-19 | 2018-04-02 |
| 473 | [mjhtoi90/py-googletrans](https://github.com/mjhtoi90/py-googletrans) | 0 | 2018-04-05 | 2018-04-02 |
| 474 | [yangzhongnan/py-googletrans](https://github.com/yangzhongnan/py-googletrans) | 0 | 2018-04-03 | 2018-04-02 |
| 475 | [gamma05772/py-googletrans](https://github.com/gamma05772/py-googletrans) | 0 | 2018-03-30 | 2018-01-12 |
| 476 | [skyhits282/py-googletrans](https://github.com/skyhits282/py-googletrans) | 0 | 2018-03-23 | 2018-01-12 |
| 477 | [aff49866/py-googletrans](https://github.com/aff49866/py-googletrans) | 0 | 2018-03-22 | 2018-01-12 |
| 478 | [hsd315/py-googletrans](https://github.com/hsd315/py-googletrans) | 0 | 2018-02-13 | 2018-01-12 |
| 479 | [kumasann/py-googletrans](https://github.com/kumasann/py-googletrans) | 0 | 2018-01-31 | 2018-01-12 |
| 480 | [zgcgreat/py-googletrans](https://github.com/zgcgreat/py-googletrans) | 0 | 2018-01-23 | 2018-01-12 |
| 481 | [pmphxs/py-googletrans](https://github.com/pmphxs/py-googletrans) | 0 | 2018-01-18 | 2018-01-12 |
| 482 | [tianyaxunbao/py-googletrans](https://github.com/tianyaxunbao/py-googletrans) | 0 | 2018-01-04 | 2018-01-02 |
| 483 | [dalavanmanphonsy/py-googletrans](https://github.com/dalavanmanphonsy/py-googletrans) | 0 | 2018-01-02 | 2018-01-02 |
| 484 | [docrun/py-googletrans](https://github.com/docrun/py-googletrans) | 0 | 2018-01-02 | 2017-12-30 |
| 485 | [yucongo/py-googletrans](https://github.com/yucongo/py-googletrans) | 0 | 2018-01-01 | 2017-12-30 |
| 486 | [begatsby/py-googletrans](https://github.com/begatsby/py-googletrans) | 0 | 2017-12-29 | 2017-12-20 |
| 487 | [rntatsuya/py-googletrans](https://github.com/rntatsuya/py-googletrans) | 0 | 2017-12-28 | 2017-12-20 |
| 488 | [corner4world/py-googletrans](https://github.com/corner4world/py-googletrans) | 0 | 2017-12-28 | 2017-12-20 |
| 489 | [Queenie123/py-googletrans](https://github.com/Queenie123/py-googletrans) | 0 | 2017-12-22 | 2017-12-20 |
| 490 | [mhadiahmed/py-googletrans](https://github.com/mhadiahmed/py-googletrans) | 0 | 2017-12-21 | 2017-12-20 |
| 491 | [Alice71652/py-googletrans](https://github.com/Alice71652/py-googletrans) | 0 | 2017-12-21 | 2017-12-20 |
| 492 | [jarrod01/py-googletrans](https://github.com/jarrod01/py-googletrans) | 0 | 2017-12-16 | 2017-10-26 |
| 493 | [didimao/py-googletrans](https://github.com/didimao/py-googletrans) | 0 | 2017-12-15 | 2017-10-26 |
| 494 | [giddenslee/py-googletrans](https://github.com/giddenslee/py-googletrans) | 0 | 2017-12-10 | 2017-10-26 |
| 495 | [yangtao4389/py-googletrans](https://github.com/yangtao4389/py-googletrans) | 0 | 2017-12-06 | 2017-10-26 |
| 496 | [sunnanphp/py-googletrans](https://github.com/sunnanphp/py-googletrans) | 0 | 2017-12-06 | 2017-10-26 |
| 497 | [jdk6979/py-googletrans](https://github.com/jdk6979/py-googletrans) | 0 | 2017-12-04 | 2017-10-26 |
| 498 | [lilizing/py-googletrans](https://github.com/lilizing/py-googletrans) | 0 | 2017-11-28 | 2017-10-26 |
| 499 | [Powder-Seven/py-googletrans](https://github.com/Powder-Seven/py-googletrans) | 0 | 2017-11-16 | 2017-10-26 |
| 500 | [jwchenOwl/py-googletrans](https://github.com/jwchenOwl/py-googletrans) | 0 | 2017-11-04 | 2017-10-26 |
| 501 | [MediaKraken-Dependancies/py-googletrans](https://github.com/MediaKraken-Dependancies/py-googletrans) | 0 | 2017-10-30 | 2017-10-26 |
| 502 | [whwby/py-googletrans](https://github.com/whwby/py-googletrans) | 0 | 2017-10-20 | 2017-10-11 |
| 503 | [alvaroabascar/py-googletrans](https://github.com/alvaroabascar/py-googletrans) | 0 | 2017-09-23 | 2017-09-15 |
| 504 | [ShichaoMa/py-googletrans](https://github.com/ShichaoMa/py-googletrans) | 0 | 2017-09-14 | 2017-08-11 |
| 505 | [shawn-gogh/py-googletrans](https://github.com/shawn-gogh/py-googletrans) | 0 | 2017-09-11 | 2017-08-11 |
| 506 | [seekeeer/py-googletrans](https://github.com/seekeeer/py-googletrans) | 0 | 2017-09-04 | 2017-08-11 |
| 507 | [nanhuayu/py-googletrans](https://github.com/nanhuayu/py-googletrans) | 0 | 2017-07-18 | 2017-06-01 |
| 508 | [zjryan/py-googletrans](https://github.com/zjryan/py-googletrans) | 0 | 2017-07-11 | 2017-06-01 |
| 509 | [niulinlnc/py-googletrans](https://github.com/niulinlnc/py-googletrans) | 0 | 2017-06-30 | 2017-06-01 |
| 510 | [fengsy868/py-googletrans](https://github.com/fengsy868/py-googletrans) | 0 | 2017-06-19 | 2017-06-01 |
| 511 | [imop-io/py-googletrans](https://github.com/imop-io/py-googletrans) | 0 | 2017-06-01 | 2017-05-06 |
| 512 | [PatchLion/py-googletrans](https://github.com/PatchLion/py-googletrans) | 0 | 2017-05-23 | 2017-05-06 |
| 513 | [huangbo-dev/py-googletrans](https://github.com/huangbo-dev/py-googletrans) | 0 | 2017-05-17 | 2017-05-06 |
| 514 | [liyunchao/py-googletrans](https://github.com/liyunchao/py-googletrans) | 0 | 2017-05-07 | 2017-05-06 |
| 515 | [boostsup/py-googletrans](https://github.com/boostsup/py-googletrans) | 0 | 2017-05-01 | 2017-04-23 |
| 516 | [Profshen/py-googletrans](https://github.com/Profshen/py-googletrans) | 0 | 2017-04-13 | 2017-04-10 |
| 517 | [wotanzheng/py-googletrans](https://github.com/wotanzheng/py-googletrans) | 0 | 2017-04-10 | 2017-04-07 |
| 518 | [Z-Tracy/py-googletrans](https://github.com/Z-Tracy/py-googletrans) | 0 | 2017-04-09 | 2017-04-07 |
| 519 | [yinhao0214/py-googletrans](https://github.com/yinhao0214/py-googletrans) | 1 | 2017-04-08 | 2017-04-07 |
| 520 | [chaeplin/py-googletrans](https://github.com/chaeplin/py-googletrans) | 0 | 2017-03-11 | 2017-03-11 |
| 521 | [wesky93/py-googletrans](https://github.com/wesky93/py-googletrans) | 0 | 2017-03-11 | 2017-03-11 |
| 522 | [tuhaolam/py-googletrans](https://github.com/tuhaolam/py-googletrans) | 0 | 2017-01-22 | 2016-08-27 |
| 523 | [spandanagella/py-googletrans](https://github.com/spandanagella/py-googletrans) | 0 | 2016-12-13 | 2016-08-27 |
| 524 | [shawnkx/py-googletrans](https://github.com/shawnkx/py-googletrans) | 0 | 2016-05-05 | 2015-08-11 |
| 525 | [felsen/py-googletrans](https://github.com/felsen/py-googletrans) | 0 | 2016-04-15 | 2015-08-11 |
| 526 | [flyeven/py-googletrans](https://github.com/flyeven/py-googletrans) | 0 | 2015-09-10 | 2015-08-11 |
| 527 | [priestd09/py-googletrans](https://github.com/priestd09/py-googletrans) | 0 | 2015-07-12 | 2015-07-06 |
| 528 | [ashwingrao/py-googletrans](https://github.com/ashwingrao/py-googletrans) | 0 | 2015-07-11 | 2015-07-06 |
| 529 | [TeCoEd/py-googletrans](https://github.com/TeCoEd/py-googletrans) | 0 | 2015-07-10 | 2015-07-06 |
| 530 | [trendsetter37/py-googletrans](https://github.com/trendsetter37/py-googletrans) | 0 | 2015-07-09 | 2015-07-06 |
| 531 | [gh0std4ncer/py-googletrans](https://github.com/gh0std4ncer/py-googletrans) | 0 | 2015-07-07 | 2015-07-06 |

</details>
