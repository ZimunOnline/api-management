#!/usr/bin/env python3
"""Rebuild openapi/management.yaml from the live spec (management paths only)."""
import json, pathlib, re, urllib.request
import yaml  # pip install pyyaml

live = json.load(urllib.request.urlopen("https://api.zimun.online/openapi.json", timeout=30))
paths = {p: ops for p, ops in live["paths"].items() if p.startswith("/api/v1/manage/")}
if not paths:
    raise SystemExit("no management paths in the live spec")
used = set(re.findall(r"#/components/schemas/([\w.\-]+)", json.dumps(paths)))
while True:
    more = {m for k in used for m in re.findall(r"#/components/schemas/([\w.\-]+)",
            json.dumps(live["components"]["schemas"].get(k, {})))} - used
    if not more:
        break
    used |= more
out = {"openapi": live["openapi"],
       "info": {"title": "Zimun Management API", "version": live["info"]["version"],
                "description": "Management subset of the Zimun public API (https://api.zimun.online/openapi.json)."},
       "servers": [{"url": "https://api.zimun.online"}], "paths": paths,
       "components": {"schemas": {k: v for k, v in live["components"]["schemas"].items() if k in used}}}
ss = live["components"].get("securitySchemes")
if ss:
    ss = json.loads(json.dumps(ss))
    flow = ss["oauth_client_credentials"]["flows"]["clientCredentials"]
    flow["scopes"] = {k: v for k, v in flow["scopes"].items() if k.startswith("manage")}
    out["components"]["securitySchemes"] = ss
target = pathlib.Path(__file__).resolve().parent.parent / "openapi" / "management.yaml"
target.write_text(yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=110))
print(len(paths), "paths")
