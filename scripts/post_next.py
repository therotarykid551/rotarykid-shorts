#!/usr/bin/env python3
"""Post the next queued Short: send the oldest video in queue/ to the Zapier webhook, then move it to posted/.

A video can carry a sidecar file with the same name and .json (title, description, tags, category_id, privacy_status).
Without one, the title is taken from the file name.
"""
import json, os, re, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "therotarykid551/rotarykid-shorts")
BRANCH = os.environ.get("BRANCH", "main")
HOOK = os.environ.get("ZAPIER_HOOK_URL", "").strip()
DRY = os.environ.get("DRY_RUN", "false").lower() == "true"

def order(p):
    m = re.match(r"(\d+)", p.name)
    return (int(m.group(1)) if m else 10**9, p.name)

videos = sorted(Path("queue").glob("*.mp4"), key=order)
if not videos:
    print("Queue is empty: nothing to post."); sys.exit(0)
if not HOOK:
    sys.exit("ZAPIER_HOOK_URL secret is missing (Settings > Secrets and variables > Actions).")

v = videos[0]
meta = {}
side = v.with_suffix(".json")
if side.exists():
    meta = json.loads(side.read_text(encoding="utf-8"))
url = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/" + urllib.parse.quote(v.as_posix())
payload = {"video_url": url, "dry_run": DRY, **meta}
if "title" not in payload:
    payload["title"] = re.sub(r"^\d+\s+", "", v.stem) + " #shorts"

req = urllib.request.Request(HOOK, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")
with urllib.request.urlopen(req, timeout=60) as r:
    body = r.read().decode()
    print("Zapier answered", r.status, body)
    if r.status >= 300:
        sys.exit("Webhook call failed")

if DRY:
    print("Dry run: video left in queue/."); sys.exit(0)

Path("posted").mkdir(exist_ok=True)
moves = [v] + ([side] if side.exists() else [])
for f in moves:
    subprocess.run(["git", "mv", str(f), f"posted/{f.name}"], check=True)
print("Sent to YouTube via Zapier:", payload["title"])
