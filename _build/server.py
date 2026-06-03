#!/usr/bin/env python3
"""Minimal static server that avoids os.getcwd() (blocked in the preview sandbox).
Serves the mirrored site over HTTP so clean URLs (/about -> /about/index.html) work."""
import http.server, socketserver, functools

DIRECTORY = "/Users/xihuang/Desktop/Websites Files/BG Batiment/site"
PORT = 8787

Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIRECTORY)

class Server(socketserver.TCPServer):
    allow_reuse_address = True

with Server(("127.0.0.1", PORT), Handler) as httpd:
    print(f"serving {DIRECTORY} at http://127.0.0.1:{PORT}", flush=True)
    httpd.serve_forever()
