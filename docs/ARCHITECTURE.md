# Architecture — AbdOps Core

```mermaid
flowchart LR
 A[Explicit public Atom collection] --> B[Validated records]
 J[Local JSON] --> B
 B --> C[Deduplicate HTTPS URLs]
 C --> D[Deterministic keyword classifier]
 D --> E[7-day / 14-day comparison]
 E --> F[CLI digest]
 E --> G[Browser workbench]
 G --> H[Human review / export]
```

Python modules: feeds.py (fixed two-source Atom adapter, byte limit, timeout, no redirects), core.py (validation, deduplication, classification, comparison), __main__.py (CLI). Browser engine independently implements the same basic rules; canonical URL handling can differ slightly across Python and browser parsers.

The comparison uses inclusive date windows: as-of minus six days through as-of; baseline as-of minus twenty through minus seven. Baseline count / 2 is the weekly comparator. Sources are user-supplied labels, not independent families verified by the engine. A keyword signal is not a credibility score. Items outside both windows are excluded.

Trust boundary: remote Atom is untrusted metadata; no HTML execution, no credentialed URLs, no arbitrary feed endpoints. Browser imports stay local and use textContent. External links open only on explicit click. The public demo does not represent live monitoring. The website has no analytics.
