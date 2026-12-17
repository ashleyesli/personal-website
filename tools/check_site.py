#!/usr/bin/env python3
"""Checks the built site in ./out for broken internal links and missing images.

Run:  python3 tools/check_site.py
Exits with an error listing every link or file reference that points nowhere.
"""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")

class Refs(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a: self.ids.add(a["id"])
        for k in ("href", "src"):
            if a.get(k): self.refs.append(a[k])

problems, pages = [], 0
for dp, _, files in os.walk(OUT):
    for f in files:
        path = os.path.join(dp, f)
        if f.endswith(".css"):
            for u in re.findall(r"url\(['\"]?([^'\")]+)", open(path).read()):
                if not re.match(r"^(data:|https?:|#)", u) and not os.path.exists(os.path.normpath(os.path.join(dp, urlsplit(u).path))):
                    problems.append(f"{os.path.relpath(path, OUT)}: missing {u}")
        if not f.endswith(".html"): continue
        pages += 1
        p = Refs(); p.feed(open(path).read())
        for r in p.refs:
            u = urlsplit(r)
            if u.scheme or r.startswith("//"): continue
            if not u.path:
                if u.fragment and u.fragment not in p.ids: problems.append(f"{os.path.relpath(path, OUT)}: no #{u.fragment} on page")
                continue
            target = os.path.normpath(os.path.join(dp, unquote(u.path)))
            if os.path.isdir(target): target = os.path.join(target, "index.html")
            if not os.path.exists(target): problems.append(f"{os.path.relpath(path, OUT)}: broken link {r}")

if problems:
    print("Problems found:\n  " + "\n  ".join(problems)); sys.exit(1)
print(f"Checked {pages} pages: no broken links or missing files.")
