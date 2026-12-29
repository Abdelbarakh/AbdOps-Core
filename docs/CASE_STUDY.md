# AbdOps Core — engineering case study

**Prepare source-linked technical discovery briefings from public metadata.**

[Portfolio case study](https://abdelbarakh.github.io/case-studies/abdops-core/) · [Public setup guide](https://abdelbarakh.github.io/AbdOps-Core/) · [Source at reviewed revision](https://github.com/Abdelbarakh/AbdOps-Core/tree/659d7078da674338632b4f6aca26bb646bab5be0)

## Problem and requirements

A developer following rapidly changing AI research and engineering releases needs a concise source-based briefing without equating early attention to validated scientific progress.

Collect public metadata, deduplicate, classify, compare observed windows, generate English digests and priority alerts, preserve private delivery state and support offline dry runs.

## Proposed solution and scope

A Python research pipeline orchestrated by GitHub Actions uses arXiv MCP and public feeds, deterministic text-based cues and optional Codex enrichment; Telegram delivery is opt-in.

Public GitHub Pages is a project guide, not a hosted bot. Offline CLI runs with fictional source data; live retrieval, API enrichment and Telegram require operator setup. The original personal instance is separate and not disclosed.

## My contribution — evidence and boundaries

The public repository is maintained under the Abdelbarakh account; reviewed commit history contains commits attributed to that account. The implementation and engineering records linked here are the verifiable portfolio contribution. The exact division of human-written, AI-assisted or other work is not independently established; no claim of sole authorship or enterprise deployment is made. [Commit history](https://github.com/Abdelbarakh/AbdOps-Core/commits/main) · [Reviewed source](https://github.com/Abdelbarakh/AbdOps-Core/tree/659d7078da674338632b4f6aca26bb646bab5be0).

## Architecture

**Stack:** Python · GitHub Actions · arXiv MCP · RSS/Atom · Telegram Bot API · optional Codex CLI.

```mermaid
flowchart LR
 A[Public feeds and arXiv MCP] --> B[Normalize rank deduplicate]
 B --> C[Evidence and trend observations]
 B -. optional .-> D[Codex notes]
 C --> E[Digest or alert]
 D --> E
 E --> F[Dry run or Telegram]
 F --> G[Private state if delivered]
```

[Detailed architecture](ARCHITECTURE.md)

## Key engineering decisions and alternatives

- Default deterministic analysis rather than requiring a paid API or copying ChatGPT sessions.
- Separate private delivery/history state from public repository.
- Source-linked metadata cues rather than asserting scientific verification; opt-in send and bounded alerts.

These are observable design tradeoffs from the implementation and documentation, not a reconstruction of undocumented historical decision meetings.

## Implementation and technical challenges

`src/agent.py` performs collection and rendering; `integrations.py` isolates MCP and optional Codex; `signals.py`, `trends.py`, `verification.py` and `alerts.py` derive descriptive observations; `state.py` rejects public remote state.

- Public feeds and arXiv MCP discovery; evidence cues and topic classification
- First-seen state, rolling observations, bounded priority alerts
- Offline fixture, optional model API enrichment and Telegram delivery

## Results and reproducibility

43 offline tests passed in CI on Python 3.10/3.12; compile and fixture CLI succeeded. No live arXiv/Codex/Telegram integration result or production usage metric is established.

Evidence: [Engineering workflow run](https://github.com/Abdelbarakh/AbdOps-Core/actions/runs/52440976280) · [Engineering details](ENGINEERING.md). These are scoped recorded results, not customer or production outcomes. A passing test does not prove security or complete application coverage. No claimed adoption, revenue or time savings.

To reproduce, clone the repository, use the reviewed revision above and execute from its root in an isolated environment. No private credentials or external sends are required for these checks.

```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests
python -m src.agent
```

The fixture CLI is offline; do not enable live sending for this verification.

## Known limitations and security considerations

Metadata coverage bounded; evidence cues are not scientific proof. Trend comparisons need 14 days. State-save failure after accepted delivery can cause repetition. No verified live external delivery, production SLA, or coverage percentage.

[Security policy](../SECURITY.md) · [Engineering checks](ENGINEERING.md)

## Future improvements

Commission live integrations with authorized credentials, evaluate source relevance independently, improve delivery reconciliation and validate trend benchmarks. These are proposed improvements, not shipped capabilities.

## Application evidence

[Reproducible fictional offline digest](EXAMPLE_DIGEST.md). No public application screenshot is available in this repository; a logo is not presented as an application screenshot, and the private bot is not shown.


## Portfolio QA snapshot — 29 December 2026

Reviewed commit [`0e22d42842fa`](https://github.com/Abdelbarakh/AbdOps-Core/commit/0e22d42842fa8554079942db5253e9fab42092b2). These are observed workflow outcomes for that commit, not a guarantee of current or production reliability.

- [Deploy project documentation](https://github.com/Abdelbarakh/AbdOps-Core/actions/runs/52546200029): **success**.
- [Engineering quality](https://github.com/Abdelbarakh/AbdOps-Core/actions/runs/52546199988): **success**.

Successful CI is evidence of the exercises actually covered by those jobs, not proof of production readiness.

[Portfolio case study](https://abdelbarakh.github.io/case-studies/abdops-core/) · [Engineering checks](ENGINEERING.md) · [Current Actions](https://github.com/Abdelbarakh/AbdOps-Core/actions)
