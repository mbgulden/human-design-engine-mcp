"""Minimal stdlib MCP-over-SSE client for Human Design Engine.

Usage: HD_API_KEY=hd_... python3 python_sse.py
Lists tools, then calls lookup_gate (1 unit).
"""
import http.client, json, os, threading, time, urllib.request

KEY = os.environ["HD_API_KEY"]
AUTH = {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}
conn = http.client.HTTPSConnection("mcp.humandesignengine.com", timeout=30)
conn.request("GET", "/sse", headers=AUTH)
resp = conn.getresponse()
assert resp.status == 200, resp.status
events, endpoint = [], None

def read():
    ev = {}
    while True:
        line = resp.readline().decode().strip()
        if not line:
            if ev: events.append(ev); ev = {}
        elif line.startswith("event:"): ev["event"] = line[6:].strip()
        elif line.startswith("data:"): ev["data"] = line[5:].strip()

threading.Thread(target=read, daemon=True).start()
while not endpoint:
    endpoint = next((e["data"] for e in events if e.get("event") == "endpoint"), None)
    time.sleep(0.1)

def rpc(payload):
    req = urllib.request.Request("https://mcp.humandesignengine.com" + endpoint,
        data=json.dumps(payload).encode(), headers=AUTH, method="POST")
    urllib.request.urlopen(req, timeout=15).read()

rpc({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2024-11-05", "capabilities": {},
    "clientInfo": {"name": "example", "version": "0"}}})
rpc({"jsonrpc": "2.0", "method": "notifications/initialized"})
rpc({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
rpc({"jsonrpc": "2.0", "id": 3, "method": "tools/call",
     "params": {"name": "lookup_gate", "arguments": {"gate_number": 1}}})
time.sleep(3)
for e in events:
    if e.get("data", "").startswith("{"):
        d = json.loads(e["data"])
        if d.get("id") == 2: print("tools:", len(d["result"]["tools"]))
        if d.get("id") == 3: print(json.dumps(d["result"])[:400])
