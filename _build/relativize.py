#!/usr/bin/env python3
"""Convert all root-relative URLs (/css, /js, /assets) and internal page links
to RELATIVE paths so the site works under any root: the Claude preview panel,
file://, or any static server — not only when served from site/ as root.

  - per-page depth prefix ("" at root, "../" one level deep, "../../" two, …)
  - clean URLs (/about) -> explicit relative file links (about/index.html)
  - CSS url("/assets/..") -> url("../assets/..") (CSS lives in site/css/)
Idempotency note: run once on the absolute-path tree.
"""
import os, re

SITE = "site"

def depth_prefix(relpath):
    d = os.path.dirname(relpath)
    return "" if d == "" else "../" * (d.count("/") + 1)

def page_link(target, prefix):
    t = target.split("#")[0].split("?")[0].strip("/")
    frag = ""
    if "#" in target: frag = "#" + target.split("#", 1)[1]
    rel = "index.html" if t == "" else t + "/index.html"
    return prefix + rel + frag

n_html = 0
for dp, _, fs in os.walk(SITE):
    for name in fs:
        if not name.endswith(".html"):
            continue
        full = os.path.join(dp, name)
        rel = os.path.relpath(full, SITE)
        prefix = depth_prefix(rel)
        t = open(full, encoding="utf-8").read()

        # 1) local css/js/assets references -> relative
        t = t.replace('="/css/', '="' + prefix + 'css/')
        t = t.replace('="/js/',  '="' + prefix + 'js/')
        t = t.replace('="/assets/', '="' + prefix + 'assets/')
        t = t.replace(' /assets/', ' ' + prefix + 'assets/')   # srcset 2nd+ entries

        # 2) same-host absolute links -> relative page links
        t = re.sub(r'href="https://electrical-wbs\.webflow\.io(/[^"]*)?"',
                   lambda m: 'href="' + page_link(m.group(1) or "/", prefix) + '"', t)

        # 3) remaining root-relative links are page links -> relative file links
        t = re.sub(r'href="(/[^"]*)"',
                   lambda m: 'href="' + page_link(m.group(1), prefix) + '"', t)

        open(full, "w", encoding="utf-8").write(t)
        n_html += 1

# 4) CSS: url("/assets/..") -> url("../assets/..")  (only the real asset urls,
#    never the inner bytes of url("data:..base64,..") which never start with /assets)
n_css = 0
for css in ["site/css/electrical.webflow.css", "site/css/custom.css"]:
    if not os.path.exists(css):
        continue
    t = open(css, encoding="utf-8").read()
    t2 = t.replace('url("/assets/', 'url("../assets/').replace("url('/assets/", "url('../assets/").replace("url(/assets/", "url(../assets/")
    if t2 != t:
        open(css, "w", encoding="utf-8").write(t2)
        n_css += 1

print(f"relativized {n_html} html files, {n_css} css files")
