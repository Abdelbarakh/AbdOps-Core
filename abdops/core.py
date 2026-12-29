"""Pure, deterministic analysis; source metadata is not claim verification."""
from datetime import date, timedelta
from urllib.parse import urlsplit, urlunsplit

THEMES = {"Agents": ("agent", "tool calling", "orchestration"),
          "Memory": ("memory", "retrieval", "rag", "checkpoint"),
          "Evaluation": ("evaluation", "benchmark", "evals"),
          "Security": ("security", "sandbox", "guardrail"),
          "Models": ("model", "inference", "training")}

def normalize(records):
    if not isinstance(records, list) or len(records) > 5000:
        raise ValueError("Expected an array of at most 5,000 records")
    unique = {}
    for item in records:
        if not isinstance(item, dict):
            raise ValueError("Each record must be an object")
        fields = {}
        for key in ("title", "url", "date", "source", "summary"):
            value = item.get(key, "")
            if not isinstance(value, str) or len(value) > 4000:
                raise ValueError("Invalid field: " + key)
            fields[key] = value.strip()
        if not fields["title"] or not fields["source"]:
            raise ValueError("Title and source are required")
        d = date.fromisoformat(fields["date"])
        if d.isoformat() != fields["date"]:
            raise ValueError("Use YYYY-MM-DD dates")
        u = urlsplit(fields["url"])
        if u.scheme != "https" or not u.hostname or u.username or u.password:
            raise ValueError("Use HTTPS URLs without credentials")
        fields["url"] = urlunsplit((u.scheme, u.netloc.lower(), u.path, u.query, ""))
        body = (fields["title"] + " " + fields["summary"]).lower()
        fields["themes"] = [t for t, words in THEMES.items() if any(w in body for w in words)] or ["Other"]
        fields["evidence_cue"] = any(w in body for w in ("benchmark", "evaluation", "reproducible", "dataset"))
        previous = unique.get(fields["url"])
        if previous is None or fields["date"] > previous["date"]:
            unique[fields["url"]] = fields
    return sorted(unique.values(), key=lambda r: (r["date"], r["url"]), reverse=True)

def analyze(records, as_of):
    end = date.fromisoformat(as_of)
    items = normalize(records)
    recent = [r for r in items if end-timedelta(days=6) <= date.fromisoformat(r["date"]) <= end]
    baseline = [r for r in items if end-timedelta(days=20) <= date.fromisoformat(r["date"]) <= end-timedelta(days=7)]
    trends = []
    for theme in (*THEMES, "Other"):
        now = [r for r in recent if theme in r["themes"]]
        before = sum(theme in r["themes"] for r in baseline)
        trends.append({"theme": theme, "recent": len(now), "baseline": before,
                       "weekly_delta": len(now)-before/2, "sources": len({r["source"] for r in now})})
    return {"as_of": as_of, "records": recent, "baseline_count": len(baseline), "trends": trends}

def digest(report):
    lines = ["ABDOPS CORE | " + report["as_of"], "Source metadata and textual cues; not verified claims."]
    for r in report["records"]:
        lines += ["", r["title"], f'{r["source"]} | {r["date"]} | {", ".join(r["themes"])}',
                  "Evaluation cue: " + ("present" if r["evidence_cue"] else "not detected"), r["url"]]
    return "\n".join(lines)
