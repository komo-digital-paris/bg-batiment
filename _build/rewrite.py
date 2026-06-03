#!/usr/bin/env python3
"""Rewrite CDN asset/css URLs in the mirrored site to local root-relative paths.
JS stays on the CDN (left untouched). The CSS <link> is replaced with a clean
local tag (dropping the now-invalid SRI integrity hash)."""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
with open(os.path.join(ROOT, "_build", "manifest.json")) as f:
    M = json.load(f)

css_url = M["css_url"]
# url -> /assets/fn, longest URLs first so no substring clobbering
assets = sorted(M["assets"].items(), key=lambda kv: -len(kv[0]))
link_re = re.compile(r'<link href="' + re.escape(css_url) + r'"[^>]*>')
CLEAN_LINK = '<link href="/css/electrical.webflow.css" rel="stylesheet" type="text/css"/>'

def rewrite_html(text):
    text = link_re.sub(CLEAN_LINK, text)
    for url, fn in assets:
        text = text.replace(url, "/assets/" + fn)
    return text

def rewrite_css(text):
    for url, fn in assets:
        text = text.replace(url, "/assets/" + fn)
    return text

# rewrite css
css_path = os.path.join(SITE, "css", "electrical.webflow.css")
with open(css_path, encoding="utf-8") as f:
    css = f.read()
css = rewrite_css(css)
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)

# rewrite every html page
n = 0
for dirpath, _, files in os.walk(SITE):
    for name in files:
        if not name.endswith(".html"):
            continue
        fp = os.path.join(dirpath, name)
        with open(fp, encoding="utf-8") as f:
            html = f.read()
        html = rewrite_html(html)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(html)
        n += 1

# report leftovers (should be only JS script srcs + bare preconnect domain)
import subprocess
print(f"rewrote {n} html files + css")
print("\n-- remaining cdn.prod refs by kind across site (excluding /js/) --")
leftovers = {}
for dirpath, _, files in os.walk(SITE):
    for name in files:
        if not (name.endswith(".html") or name.endswith(".css")):
            continue
        fp = os.path.join(dirpath, name)
        with open(fp, encoding="utf-8") as f:
            t = f.read()
        for u in re.findall(r'https://cdn\.prod\.website-files\.com/[^"\')\s]+', t):
            if "/js/" in u:
                continue
            leftovers[u] = leftovers.get(u, 0) + 1
        for u in re.findall(r'https://d3e54v103j8qbb\.cloudfront\.net/[^"\')\s]+', t):
            if "/js/" in u:
                continue
            leftovers[u] = leftovers.get(u, 0) + 1
if leftovers:
    for u, c in sorted(leftovers.items()):
        print(f"  {c:>4}x  {u}")
else:
    print("  (none — all images/fonts/css localised)")
