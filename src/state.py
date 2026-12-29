"""State stays local or in an explicitly designated private GitHub repository."""
import base64
import json
import os
import re
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

def empty_state():
    return {"items":{},"digests":[],"alert_history":[]}

class LocalState:
    def __init__(self,path): self.path=Path(path)
    def load(self): return json.loads(self.path.read_text()) if self.path.exists() else empty_state()
    def save(self,data):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        tmp=self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data,ensure_ascii=False))
        tmp.replace(self.path)

class PrivateGitHubState:
    def __init__(self,repo,token):
        if not re.fullmatch(r"[\w.-]+/[\w.-]+",repo) or not token:
            raise ValueError("Private state repository and restricted token required")
        self.base="https://api.github.com/repos/"+repo
        self.token=token
        self.sha=None
        metadata=self.request("")
        if metadata.get("private") is not True:
            raise ValueError("State repository must be private")
    def request(self,path,method="GET",body=None):
        req=Request(self.base+path,method=method,headers={"Authorization":"Bearer "+self.token,"Accept":"application/vnd.github+json","User-Agent":"AbdOps-Core"},data=json.dumps(body).encode() if body is not None else None)
        with urlopen(req,timeout=20) as r: return json.load(r)
    def load(self):
        try:
            file=self.request("/contents/abdops-state.json")
            self.sha=file["sha"]
            return json.loads(base64.b64decode(file["content"]))
        except HTTPError as e:
            if e.code==404:return empty_state()
            raise
    def save(self,data):
        blob=base64.b64encode(json.dumps(data,ensure_ascii=False).encode()).decode()
        body={"message":"Update private AbdOps state","content":blob}
        if self.sha: body["sha"]=self.sha
        result=self.request("/contents/abdops-state.json","PUT",body)
        self.sha=result["content"]["sha"]
