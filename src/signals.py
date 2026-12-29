"""Emerging-signal radar: deterministic evidence grouping, no unsupported breakthroughs.

A signal is an observation of cross-source attention, NOT proof that a method works.
Inputs are RSS/API item metadata; titles and snippets remain untrusted data.
"""
import re
from datetime import datetime, timezone

THEMES = {
    "context-engineering": {
        "label": "Context Engineering / Compression",
        "pattern": r"\bcontext engineering\b|\bcontext (?:compression|compaction|management|caching|window|rot)\b|\battention sinks?\b",
        "why": "How agents organize and compress context without losing important information.",
        "experiment": "Design a three-layer context budget and compare accuracy against a baseline.",
    },
    "memory-systems": {
        "label": "Long-Term Agent Memory",
        "pattern": r"\blong[- ]term memory\b|\bepisodic memory\b|\bagent memory\b|\bmemory agents?\b|\bmemory (?:architecture|benchmark|systems?)\b|\blongmemeval\b|\bmem0\b",
        "why": "Cross-session memory and retrieval methods, including forgetting and conflicting updates.",
        "experiment": "Create five cases with updates and contradictions, then compare recall.",
    },
    "agent-runtime": {
        "label": "Agent Runtime / Orchestration",
        "pattern": r"\bagent(?:ic)? (?:runtime|framework|harness|orchestration|sdk|workflows?)\b|\bmulti[- ]agent\b|\bsub[- ]?agents?\b|\blanggraph\b|\bagent development kit\b|\bagents sdk\b",
        "why": "Changes to agent execution loops, state management and tool orchestration.",
        "experiment": "Sketch an agent state machine with failure, retry and escalation paths.",
    },
    "mcp-and-tools": {
        "label": "MCP / Agent Tool Protocols",
        "pattern": r"\bmodel context protocol\b|\bmcp\b|\btool (?:calling|use|protocol|integration)\b|\bfunction calling\b",
        "why": "How agents communicate with tools using structured, safe interfaces.",
        "experiment": "Write a tool contract with inputs, permissions and error handling.",
    },
    "spec-driven": {
        "label": "Spec-Driven & Coding Agents",
        "pattern": r"\bspec[- ]driven\b|\bspecification[- ]driven\b|\bdesign[- ]first\b|\bcoding agents?\b|\bsoftware engineering agents?\b",
        "why": "Specification-driven approaches using acceptance tests to guide agents.",
        "experiment": "Write a one-page specification and three acceptance tests; compare two approaches.",
    },
    "evals-and-benchmarks": {
        "label": "Agent Evals / Benchmarks",
        "pattern": r"\bagent (?:evaluation|evals?|benchmark|benchmarks|testing)\b|\bevaluating agents?\b|\bbenchmarking agents?\b|\bagentbench\b|\bgaia benchmark\b",
        "why": "Measure reliability and tool success instead of judging a polished demo.",
        "experiment": "Define a small dataset and measure success, cost and latency.",
    },
    "agent-security": {
        "label": "Agent Security / Prompt Injection",
        "pattern": r"\bprompt[- ]injection\b|\bagent(?:ic)? security\b|\btool hijack(?:ing)?\b|\bagentdojo\b|\bsandbox escape\b|\buntrusted tools?\b",
        "why": "Defensive techniques against prompt injection and unsafe tool use in agentic systems.",
        "experiment": "Design a trust boundary and three controlled adversarial test cases without running attacks.",
    },
    "computer-use": {
        "label": "Computer-Use / Browser Agents",
        "pattern": r"\bcomputer[- ]use\b|\bbrowser agents?\b|\bgui agents?\b|\bweb[- ]automation agents?\b",
        "why": "Agents interact dynamically with user interfaces, creating reliability and safety challenges.",
        "experiment": "Design a four-step UI task with a fallback for every step.",
    },
    "world-models": {
        "label": "World Models / Simulation",
        "pattern": r"\bworld models?\b|\bworld simulation\b|\binteractive world generation\b|\blearned simulators?\b",
        "why": "World models represent changes in an environment rather than only predicting text.",
        "experiment": "Specify state, actions and evaluation for a simple world-model experiment.",
    },
    "reasoning-and-planning": {
        "label": "Reasoning / Planning Agents",
        "pattern": r"\btest[- ]time compute\b|\binference[- ]time scaling\b|\breasoning agents?\b|\bagent planning\b|\bplanning agents?\b",
        "why": "Planning and reasoning strategies with accuracy–cost trade-offs.",
        "experiment": "Compare single-step and multi-step plans on three tasks.",
    },
}

