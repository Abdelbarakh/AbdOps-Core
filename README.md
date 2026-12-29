<div align="center">
<img src="web/assets/logo.png" width="116" alt="AbdOps Core logo">

# AbdOps Core — Tech Frontier Radar

**Your Telegram-first AI research intelligence agent.**

[Project website](https://abdelbarakh.github.io/AbdOps-Core/) · [Architecture](docs/ARCHITECTURE.md) · [Automation](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/frontier.yml) · [Zellij Studio](https://abdelbarakh.github.io/)

[![Engineering quality](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB)
![Telegram](https://img.shields.io/badge/Telegram-Bot_API-26A5E4)
![Codex](https://img.shields.io/badge/Codex-API-333)
![arXiv](https://img.shields.io/badge/arXiv-MCP-B31B1B)
![License MIT](https://img.shields.io/badge/License-MIT-green)

English · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md)
</div>

## The product is the Telegram bot

AbdOps discovers early AI engineering techniques, research papers and upstream releases, then sends a compact research digest to your Telegram. It combines public feed collection, arXiv search via Model Context Protocol, source-grounded Codex API analysis, and deterministic trend/alert selection.

- **Daily digest:** up to six previously unsent technical updates; original links, source/date, evidence cues, explanation, and concrete experiment.
- **Important alerts:** fresh technical title matches, at most one per check, two per configured calendar day, and four hours apart.
- **Early signals:** Context Engineering, MCP, Agent Runtime, Long-Term Memory, Evals, Agent Security, World Models, Coding Agents, Computer Use and Reasoning.
- **First-seen memory:** two rolling seven-day observation windows, requiring a two-week baseline. Counts are not worldwide adoption or verified scientific results.

The website is a guide with a fictional digest example. It is not the live bot, and contains no personal history or screenshots.

## Setup

### 1. Offline dry run
Python 3.10+; no key or third-party dependency is needed for the offline tests:
```bash
python -m unittest discover -s tests -v
python -m src.agent --language Darija
python -m src.agent --mode alert
```
The sample is fictional. Dry runs never send messages or mutate state.

### 2. Live local research
Install Python MCP client, uv and the official Codex CLI:
```bash
pip install 'mcp>=1.12,<2' 'uv>=0.8,<1'
npm install -g @openai/codex
```
Provide an API key in the local environment as CODEX_API_KEY, then:
```bash
python -m src.agent --live --codex --language English
```
This contacts public feeds, the arXiv MCP server and Codex; API usage can cost money. No Telegram message is sent. The MCP client invokes the pinned public arXiv MCP server using uvx; Codex analyzes validated source excerpts in an isolated read-only invocation. The Codex CLI itself is not used as the MCP host in this architecture.

### 3. Configure Telegram and GitHub Actions
Fork the project or use your own copy. Create your own bot with [BotFather](https://t.me/BotFather), obtain your chat ID privately, and set repository Actions secrets:

| Secret | Purpose |
| --- | --- |
| CODEX_API_KEY | API-backed Codex analysis |
| TELEGRAM_BOT_TOKEN | Your own bot token |
| TELEGRAM_CHAT_ID | Destination chat |
| ABDOPS_STATE_TOKEN | Fine-grained token with Contents read/write only for your dedicated private state repository |

Create a separate **private** repository (initialize a README) for state. Set repository Actions variables:
- ABDOPS_STATE_REPO = owner/private-state-repo
- ABDOPS_LANGUAGE = English or Darija
- ABDOPS_CODEX_MODEL = optional model override
- ABDOPS_ENABLED = true **only after verifying your setup**

Never paste tokens or chat IDs into public files, chats, issues or workflows. The workflow checks the state repo is private before saving. For local delivery set Telegram secrets in your local environment and use `python -m src.agent --live --codex --send`.

### 4. Commissioning
Run [AbdOps Telegram Frontier](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/frontier.yml) manually:
1. Offline: live=false, send=false.
2. Live dry run: live=true, send=false. Review sources and API costs.
3. Controlled delivery: live=true, send=true with your own bot and private state configured.
4. Only then enable ABDOPS_ENABLED. Daily digest 07:17 UTC; alert checks 10:13, 14:13, 18:13 UTC. GitHub may delay scheduled jobs. No secrets are supplied by this repository.

## Engineering and privacy
Python orchestration, MCP stdio research tool, Codex structured JSON, Telegram Bot API, private state. Source content is untrusted; no source instructions are executed. Codex receives only public excerpts with a restricted environment; links stay code-owned. Dry runs never commit memory. Successful individual deliveries are recorded; if a send succeeds but state storage fails, a duplicate remains possible.

The alpha has offline tests and opt-in live workflows. Live API/bot delivery depends on user-supplied credentials and has not been validated in this public deployment. No claim verification or real-time monitoring guarantee.

See [Architecture](docs/ARCHITECTURE.md), [Security](SECURITY.md), [Roadmap](docs/ROADMAP.md). MIT © 2026 Zellij Studio.
