#!/usr/bin/env python3
"""
screenshot_commit.py: captures each AI-attributed commit page on GitHub, showing the AI co-author.
Reads the unique commit hashes from evidence/ai-lines.tsv.
Usage: python3 tools/screenshot_commit.py OWNER/REPO [--limit 20] [--storage-state auth.json]
Private repos need a logged-in Playwright storage state (--storage-state).
Requires: pip install playwright && playwright install chromium
"""
import argparse, csv, datetime, pathlib
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("repo")
ap.add_argument("--limit", type=int, default=20)
ap.add_argument("--storage-state")
a = ap.parse_args()

rows = csv.DictReader((l for l in open("evidence/ai-lines.tsv") if not l.startswith("#")), delimiter="\t")
commits = list(dict.fromkeys(r["commit"] for r in rows))[: a.limit]
out = pathlib.Path("evidence/screenshots"); out.mkdir(parents=True, exist_ok=True)
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H%MZ")

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 900}, storage_state=a.storage_state)
    page = ctx.new_page()
    for h in commits:
        url = f"https://github.com/{a.repo}/commit/{h}"
        page.goto(url, wait_until="networkidle")
        f = out / f"{h[:12]}_{stamp}.png"
        page.screenshot(path=str(f), full_page=False)   # header shows authors + co-author avatars
        print(f"{f}\t{url}")
    b.close()
