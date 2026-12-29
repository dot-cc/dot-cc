#!/usr/bin/env python3
"""Pass/fail check of every page in the sitemap, on the files. Run before any pull request."""
import json, os, re, html, sys
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public"); D = "https://www.dot-cc.com"
urls = re.findall(r"<loc>([^<]+)", open(R + "/sitemap.xml").read()); bad = []; titles = {}
path = lambda u: R + u[len(D):].split("#")[0].split("?")[0] + ("index.html" if u.split("#")[0].endswith("/") else "")
if len(urls) != len(set(urls)): bad.append("sitemap has duplicates")
for u in urls:
    s = open(path(u), encoding="utf-8").read(); b = lambda m: bad.append(f"{u[len(D):]}: {m}")
    t = html.unescape(re.search(r"<title>(.*?)</title>", s).group(1)); d = html.unescape(re.search(r'name="description" content="([^"]*)', s).group(1))
    if t in titles: b("same title as " + titles[t])
    titles[t] = u
    if len(t) > 66 and "/ar/" not in u: b(f"title {len(t)}: {t}")
    if len(d) < 60: b(f"description {len(d)}")
    if len(re.findall(r"<h1[ >]", s)) != 1: b("h1 count")
    if f'rel="canonical" href="{u}"' not in s: b("canonical")
    if "noindex" in s: b("noindex")
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(j)
    for l, h in re.findall(r'hreflang="(en|ar)" href="([^"]+)"', s):
        if not os.path.exists(path(h)): b("hreflang " + h)
        elif f'href="{u}"' not in open(path(h), encoding="utf-8").read(): b("hreflang not returned by " + h)
    for h in set(re.findall(r'(?:href|src)="((?:https://www\.dot-cc\.com)?/[^"#?]*)', s)):
        h = h.replace(D, ""); f = R + h + ("index.html" if h.endswith("/") else "")
        if not os.path.exists(f): b("broken link " + h)
    if u != D + "/" and "/terms/" not in u:
        if "calendar.app.google" not in s and "creative-consultancy" not in u: b("no booking link")
        if "formsubmit.co" not in s: b("no form")
        if "/assets/site.js" not in s: b("no lead tracking")
# The files AI agents read must match the pages.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_agent_files as agents
for f, t in agents.files().items():
    if not os.path.exists(R + "/" + f) or open(R + "/" + f, encoding="utf-8").read() != t: bad.append(f"/{f}: older than the page, run tools/build_agent_files.py")
print(f"{len(urls)} pages, {len(bad)} problems"); print("\n".join(bad)); sys.exit(bool(bad))
