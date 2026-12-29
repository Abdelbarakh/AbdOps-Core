"""Explicit opt-in fixed public Atom endpoints. No private credentials."""
from urllib.request import build_opener, HTTPRedirectHandler, Request
from xml.etree import ElementTree as ET
import re

SOURCES = {"OpenAI Agents SDK": "https://github.com/openai/openai-agents-python/releases.atom",
           "LangGraph": "https://github.com/langchain-ai/langgraph/releases.atom"}
LIMIT = 2_000_000

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def parse_atom(raw, source):
    if len(raw) > LIMIT or re.search(br"<!\s*(DOCTYPE|ENTITY)", raw, re.I):
        raise ValueError("Unsafe or excessive XML")
    root = ET.fromstring(raw)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    rows = []
    for item in root.findall("a:entry", ns):
        link = next((x.get("href") for x in item.findall("a:link", ns) if x.get("rel", "alternate") == "alternate"), None)
        stamp = item.findtext("a:published", namespaces=ns) or item.findtext("a:updated", namespaces=ns)
        title = item.findtext("a:title", namespaces=ns)
        if link and stamp and title:
            rows.append(dict(title=title[:4000], url=link, date=stamp[:10], source=source, summary=""))
    return rows

def collect():
    opener = build_opener(NoRedirect())
    items = []
    for source, url in SOURCES.items():
        with opener.open(Request(url, headers={"User-Agent": "AbdOps-Core/0.1"}), timeout=15) as response:
            items.extend(parse_atom(response.read(LIMIT+1), source))
    return items
