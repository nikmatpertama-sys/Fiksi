#!/usr/bin/env python3
import json, sys, time, urllib.request, urllib.error, zipfile, io
from pathlib import Path
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
BASE="https://api.github.com"; REPO="nikmatpertama-sys/cerita-fiksi-render"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): return None
def call(method,path,body=None,raw=False):
    data=json.dumps(body).encode() if body is not None else None
    req=urllib.request.Request(BASE+path,data=data,method=method,headers={
        "Accept":"application/vnd.github+json","Content-Type":"application/json",
        "X-GitHub-Api-Version":"2022-11-28","User-Agent":"muse-custom-github"})
    add_surrogate_to_request(req,"custom.github",allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=180) as r:
            b=r.read(); return r.status,dict(r.headers),(b if raw else (json.loads(b) if b else {}))
    except urllib.error.HTTPError as e:
        b=e.read()
        if raw: return e.code,dict(e.headers),b
        try: return e.code,dict(e.headers),(json.loads(b) if b else {})
        except Exception: return e.code,dict(e.headers),{"message":b[:500].decode(errors="replace")}
cmd=sys.argv[1]
if cmd=="ls":
    s,h,b=call("GET",f"/repos/{REPO}/contents/{sys.argv[2]}?ref=main")
    print(s,[x.get("path") for x in b] if isinstance(b,list) else b)
elif cmd=="runs":
    s,h,b=call("GET",f"/repos/{REPO}/actions/workflows/render.yml/runs?per_page=5")
    for r in b.get("workflow_runs",[]): print(r["id"],r["status"],r["conclusion"],r["head_sha"][:7],r["created_at"],r["html_url"])
elif cmd=="dispatch":
    episode=sys.argv[2]
    s,h,b=call("POST",f"/repos/{REPO}/actions/workflows/render.yml/dispatches",
        {"ref":"main","inputs":{"mode":"animatic","merge_mode":"animatic","episode":episode,
        "composition":"Dontol2Anim","total_frames":"20014","chunk_frames":"225","still_frames":"0","only_chunk":""}})
    print("dispatch",s,b)
elif cmd=="progress":
    run=sys.argv[2]
    s,h,b=call("GET",f"/repos/{REPO}/actions/runs/{run}")
    print("run",run,b.get("status"),b.get("conclusion"),b.get("head_sha","")[:7])
    jobs=[]; page=1
    while True:
        s,h,b=call("GET",f"/repos/{REPO}/actions/runs/{run}/jobs?per_page=100&page={page}")
        js=b.get("jobs",[]); jobs+=js
        if len(js)<100: break
        page+=1
    chunk=[j for j in jobs if j["name"].startswith("animatic job")]
    done=sum(1 for j in chunk if j["status"]=="completed" and j["conclusion"]=="success")
    failed=[j["name"] for j in chunk if j["status"]=="completed" and j["conclusion"] not in ("success","skipped")]
    running=sum(1 for j in chunk if j["status"]=="in_progress")
    queued=sum(1 for j in chunk if j["status"] not in ("completed","in_progress"))
    others=[(j["name"],j["status"],j["conclusion"]) for j in jobs if not j["name"].startswith("animatic job")]
    print(f"animatic chunk selesai {done}/{len(chunk)} gagal {len(failed)} {failed} berjalan {running} antre {queued}")
    print("lain:",others)
elif cmd=="artifacts":
    run=sys.argv[2]
    s,h,b=call("GET",f"/repos/{REPO}/actions/runs/{run}/artifacts?per_page=100")
    for a in b.get("artifacts",[]): print(a["id"],a["name"],a["size_in_bytes"],a["expired"])
elif cmd=="download":
    run,aid,out=sys.argv[2],sys.argv[3],Path(sys.argv[4])
    s,h,b=call("GET",f"/repos/{REPO}/actions/artifacts/{aid}/zip",raw=True)
    print("download status",s,"bytes",len(b) if isinstance(b,bytes) else b)
    if s in (301,302,303,307,308):
        loc=h.get("Location") or h.get("location")
        # signed URL: tanpa Authorization
        with urllib.request.urlopen(loc,timeout=300) as r: b=r.read()
        print("signed bytes",len(b))
    z=zipfile.ZipFile(io.BytesIO(b)); print(z.namelist())
    for n in z.namelist():
        if n.endswith(".mp4"):
            out.parent.mkdir(parents=True,exist_ok=True); out.write_bytes(z.read(n)); print("saved",out,out.stat().st_size)
