<p align="center"><img src="web/assets/logo.png" width="160" alt="AbdOps Core — Zellij Studio radar mark"></p>
<h1 align="center">AbdOps Core</h1>
<p align="center"><strong>Discover emerging AI techniques. Understand the evidence. Stay informed.</strong></p>
<p align="center">A Zellij Studio project by <a href="https://github.com/Abdelbarakh">Abdelbarakh</a> · Research preview</p>
<p align="center">
  <a href="https://abdelbarakh.github.io/AbdOps-Core/"><img src="https://img.shields.io/badge/Project%20Website-Open-0D9488?style=flat-square" alt="Project website"></a>
  <a href="https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml"><img src="https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml/badge.svg" alt="Engineering quality"></a>
  <a href="https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/frontier.yml"><img src="https://img.shields.io/badge/GitHub%20Actions-Scheduled-2088FF?logo=githubactions&amp;logoColor=white&amp;style=flat-square" alt="GitHub Actions"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&amp;logoColor=white&amp;style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Telegram-Bot%20API-26A5E4?logo=telegram&amp;logoColor=white&amp;style=flat-square" alt="Telegram Bot API">
  <img src="https://img.shields.io/badge/arXiv-MCP-B31B1B?style=flat-square" alt="arXiv MCP">
  <a href="https://github.com/Abdelbarakh/AbdOps-Core/releases"><img src="https://img.shields.io/badge/version-0.2.1--alpha.1-0D9488?style=flat-square" alt="Version 0.2.1-alpha.1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-D0A45D?style=flat-square" alt="MIT License"></a>
</p>
<p align="center"><a href="https://abdelbarakh.github.io/AbdOps-Core/"><strong>Project website</strong></a> · <a href="#quick-start">Quick start</a> · <a href="#architecture">Architecture</a> · <a href="#github-actions">GitHub Actions</a> · <a href="#engineering-quality">Engineering quality</a></p>

<!-- zellij-language-nav -->
**English** · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md) · [Türkçe](docs/README_tr.md)
<!-- /zellij-language-nav -->

