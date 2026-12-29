"""Transparent evidence checklist for feed metadata.

This module does NOT verify scientific claims. It checks only the provenance class,
explicit textual evidence cues and missing information in already-collected metadata.
Treat titles and excerpts as untrusted statements by their publishers.
"""
import re
from urllib.parse import urlsplit

_CUES = (
    ("benchmark", re.compile(r"\b(?:benchmark(?:s|ing)?|evaluation|evaluated|evals?|test set|metrics?)\b", re.I)),
    ("baseline_comparison", re.compile(r"\b(?:baseline|compared? (?:with|to)|versus|outperform(?:s|ed)?|ablation)\b|\bvs\.", re.I)),
    ("reproducibility_material", re.compile(r"\b(?:open[- ]source|source code|code released|code available|repository|dataset|reproducib(?:le|ility))\b", re.I)),
    ("limitations", re.compile(r"\b(?:limitations?|failure cases?|caveats?|uncertainty|failure modes?)\b", re.I)),
)

def publisher_family(item):
    """Source grouping: multiple feeds from one publisher are not independent proof."""
    try:
        p = urlsplit(item.get("url", ""))
        host = (p.hostname or "").lower().removeprefix("www.")
        if host == "github.com":
            parts = [v for v in p.path.split("/") if v]
            if len(parts) >= 2 and parts[0].lower() != "topics":
                return "github:" + parts[0].lower() + "/" + parts[1].lower()
        if host.endswith(".arxiv.org") or host == "arxiv.org":
            return "arxiv"
        if host.endswith(".github.blog") or host == "github.blog":
            return "github.blog"
        if host.endswith(".openai.com") or host == "openai.com":
            return "openai.com"
        return host or "unknown"
    except ValueError:
        return "unknown"


def evidence_audit(item):
    """Produce bounded, explicit assessment without interpreting any claim as true."""
    kind = item.get("kind", "")
    source_class = {
        "paper": "Preprint / paper feed (peer review not established)",
        "release": "Publisher or project release/update",
        "news": "Publisher or engineering news article",
        "job": "Job posting (not technical evidence)",
    }.get(kind, "Unclassified feed item")
    excerpt = (item.get("title", "") + " " + item.get("summary", "")[:500]).strip()
    cues = [name for name, pattern in _CUES if pattern.search(excerpt)]
    has_date = bool(item.get("date"))
    return {
        "id": item.get("id", ""),
        "url": item.get("url", ""),
        "publisher": publisher_family(item),
        "source_class": source_class,
        "source_date_present": has_date,
        "textual_cues": cues,
        "claim_verified": False,
        "note": "Cues are words in a source excerpt; benchmark quality, results and claims are NOT verified.",
        "questions": [
            "What exactly was measured, on which dataset and baseline?",
            "Is code/data available and can a result be reproduced?",
            "What failed or remained untested?",
        ],
    }


def evidence_summary(item):
    a = evidence_audit(item)
    if not a["source_date_present"]:
        return "Source date missing; novelty uncertain. Claims unchecked."
    if not a["textual_cues"]:
        return "Original source only; no explicit evaluation cues in the excerpt."
    names = ", ".join(a["textual_cues"][:3]).replace("_", " ")
    return "Source text mentions " + names + "; performance claims NOT independently verified."
