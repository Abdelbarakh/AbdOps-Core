<div align="center">
<img src="web/assets/logo.png" width="116" alt="AbdOps Core logo">

# AbdOps Core

**Evidence-first AI technology intelligence radar.**

[Live workbench](https://abdelbarakh.github.io/AbdOps-Core/) · [Zellij Studio](https://abdelbarakh.github.io/) · [Architecture](docs/ARCHITECTURE.md) · [Release notes](CHANGELOG.md)

[![Engineering quality](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![License MIT](https://img.shields.io/badge/License-MIT-green)
![Stage Alpha](https://img.shields.io/badge/stage-alpha-orange)

English · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md)
</div>

## What it does
AbdOps Core turns public technology source metadata into a transparent, reviewable digest. It deduplicates links, classifies topics using deterministic keywords, detects textual evaluation cues and compares a recent seven-day period against the preceding fourteen days (normalized to one week).

The browser workbench supports interactive theme filters, date windows, text search, details, local JSON import, digest export and light/dark mode. The Python CLI accepts files or explicitly fetches two public GitHub Atom release feeds. No API key, account or third-party runtime dependency is required.

## Quick start
Requires Python 3.10 or later. From the repository directory:
```bash
python -m abdops --input web/demo.json --as-of 2026-12-29 --format digest
python -m unittest discover -s tests -v
python -m http.server 8000 --directory web
```
Open http://localhost:8000. The bundled records are fictional demo examples.

To collect public metadata (network access required; opt-in):
```bash
python -m abdops --fetch --format records > public-records.json
```
Import that JSON in the workbench, or run `python -m abdops --input public-records.json --format digest`.

Schema: array of objects with title, ISO date, HTTPS url, source label, optional summary. See [demo.json](web/demo.json).

## Architecture
Public Atom / JSON → input validation → canonical URL deduplication → keyword themes → time-window comparison → CLI digest or local browser workbench.

## Engineering & privacy
- Standard-library Python; static HTML/CSS/JavaScript.
- CI runs unit tests and syntax checks; workflow outcomes are linked above.
- Source labels and textual cues are not independent corroboration or claim verification.
- No tracking or credentials in the dashboard; no network upload of imports.
- Public edition contains no personal history, private feeds or personal configuration.
- Alpha: no scheduler, persistent memory, Telegram delivery, model inference, or production SLA. Feed availability depends on upstream providers.

See [architecture](docs/ARCHITECTURE.md), [security](SECURITY.md), [contributing](CONTRIBUTING.md) and [roadmap](docs/ROADMAP.md).

MIT © 2026 Zellij Studio.
