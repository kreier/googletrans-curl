# Upstream Lineage & Tracking

`googletrans-curl` is a maintained drop-in fork of [ssut/py-googletrans](https://github.com/ssut/py-googletrans).

---

## Origin Baseline

- **Upstream Repository:** `https://github.com/ssut/py-googletrans`
- **Baseline Commit:** `db0567f89d3201b787074cc1c53418763d5e6bcc` (April 25, 2025)
- **Baseline Version:** `4.0.2`
- **Original Author:** SuHun Han (`suhunhankr@gmail.com`)
- **Fork Maintainer:** Matthias Kreier (`https://github.com/kreier`)

---

## Upstream Sync Status (Last Audited: 2026-11-25)

- **Upstream `main` HEAD:** Still at `db0567f89d3201b787074cc1c53418763d5e6bcc` (no new commits merged to `main` since April 25, 2025; only two automated Dependabot branches pushed in May/August 2026).
- **Upstream Open Issues:** 5 (`#446`, `#447`, `#448`, `#451`, `#457`) — all 5 have been resolved or regression-tested in `googletrans-curl` (`v4.0.3`–`v4.1.1`).
- **Upstream Open PRs:** 6 (`#449`, `#450`, `#452`, `#453`, `#454`, `#455`) — `#449`, `#450`, `#452`, and `#454` are resolved in `googletrans-curl` (`v4.1.0`–`v4.1.2`); `#453` (`idna==3.10`) and `#455` (`h2==4.1.0`) remain compatibly pinned for Python `>=3.8` in `requirements.txt` and `uv.lock` pending post-`4.2.0` Python floor review.
- **Upstream Branches:** 11 total — `feature/enhance-use-of-direct-api` (`gtoken` descriptive error) is implemented in `4.1.2`; `feature/rpc` (`4.0.0-rc1` `batchexecute` endpoint) is targeted for evaluation in `4.3.0`.
- **Upstream Fork Ecosystem:** 740 network forks (`699` direct public forks: `531` never modified, `42` synced-only, `126` truly modified).

### Detailed Upstream & Ecosystem Research Reports

- [Ecosystem Research Overview](docs/research/README.md)
- [Upstream & Local Issues / PRs Audit](docs/research/issues-prs-audit.md)
- [Upstream Branches Analysis (All 11 Branches)](docs/research/branches-analysis.md)
- [Upstream Forks Analysis](docs/research/forks-analysis.md) & [Complete 699-Fork Catalog](docs/research/forks-catalog.md)
- [PyPI Ecosystem & `googletrans-tester` Analysis](docs/research/pypi-implementations.md)
- [Architecture Decision Records (ADRs)](docs/adr/README.md)

---

## Motivation for the Fork

Upstream `googletrans` uses `httpx` directly to communicate with Google Translate web service endpoints (`translate.google.com` / `translate.googleapis.com`). In recent years, Google deployed advanced bot detection and TLS fingerprinting mechanisms that frequently result in `HTTP 429 Too Many Requests` or `HTTP 403 Forbidden` responses for standard HTTP clients (evidenced by upstream `googletrans` 4.0.2 scoring only 73% uptime on daily `googletrans-tester` runs due to silent 429 echoes).

`googletrans-curl` solves this problem by integrating `curl-cffi`, allowing requests to impersonate modern browser TLS and HTTP/2 fingerprints (`impersonate="chrome"`), while keeping 100% backward compatibility as a drop-in replacement for both v4.x async and v3.x sync codebases (100% pass rate across 63/63 daily `googletrans-tester` runs).

---

## License & Attribution

This project continues to be licensed under the **MIT License**, consistent with the upstream repository.

Original copyright belongs to SuHun Han (2015). Enhancements and modifications are copyright (c) 2026 Matthias Kreier and contributors.