**Case study:** [Engineering case study](docs/CASE_STUDY.md) · [Portfolio overview](https://abdelbarakh.github.io/case-studies/abdops-core/)

A Telegram-first research intelligence agent for developers, researchers and AI engineers. AbdOps Core collects technical source metadata, identifies emerging techniques, compares observed attention over time, and prepares source-linked briefings and priority alerts. The public edition is self-hosted: GitHub Actions executes the Python pipeline; the website is a project guide, not a hosted bot. The existing private AbdOps instance is separate.

**Zellij Studio · [Project website](https://abdelbarakh.github.io/AbdOps-Core/) · [Share feedback](https://github.com/Abdelbarakh/AbdOps-Core/issues)**

<!-- technical-navigation:start -->
**Engineering & technical documentation:** [Engineering quality](docs/ENGINEERING.md) · [Architecture & data flow](docs/ARCHITECTURE.md) · [Inline workflow diagram](#architecture) · [Engineering case study](docs/CASE_STUDY.md) · [CI & build status](https://github.com/Abdelbarakh/AbdOps-Core/actions) · [Tests & verification](#engineering-quality)
<!-- technical-navigation:end -->

<!-- platform-access:start -->
## Downloads & quick install

[![Windows: Source](docs/platform-badges/windows.svg)](#quick-start) [![Linux: Source](https://img.shields.io/badge/Linux-Source-555555?style=for-the-badge&logo=linux&logoColor=white)](#quick-start) [![macOS: Source](https://img.shields.io/badge/macOS-Source-555555?style=for-the-badge&logo=apple&logoColor=white)](#quick-start) [![CLI: Guide](https://img.shields.io/badge/CLI-Guide-555555?style=for-the-badge&logo=gnubash&logoColor=white)](#quick-start)

- **Desktop:** [Run from source](#quick-start) with Python; Windows, Linux and macOS are source-based targets, not published native installers. Compatibility and test coverage vary by OS.
- **Mobile:** no standalone Android/iOS application is linked.
- **Terminal:** use the project’s documented [CLI commands](#quick-start).

![Google Play: Not listed](https://img.shields.io/badge/Google%20Play-Not%20listed-666666?style=for-the-badge&logo=googleplay&logoColor=white) ![App Store: Not listed](https://img.shields.io/badge/App%20Store-Not%20listed-666666?style=for-the-badge&logo=appstore&logoColor=white)

No verified store listing is linked. Store badges indicate availability status, not download buttons.
<!-- platform-access:end -->

## What it does

| Capability | Current implementation |
|---|---|
| Research discovery | arXiv search through MCP, public release and engineering RSS/Atom feeds |
| Daily technical digest | Up to six new relevant source-linked items with evidence cues, explanations and experiment suggestions |
| Early signals | Topic classification, first-seen observations and source counts |
| Trend comparison | Two rolling seven-day windows after a 14-day observation baseline |
| Priority alerts | Fresh technical updates; one per check, up to two per configured day, at least four hours apart |
| Delivery | Telegram Bot API for an operator-configured destination |
| Scheduling | GitHub Actions daily digest and three alert checks; manual dry run |
| Memory | Local file or explicitly configured private GitHub state repository |
| Optional enrichment | Codex CLI with an operator-provided OpenAI API key; **disabled by default** |

The bot generates English explanations and experiments from the built-in topic templates without a model API key. Optional Codex enrichment is a separate capability of this public edition, not a claim about the original private bot.

## Digest preview

The following is an excerpt from the **actual offline fixture output** (decorative emoji omitted), not a private Telegram screenshot or a real research headline.

```text
ABDOPS TECH FRONTIER | 2026-01-01
Emerging AI techniques · research · systems

EARLY TECH SIGNALS — observations, not confirmed trends

Agent Runtime / Orchestration
1 mentions · 1 sources · 1 first-seen · Baseline (first observation)
Insufficient history (7d: 0 vs prior 7d: 0)
Changes to agent execution loops, state management and tool orchestration.
Sketch an agent state machine with failure, retry and escalation paths.

1. Synthetic agent runtime and MCP evaluation
release · Synthetic fixture · 2026-01-01
Source text mentions benchmark; performance claims NOT independently verified.
```

[Full reproducible example](docs/EXAMPLE_DIGEST.md) · [Try the offline demo](#quick-start)

## Use cases

| Use case | Questions to explore |
|---|---|
| AI engineering | What changed in agent runtimes, MCP or coding agents? |
| Research monitoring | Which recent papers introduce relevant methods? |
| Agent evaluation | What metrics, comparisons or reproducibility cues are visible? |
| Technical learning | Which small experiment could test an emerging technique? |
| Software ecosystem tracking | Which framework releases deserve architectural review? |

## Architecture

```mermaid
flowchart LR
  S[GitHub Actions: schedule or manual] --> O[Python orchestration]
  A[arXiv MCP] --> O
  R[RSS / Atom releases and blogs] --> O
  O --> N[Normalize and deduplicate]
  N --> C[Classify and rank]
  M[(Private or local state)] --> C
  C --> D[Daily digest]
  C --> H[Priority alert]
  D --> T[Signal and trend engine]
  T --> F[English message formatter]
  H --> F
  C -. optional .-> X[Codex enrichment]
  X -. notes .-> F
  F --> G{Delivery enabled?}
  G -- No --> P[Dry-run console preview]
  G -- Yes --> B[Telegram Bot API]
  B --> U[Record accepted delivery]
  U --> M
```

```text
AbdOps-Core/
├── src/
│   ├── agent.py           # Collection, ranking, digest and delivery
│   ├── integrations.py    # Public feeds, arXiv MCP, optional Codex
│   ├── signals.py         # Technical taxonomy and first-seen signals
│   ├── trends.py          # Seven-day observation comparison
│   ├── verification.py    # Source provenance and textual evidence cues
│   ├── alerts.py          # Alert selection and frequency limits
│   └── state.py           # Local or private GitHub state
├── tests/                 # Offline unit tests
├── .github/workflows/     # Bot automation, quality, Pages, release
├── config.example.json    # Generic topics and alert limits
├── web/                   # Static project guide and logo
└── docs/                 # Architecture, engineering, translations
```

**Stack:** Python, GitHub Actions, arXiv MCP, RSS/Atom, Telegram Bot API, and optional Codex CLI. The static website does not execute the research pipeline.

[Architecture and data flow](docs/ARCHITECTURE.md) · [Engineering checks](docs/ENGINEERING.md)

## Quick start

Python 3.10 or later. No account, external request or model API key is needed for the offline example:

```bash
git clone https://github.com/Abdelbarakh/AbdOps-Core.git
cd AbdOps-Core
python -m unittest discover -s tests -v
python -m src.agent
python -m src.agent --mode alert
```

The example is fictional. Dry runs do not send messages or mutate state.

### Live research (without model API)

```bash
pip install -r requirements.txt
python -m src.agent --live
```

Network access is required. Public feeds and arXiv MCP are queried; default analysis uses the deterministic engine. No Telegram message is sent. GitHub Actions runner limits still apply.

### Optional Codex enrichment

Only if intentionally desired: install the official Codex CLI, provide your own OpenAI API key as the environment variable `CODEX_API_KEY`, and run:

```bash
npm install -g @openai/codex
python -m src.agent --live --codex
```

Model/API access may incur separate charges. The GitHub workflow does not use or copy ChatGPT session credentials. The Python MCP client calls arXiv; Codex optionally processes the retrieved public metadata (it is not the MCP host).

## GitHub Actions

| Workflow | Role | Trigger |
|---|---|---|
| [AbdOps Telegram Frontier](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/frontier.yml) | Collect, analyze, optionally deliver | Schedule or manual |
| [Engineering quality](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml) | Python tests, compilation, offline CLI, tracked-path check | Push, PR, manual |
| [Deploy project documentation](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/pages.yml) | Publish static project guide | Main branch push, manual |
| [Alpha preview release](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/release.yml) | Publish configured prerelease | Release workflow change, manual |

The production schedule is opt-in. Daily digest: **07:17 UTC**. Priority alert checks: **10:13, 14:13, 18:13 UTC**. GitHub Actions may delay or skip scheduled jobs.

### Configure your own Telegram deployment

Create your own bot with [BotFather](https://t.me/BotFather). Keep credentials out of source, logs and public messages.

| Repository secret | Required for |
|---|---|
| `TELEGRAM_BOT_TOKEN` | Telegram delivery |
| `TELEGRAM_CHAT_ID` | Telegram destination |
| `ABDOPS_STATE_TOKEN` | Access to a dedicated private state repository on GitHub Actions |
| `CODEX_API_KEY` | Optional Codex enrichment only |

Set these Actions variables:

- `ABDOPS_STATE_REPO` = owner/private-state-repo (initialize a separate private repository).
- `ABDOPS_ENABLED` = true only after successful commissioning.
- `ABDOPS_CODEX_ENABLED` = true only if optional API enrichment is wanted.
- `ABDOPS_CODEX_MODEL` = optional model override.

Use a restricted fine-grained state token. The code rejects a public state repository. For local delivery, configure Telegram secrets in your local environment and run `python -m src.agent --live --send`.

Commission through Actions → AbdOps Telegram Frontier → Run workflow:
1. Offline: `live=false`, `codex=false`, `send=false`.
2. Live dry run: `live=true`, `codex=false`, `send=false`.
3. Controlled delivery: `live=true`, `codex=false`, `send=true` when private state and Telegram are configured.
4. Only after verifying real delivery, enable the schedule.

## Engineering quality

[![Engineering quality](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml)

```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests
python -m src.agent
```

The quality workflow runs on Python 3.10 and 3.12. **43 offline tests passed** in the verified v0.2.1-alpha.1 implementation. Coverage percentage, dependency audit and live external delivery are not asserted by that workflow.

[Detailed engineering checks and verification boundaries](docs/ENGINEERING.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Limitations

- Source coverage is bounded; observed mentions are not global adoption.
- Evidence words in metadata do not independently verify experiments or scientific claims.
- The trend baseline requires 14 days of observation.
- Scheduling is not real-time and upstream feeds can fail.
- Private state is required for scheduled delivery. A delivery accepted immediately before state storage fails can be repeated.
- Live arXiv MCP, optional Codex and Telegram delivery require deployment-specific verification; an offline passing test does not prove a live bot is running.
- No public shared Telegram channel, interactive command service, production SLA, or hosted backend is provided by this repository.

## Preview releases

[Public prereleases and source archives](https://github.com/Abdelbarakh/AbdOps-Core/releases) · [Latest release notes](docs/RELEASE_021.md) · [Changelog](CHANGELOG.md) · [Roadmap](docs/ROADMAP.md)

MIT — © 2026 Zellij Studio. See [LICENSE](LICENSE).


## Portfolio review

[Portfolio case study](https://abdelbarakh.github.io/case-studies/abdops-core/) · [QA snapshot and limitations](docs/CASE_STUDY.md#portfolio-qa-snapshot--29-december-2026) · [Current CI and deployments](https://github.com/Abdelbarakh/AbdOps-Core/actions)