PATTERNS = {key: re.compile(value["pattern"], re.IGNORECASE) for key, value in THEMES.items()}
MAX_EVIDENCE_DAYS = 10
MAX_HISTORY_DAYS = 45
MAX_HISTORY_PER_THEME = 160


def _date(value):
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return dt.astimezone(timezone.utc) if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except (TypeError, ValueError, OverflowError):
        return None


def classify(item):
    """Prefer titles; require an exact technical phrase (avoid generic 'AI' or 'agent')."""
    text = (item.get("title", "") + " " + item.get("summary", "")[:500]).lower()
    return [theme for theme, pattern in PATTERNS.items() if pattern.search(text)]


def _eligible(item, now):
    if item.get("kind") == "job":
        return False
    published = _date(item.get("date"))
    if not published:
        return False  # Unknown date cannot establish a NEW signal.
    age_days = (now - published).total_seconds() / 86400
    return -1 <= age_days <= MAX_EVIDENCE_DAYS


def _new_evidence(items, now):
    buckets = {theme: {} for theme in THEMES}
    for entry in items:
        if not _eligible(entry, now):
            continue
        uid = entry.get("id")
        if not uid:
            continue
        for theme in classify(entry):
            buckets[theme][uid] = {
                "id": uid,
                "source": entry.get("source", "unknown"),
                "kind": entry.get("kind", "unknown"),
                "date": entry.get("date", ""),
                "url": entry.get("url", ""),
                "title": entry.get("title", ""),
            }
    return buckets


def detect_signals(items, memory, now, limit=3):
    """Rank observed technical topics and attach grounded evidence.

    Labels represent attention in this limited source sample, never objective adoption
    or validated performance. On initial run, labels are baseline-only.
    """
    candidates = []
    buckets = _new_evidence(items, now)
    state = memory.get("signal_history", {})
    has_baseline = bool(memory.get("signal_baseline_at"))
    for theme, current in buckets.items():
        if not current:
            continue
        old_entries = state.get(theme, [])
        old_ids = {e.get("id") for e in old_entries}
        new = [e for e in current.values() if e["id"] not in old_ids]
        sources = {e["source"] for e in current.values()}
        recent_count = len(current)
        new_count = len(new)
        if not has_baseline:
            label = "Baseline (first observation)"
        elif len(sources) >= 2 and new_count >= 2:
            label = "Possible rising attention"
        elif new_count >= 1:
            label = "New technical updates"
        else:
            label = "Ongoing topic"
        # Multiple sources indicate independent *mentions*, not independent validation.
        attention = (min(recent_count, 6) * 2 +
                     min(len(sources), 4) * 4 +
                     min(new_count, 4) * 3)
        if label == "Ongoing topic":
            attention -= 6
        evidence = sorted(current.values(),
                          key=lambda e: (e["id"] in old_ids, e.get("date", "")),
                          reverse=False)
        evidence = sorted(evidence, key=lambda e: e.get("date", ""), reverse=True)
        # Show at most one example per source for diversity.
        unique = []
        seen_sources = set()
        for e in evidence:
            if e["source"] in seen_sources:
                continue
            unique.append(e)
            seen_sources.add(e["source"])
            if len(unique) == 3:
                break
        candidates.append({
            "theme": theme, "name": THEMES[theme]["label"], "status": label,
            "attention": attention, "mention_count": recent_count,
            "new_count": new_count, "sources_count": len(sources),
            "why": THEMES[theme]["why"], "experiment": THEMES[theme]["experiment"],
            "evidence": unique,
        })
    # Signal sections are for genuinely new attention after bootstrap.
    candidates.sort(key=lambda s: (s["status"] == "Ongoing topic",
                                    -s["attention"], -s["new_count"], s["theme"]))
    return candidates[:limit]


def update_signal_history(memory, items, now):
    """Commit a baseline after successful delivery; dry runs must not mutate history."""
    now_iso = now.astimezone(timezone.utc).isoformat()
    cutoff = now.timestamp() - MAX_HISTORY_DAYS * 86400
    state = memory.setdefault("signal_history", {})
    for theme, records in _new_evidence(items, now).items():
        existing = {r["id"]: r for r in state.get(theme, []) if r.get("id")}
        for entry in records.values():
            existing.setdefault(entry["id"], {
                "id": entry["id"], "source": entry["source"], "url": entry["url"],
                "observed_at": now_iso, "published_at": entry["date"],
            })
        kept = [e for e in existing.values()
                if (_date(e.get("observed_at")) is not None
                    and _date(e["observed_at"]).timestamp() >= cutoff)]
        kept.sort(key=lambda e: e["observed_at"], reverse=True)
        if kept:
            state[theme] = kept[:MAX_HISTORY_PER_THEME]
        else:
            state.pop(theme, None)
    memory.setdefault("signal_baseline_at", now_iso)
