#!/usr/bin/env python3
"""Mirror electrical-wbs.webflow.io into ./site as a faithful, locally-served copy.

Strategy:
  - Crawl all internal pages, save each to <path>/index.html (root -> index.html).
  - Download the shared CSS to site/css/electrical.webflow.css
  - Download every image / svg / font asset to site/assets/<filename>
  - Keep the Webflow JS on the CDN (webpack chunk loader is hard to localise; the
    scripts are public, CORS-enabled, and carry the site-specific IX2 animation data).
  - Rewrite all CSS/asset URLs to local root-relative paths; strip the CSS SRI hash.
Outputs a manifest the rewrite step consumes.
"""
import os, re, json, sys, urllib.request, urllib.error
from collections import deque

BASE = "https://electrical-wbs.webflow.io"
HOST = "electrical-wbs.webflow.io"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

CDN_RE = re.compile(r'https://cdn\.prod\.website-files\.com/[^"\')\s]+')
CF_RE  = re.compile(r'https://d3e54v103j8qbb\.cloudfront\.net/[^"\')\s]+')

SEEDS = [
    "/", "/home-2", "/about", "/services", "/project", "/pricing", "/testimonial",
    "/blog", "/contact", "/faqs", "/privacy-policy",
    "/service/air-conditioning", "/service/heating-service", "/service/electrical-panels",
    "/blog/5-electrical-safety-tips-every-homeowner-should-know",
    "/blog/how-to-save-on-your-electricity-bill-with-energy-lighting",
    "/utility-pages/style-guide", "/utility-pages/instructions", "/utility-pages/licenses",
    "/utility-pages/changelog", "/utility-pages/link-in-bio", "/utility-pages/coming-soon",
    "/404", "/401",
]
MAX_PAGES = 80
ASSET_EXT = (".svg",".png",".jpg",".jpeg",".avif",".webp",".gif",".ico",
             ".woff",".woff2",".ttf",".otf",".css",".js",".pdf",".mp4",".json",".xml",".txt")

def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=45) as r:
        data = r.read()
    return data if binary else data.decode("utf-8", "replace")

def norm(path):
    # absolute same-host URL -> path
    if path.startswith("http://") or path.startswith("https://"):
        m = re.match(r'https?://([^/]+)(/.*)?$', path)
        if not m or m.group(1) != HOST:
            return None
        path = m.group(2) or "/"
    path = path.split("#")[0].split("?")[0]
    if not path.startswith("/"):
        return None
    if path != "/":
        path = path.rstrip("/")
    return path or "/"

def is_page(path):
    if path is None: return False
    low = path.lower()
    if low.startswith("//"): return False
    if any(low.endswith(e) for e in ASSET_EXT): return False
    return True

def page_to_file(path):
    if path == "/": return "index.html"
    return path.strip("/") + "/index.html"

def main():
    os.makedirs(SITE, exist_ok=True)
    pages = {}            # path -> html
    seen = set()
    q = deque(SEEDS)
    while q and len(pages) < MAX_PAGES:
        path = norm(q.popleft())
        if not is_page(path) or path in seen:
            continue
        seen.add(path)
        try:
            html = fetch(BASE + path)
        except urllib.error.HTTPError as e:
            # keep 404/401 pages (they return real templated bodies)
            if e.code in (404, 401) and e.fp is not None:
                html = e.fp.read().decode("utf-8", "replace")
            else:
                print(f"  ! {path} -> HTTP {e.code}"); continue
        except Exception as e:
            print(f"  ! {path} -> {e}"); continue
        pages[path] = html
        print(f"  page {path:60s} {len(html):>7d} B")
        for href in re.findall(r'href="([^"]+)"', html):
            np = norm(href)
            if is_page(np) and np not in seen:
                q.append(np)

    # write pages
    for path, html in pages.items():
        fp = os.path.join(SITE, page_to_file(path))
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(html)

    # collect all CDN/CF urls from pages
    urls = set()
    for html in pages.values():
        urls |= set(CDN_RE.findall(html))
        urls |= set(CF_RE.findall(html))

    # find the stylesheet url
    css_url = None
    for u in list(urls):
        if "/css/" in u and u.endswith(".css"):
            css_url = u
    if not css_url:
        print("!! could not find css url"); sys.exit(1)

    # download css, collect its urls too
    os.makedirs(os.path.join(SITE, "css"), exist_ok=True)
    css_text = fetch(css_url)
    urls |= set(CDN_RE.findall(css_text))
    urls |= set(CF_RE.findall(css_text))

    # classify -> assets (skip js and the css itself)
    assets = {}   # url -> filename
    coll = {}
    for u in sorted(urls):
        if u == css_url: continue
        if "/js/" in u or u.endswith(".js"): continue      # keep JS on CDN
        if "/css/" in u and u.endswith(".css"): continue
        fn = u.split("/")[-1].split("?")[0]
        if fn in coll and coll[fn] != u:
            # collision: prefix with short hash of folder
            folder = u.split("/")[-2]
            fn = folder[-6:] + "_" + fn
        coll[fn] = u
        assets[u] = fn

    os.makedirs(os.path.join(SITE, "assets"), exist_ok=True)
    ok = 0; fail = 0
    for u, fn in assets.items():
        dest = os.path.join(SITE, "assets", fn)
        try:
            data = fetch(u, binary=True)
            with open(dest, "wb") as f:
                f.write(data)
            ok += 1
        except Exception as e:
            fail += 1
            print(f"  ! asset {u} -> {e}")
    print(f"assets: {ok} ok, {fail} failed")

    # save raw css (rewrite happens in next step) + manifest
    with open(os.path.join(SITE, "css", "electrical.webflow.css"), "w", encoding="utf-8") as f:
        f.write(css_text)

    manifest = {
        "css_url": css_url,
        "assets": assets,           # url -> filename
        "pages": sorted(pages.keys()),
    }
    with open(os.path.join(ROOT, "_build", "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(f"\nDONE: {len(pages)} pages, {len(assets)} assets, css={css_url.split('/')[-1]}")

if __name__ == "__main__":
    main()
