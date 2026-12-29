"""Telegram-first frontier research bot. No personal data in the public repo."""
import argparse
import hashlib
import html
import json
import logging
import os
import re
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from urllib.request import Request,urlopen
from pathlib import Path
from src.signals import detect_signals,update_signal_history,classify,THEMES
from src.trends import evaluate_trend
from src.verification import evidence_summary
from src.alerts import select_alerts,format_alerts,local_day
from src.integrations import FEEDS,fetch_feed,collect_arxiv,codex_notes
from src.state import LocalState,PrivateGitHubState,empty_state

LOG=logging.getLogger("abdops")
def date_of(value):
    if not value:return None
    try:
        try: d=datetime.fromisoformat(str(value).replace("Z","+00:00"))
        except ValueError:d=parsedate_to_datetime(str(value))
        return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d.astimezone(timezone.utc)
    except (ValueError,TypeError,OverflowError):return None
def clean(value,size=500):
    return re.sub(r"\s+"," ",re.sub(r"<[^>]*>"," ",html.unescape(str(value or "")))).strip()[:size]
def canonical(url):
    try:
        p=urlsplit(str(url or "").strip())
        if p.scheme!="https" or not p.hostname or p.username or p.password or len(str(url))>700:return ""
        qs=[(k,v) for k,v in parse_qsl(p.query) if not k.lower().startswith("utm_") and k.lower() not in ("ref","fbclid","gclid")]
        return urlunsplit(("https",p.netloc.lower(),p.path.rstrip("/") or "/",urlencode(qs),""))
    except ValueError:return ""
def item(title,url,summary,source,kind,date=None,date_kind="published",location=""):
    url=canonical(url)
    if not title or not url:return None
    return {"id":hashlib.sha256(url.encode()).hexdigest()[:24],"title":clean(title,200),"url":url,"summary":clean(summary,1200),"source":clean(source,100),"kind":kind,"date":date.isoformat() if date else None,"date_kind":date_kind if date else "unknown","location":""}
