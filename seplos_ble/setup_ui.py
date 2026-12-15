"""Supervisor ingress only. Never connect to or configure a candidate."""
import asyncio
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import threading

from picker import candidates


def page(found=None, error=False, configured=False):
    body = """<!doctype html><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>Seplos Bluetooth</title>
<style>body{font:16px/1.5 system-ui;max-width:38rem;margin:3rem auto;padding:0 1rem;color:#203343}
small{color:#526376}button{border:none;background:#006b83;color:white;border-radius:24px;padding:12px 20px;font:inherit;cursor:pointer}
li{padding:.7rem 0;overflow-wrap:anywhere}input{font:inherit;max-width:90%}h1{font-size:1.6rem}</style>
<small>Seplos V3 · Bluetooth</small><h1>Find your battery stack</h1>"""
    if configured:
        body += "<p>A stack is configured. Scanning leaves the saved name unchanged. A connected device may stop advertising.</p>"
    body += """<p>Disconnect the phone first. An eight-second scan lists nearby devices advertising FFF0.
Other products can share this service. Check the name against the Seplos app before copying it.</p>
<form method=post action="./" onsubmit="this.querySelector('button').disabled=true;this.querySelector('button').textContent='Scanning…'"><button>Scan nearby devices</button></form>"""
    if error:
        return body + "<p>Scan failed. Check the local Bluetooth adapter and retry.</p>"
    if found is None:
        return body
    if not found:
        return body + "<p>No matching advertisements. Check range and disconnect other readers.</p>"
    body += "<h2>Nearby candidates</h2><ul>"
    for name, count in found:
        safe = escape(name)
        if count > 1:
            body += f"<li>{safe} · Duplicate name, cannot distinguish these devices</li>"
        else:
            body += f'<li><input aria-label="Bluetooth name" readonly value="{safe}" onclick="this.select()"> <button type=button onclick="copyName(this)">Copy name</button></li>'
    return body + """</ul><p>Paste the name into Configuration → Bluetooth device name, save and restart.
Keep names private. They can contain serial numbers.</p>
<script>async function copyName(b){const el=b.previousElementSibling;el.select();
try{await navigator.clipboard.writeText(el.value);b.textContent='Copied'}catch{b.textContent='Copy selected text manually'}}</script>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        self.respond(False)

    def do_POST(self):
        self.respond(True)

    def respond(self, scan):
        if self.client_address[0] != "172.30.32.2":
            return self.send_error(403)
        if self.path.split("?")[0] != "/":
            return self.send_error(404)
        configured = bool(os.getenv("SEPLOS_NAME"))
        try:
            found = asyncio.run(candidates()) if scan else None
            data = page(found, configured=configured).encode()
        except Exception:
            data = page(error=True).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def start():
    server = HTTPServer(("0.0.0.0", 8099), Handler)
    if not os.getenv("SEPLOS_NAME"):
        print("Setup only. Open Web UI to find the Bluetooth name, save it in Configuration and restart.")
        server.serve_forever()
    else:
        threading.Thread(target=server.serve_forever, daemon=True).start()
