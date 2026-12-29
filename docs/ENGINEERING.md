# Engineering quality — AbdOps Core

## Reproducible checks

```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests
python -m src.agent
```

The repository's [quality workflow](https://github.com/Abdelbarakh/AbdOps-Core/actions/workflows/engineering-quality.yml) runs a Python 3.10/3.12 matrix, offline tests, compilation, offline fixture CLI and a tracked-path guard for private/data/environment paths. See the [verified implementation CI run](https://github.com/Abdelbarakh/AbdOps-Core/actions/runs/52439682576). The local suite contains 43 passing tests as of v0.2.1-alpha.1.

| Test group | What it covers |
|---|---|
| `test_signals.py` | Topic recognition, freshness, unique IDs, first-seen baseline and history |
| `test_verification_trends.py` | Source families, textual evidence cues, timestamp windows and conservative trend labels |
| `test_alerts.py` | Freshness, score threshold, duplicate avoidance, per-run/day limits and message escaping |
| `test_bot.py` | Offline preview, mocked Telegram delivery, state behavior, public-state rejection, MCP response parsing, validated model notes and English default output |

## Evidence status

| Check | Status |
|---|---|
| Offline tests | 43 passing on local Python 3.12 |
| GitHub Actions quality | Verified successful on the v0.2.1-alpha.1 implementation |
| Static documentation deployment | Verified successful |
| Live arXiv MCP and feed collection | Not established by offline CI |
| Optional paid Codex enrichment | Not established by offline CI |
| Live Telegram delivery | Requires operator credentials and commissioning |
| Coverage %, dependency audit, penetration test | Not measured/reported |

A green CI badge means the configured checks succeeded, not that every external integration was tested or that the bot is live. Scheduled delivery remains opt-in.

## Operational safety

- Untrusted metadata is treated as data; links are source-owned.
- Default pipeline does not require OpenAI credentials; optional Codex uses a restricted process environment.
- Telegram and state credentials remain outside source; public state repositories are rejected.
- Dry runs never send or mutate durable state.
- Accepted delivery is recorded after send. A state-save failure after accepted delivery can cause a repeat.
- Evidence cues and observed activity are descriptive, not scientific verification.