def score(x,conf,now):
    body=(x["title"]+" "+x["summary"]).lower(); title=x["title"].lower()
    topics=conf["profile"]["topics"]
    hits=[k for k in topics if k in body]
    value=sum(topics[k]+(min(7,topics[k]//2) if k in title else 0) for k in hits)
    value+=3 if x["kind"]=="paper" else 2 if x["kind"]=="release" else 0
    d=date_of(x["date"]);age=(now-d).total_seconds()/86400 if d else None
    if age is not None:value+=5 if age<2 else 3 if age<7 else 1 if age<15 else 0
    return value,age
def choose(rows,state,conf,now):
    unique={x["id"]:x for x in rows}
    eligible=[]
    for x in unique.values():
        if x["kind"] not in ("paper","release","news") or state["items"].get(x["id"],{}).get("sent_at"):continue
        value,age=score(x,conf,now)
        if not classify(x) or age is None or not 0<=age<=conf["digest"]["max_age_days"] or value<conf["digest"]["min_score"]:continue
        eligible.append(dict(x,score=value))
    return sorted(eligible,key=lambda x:(x["score"],x["date"]),reverse=True)[:conf["digest"]["max_items"]]
def collect(now):
    rows=[]; successes=0
    for name,url in FEEDS.items():
        try:
            records=fetch_feed(url);successes+=1
            for r in records:
                link=canonical(r["url"])
                if not link:continue
                host=urlsplit(link).hostname
                if (url.startswith("https://github.com/") and host!="github.com") or (url.startswith("https://huggingface.co/") and host!="huggingface.co"):continue
                x=item(r["title"],link,r["summary"],name,"release" if host=="github.com" else "news",date_of(r["date"]))
                if x:rows.append(x)
            LOG.info("%s: %d entries",name,len(records))
        except Exception as e:LOG.warning("%s unavailable (%s)",name,type(e).__name__)
    try:
        records=collect_arxiv(now);successes+=1
        for r in records:
            x=item(r["title"],r["url"],r["summary"],"arXiv MCP","paper",date_of(r["date"]))
            if x:rows.append(x)
        LOG.info("arXiv MCP: %d papers",len(records))
    except Exception as e:LOG.warning("arXiv MCP unavailable (%s)",type(e).__name__)
    if not successes:raise RuntimeError("All sources failed")
    return list({x["id"]:x for x in rows}.values())
def render_item(x,note,index,language):
    why=note.get("why") or ("Review what changed in the method or interface and compare it with prior approaches." if language=="English" else "شوف شنو تبدل فالمنهج أو API وقارن مع القديم.")
    action=note.get("action") or ("Design a 20-minute experiment with a baseline, failure modes and a metric." if language=="English" else "جرّب 20 دقيقة: رسم Architecture، Failure Modes و Evals.")
    esc=html.escape
    return (f"<b>{index}. {esc(x['title'])}</b>\n{esc(x['kind'])} · {esc(x['source'])} · {x['date'][:10]}\n"
            f"🔍 {esc(evidence_summary(x))}\n💡 {esc(why)}\n🧪 {esc(action)}\n<a href=\"{esc(x['url'],quote=True)}\">Original source</a>")
def render_signals(signals,now,language):
    lines=["🧠 <b>ABDOPS TECH FRONTIER | "+now.date().isoformat()+"</b>","🔭 Emerging AI techniques · research · systems","", "<b>EARLY TECH SIGNALS — observations, not confirmed trends</b>"]
    for s in signals[:2]:
        t=s["trend"]
        lines += ["",f"<b>{html.escape(s['name'])}</b>",f"📊 {s['mention_count']} mentions · {s['sources_count']} sources · {s['new_count']} first-seen · {s['status']}",f"📈 {t['status']} (7d: {t['recent_first_seen']} vs prior 7d: {t['previous_first_seen']})"]
        if language!="English":lines += ["💡 "+html.escape(s["why"]),"🧪 "+html.escape(s["experiment"])]
        else:lines += ["🧪 Compare one method against a baseline and measure reliability."]
        for e in s["evidence"][:2]: lines.append(f'<a href="{html.escape(e["url"],quote=True)}">{html.escape(e["source"])} — {html.escape(e["title"][:75])}</a>')
    lines+=["","⚠️ Observed attention is not independent confirmation or a proven breakthrough."]
    return "\n".join(lines)
def telegram_send(message):
    token=os.environ.get("TELEGRAM_BOT_TOKEN","");chat=os.environ.get("TELEGRAM_CHAT_ID","")
    if not token or not chat:raise RuntimeError("Missing Telegram secrets")
    if len(message)>3900:raise ValueError("Telegram message exceeds bound")
    req=Request("https://api.telegram.org/bot"+token+"/sendMessage",headers={"Content-Type":"application/json"},data=json.dumps({"chat_id":chat,"text":message,"parse_mode":"HTML","link_preview_options":{"is_disabled":True}}).encode())
    try:
        with urlopen(req,timeout=20) as r:
            if not json.load(r).get("ok"):raise RuntimeError("Telegram rejected message")
    except Exception:raise RuntimeError("Telegram delivery failed; check credentials and connection") from None
def remember(state,x,now):
    stamp=now.isoformat()
    state["items"].setdefault(x["id"],{"first_seen":stamp}).update({"last_seen":stamp,"sent_at":stamp,"url":x["url"],"title":x["title"],"kind":x["kind"]})
def run(rows,store,conf,now,mode="digest",send=False,use_codex=False,language="English"):
    state=store.load()
    if mode=="alert":
        selected=select_alerts(rows,state,conf,now,score)
        notes=codex_notes(selected,language) if use_codex else {}
        messages=["🚨 <b>ABDOPS — TECH UPDATE</b>\nHigh-priority new item; not a verified breakthrough.\n\n"+render_item(x,notes.get(x["id"],{}),i,language) for i,x in enumerate(selected,1)]
        pairs=list(zip(selected,messages))
        if not send:return [m for _,m in pairs]
        for x,m in pairs:
            telegram_send(m); remember(state,x,now)
            state.setdefault("alert_history",[]).append({"sent_at":now.isoformat(),"day":local_day(now,conf["profile"]["timezone"]),"ids":[x["id"]]})
            store.save(state)
        return messages
    chosen=choose(rows,state,conf,now)
    signals=[s for s in detect_signals(rows,state,now) if s["new_count"]>0]
    for s in signals:s["trend"]=evaluate_trend(s["theme"],state,now)
    notes=codex_notes(chosen,language) if use_codex else {}
    header=render_signals(signals,now,language) if chosen or signals else ""
    messages=([header] if header else [])+[render_item(x,notes.get(x["id"],{}),i,language) for i,x in enumerate(chosen,1)]
    if not send:return messages
    if header:telegram_send(header)
    for x,m in zip(chosen,messages[1:]):
        telegram_send(m);remember(state,x,now);store.save(state)
    update_signal_history(state,rows,now)
    store.save(state)
    return messages
def main():
    parser=argparse.ArgumentParser(description="AbdOps Telegram-first technology research agent")
    parser.add_argument("--mode",choices=["digest","alert"],default="digest")
    parser.add_argument("--live",action="store_true",help="Collect real public sources and call arXiv MCP")
    parser.add_argument("--codex",action="store_true",help="Use API-backed Codex analysis")
    parser.add_argument("--send",action="store_true",help="Explicitly deliver to configured Telegram chat")
    parser.add_argument("--state",default=".abdops-state/memory.json")
    parser.add_argument("--language",choices=["English","Darija"],default=os.getenv("ABDOPS_LANGUAGE","English"))
    args=parser.parse_args()
    if args.send and not args.live:parser.error("--send requires --live; never send fixtures")
    now=datetime.now(timezone.utc)
    conf=json.loads(Path("config.example.json").read_text())
    if args.live:rows=collect(now)
    else:
        now=datetime(2026,1,1,12,tzinfo=timezone.utc)
        rows=[item("Synthetic agent runtime and MCP evaluation","https://example.com/fixture","A fictional tool-calling benchmark","Synthetic fixture","release",now-timedelta(hours=2))]
    store=PrivateGitHubState(os.environ["ABDOPS_STATE_REPO"],os.environ.get("ABDOPS_STATE_TOKEN","")) if args.live and os.getenv("GITHUB_ACTIONS")=="true" and (args.send or os.getenv("ABDOPS_STATE_REPO") and os.getenv("ABDOPS_STATE_TOKEN")) else LocalState(args.state)
    messages=run(rows,store,conf,now,args.mode,args.send,args.codex,args.language)
    if not args.send:
        print("\n\n".join(re.sub(r"<[^>]+>","",m) for m in messages) or "No qualifying new updates.")
    else:print(f"Telegram delivery completed: {len(messages)} messages; no content logged.")
if __name__=="__main__":
    logging.basicConfig(level=logging.INFO,format="%(levelname)s %(message)s")
    main()
