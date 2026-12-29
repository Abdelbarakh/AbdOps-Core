# AbdOps Core — Telegram-first architecture

```mermaid
flowchart TD
 A[GitHub Actions schedule / manual] --> B[Python orchestration]
 C[arXiv MCP search] --> B
 D[Official public release / engineering feeds] --> B
 B --> E[Normalize, deduplicate, rank]
 F[(Private first-seen / sent state)] <--> E
 E --> G[Evidence cues and trend windows]
 E -. optional .-> H[Codex CLI / API structured notes]
 G --> I[Daily digest / important alert]
 H --> I
 I --> J[Telegram Bot API]
 J --> K[Successful delivery state update]
 K --> F
 L[GitHub Pages: public setup guide] -. documents .-> B
```

- `src/agent.py`: collection, ranking, digest construction, Telegram delivery, state orchestration.
- `src/integrations.py`: RSS/Atom, arXiv MCP stdio search, isolated Codex API-backed structured output.
- `src/signals.py`, `src/trends.py`, `src/verification.py`, `src/alerts.py`: original technical intelligence logic adapted for public use.
- `src/state.py`: local state or individually authorized private GitHub repository. Public source repository never stores personal monitoring state.
- `config.example.json`: generic technology topics and delivery limits, not personal preferences.
- `.github/workflows/frontier.yml`: daily digest, alerts, dry-run controls and opt-in production.

Trust boundary: source metadata is untrusted. MCP search runs a pinned public package with a limited environment; Codex uses structured schema, no Telegram or storage secrets, read-only isolated working directory. Links originate from source metadata, not Codex. Source words are not validated scientific claims. API calls can incur charges.

The arXiv connector is called by the Python MCP client. The default English digest uses deterministic topic-specific explanations and experiments. Codex/API enrichment is optional; the bot works without a model API key. The backend runs on GitHub Actions; the website is documentation only.
