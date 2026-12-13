#!/usr/bin/env python3
"""Apply cloudflare/darksiliconlabs.com.json to Cloudflare (adds what's missing, never deletes).
Env: CLOUDFLARE_API_TOKEN (required), FORWARD_TO_EMAIL (optional), DRY_RUN=1 to only report.
The forwarding address is never printed: it is personal, and this repo and its logs are public."""
import json, os, sys, urllib.request, urllib.error

API = "https://api.cloudflare.com/client/v4"
TOKEN = os.environ.get("CLOUDFLARE_API_TOKEN", "").strip()
DRY = os.environ.get("DRY_RUN") == "1"
FWD = os.environ.get("FORWARD_TO_EMAIL", "").strip().lower()
cfg = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "cloudflare", "darksiliconlabs.com.json")))
problems = []

def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try: return json.load(e)
        except Exception: return {"success": False, "errors": [{"message": f"HTTP {e.code}"}]}

def ok(res, what):
    if res.get("success"): return True
    msg = "; ".join(str(e.get("message")) for e in res.get("errors", [])) or "unknown error"
    problems.append(f"{what}: {msg}"); print(f"FAIL {what}: {msg}"); return False

if not TOKEN: sys.exit("CLOUDFLARE_API_TOKEN secret is missing")
v = call("GET", "/user/tokens/verify")
if not ok(v, "token check"):
    # account-scoped tokens verify here instead
    v = call("GET", f"/accounts/{cfg['account_id']}/tokens/verify")
    if ok(v, "token check (account)"): problems.clear()
print("token:", v.get("result", {}).get("status", "?"))

z = call("GET", f"/zones?name={cfg['zone']}")
if not ok(z, "find zone") or not z["result"]: sys.exit(f"zone {cfg['zone']} not visible to this token: " + "; ".join(problems))
zid = z["result"][0]["id"]; print("zone:", cfg["zone"], "found")

# DNS: add missing records, fix the proxy flag; leave every other record alone.
have = call("GET", f"/zones/{zid}/dns_records?per_page=500")
if ok(have, "list DNS"):
    recs = have["result"]
    for want in cfg["dns_records"]:
        same = [r for r in recs if r["type"] == want["type"] and r["name"] == want["name"] and r["content"].rstrip(".") == want["content"]]
        if same:
            r = same[0]
            if r.get("proxied") != want["proxied"]:
                print(f"fix proxy {want['type']} {want['name']} -> {want['content']}")
                if not DRY: ok(call("PATCH", f"/zones/{zid}/dns_records/{r['id']}", {"proxied": want["proxied"]}), "fix proxy")
            else: print(f"ok   {want['type']} {want['name']} -> {want['content']}")
        else:
            print(f"add  {want['type']} {want['name']} -> {want['content']}")
            if not DRY: ok(call("POST", f"/zones/{zid}/dns_records", dict(want, ttl=1)), f"add {want['type']} {want['name']}")

# Email Routing: routing on, a verified destination, one rule per address.
st = call("GET", f"/zones/{zid}/email/routing")   # needs a settings permission the token doesn't have: info only
if st.get("success"):
    print("email routing:", "enabled" if st["result"].get("enabled") else "OFF", "/", st["result"].get("status"))
else:
    print("email routing status: not readable with this token (fine; it was turned on in the dashboard 2026-12-07)")
dest = call("GET", f"/accounts/{cfg['account_id']}/email/routing/addresses?per_page=50")
target = None
if ok(dest, "list destination addresses"):
    addrs = dest["result"]
    verified = [a for a in addrs if a.get("verified")]
    if FWD:
        mine = [a for a in addrs if a["email"].lower() == FWD]
        if not mine:
            print("adding the forwarding address as a destination - Cloudflare emails it a verification link")
            if not DRY: ok(call("POST", f"/accounts/{cfg['account_id']}/email/routing/addresses", {"email": FWD}), "add destination")
        elif not mine[0].get("verified"):
            print("forwarding address added but NOT VERIFIED yet: click the link in Cloudflare's email")
        else:
            target = FWD
    elif len(verified) == 1:
        target = verified[0]["email"]
    else:
        print(f"destination: {len(verified)} verified addresses on the account; set the FORWARD_TO_EMAIL secret to choose one")
    print("destination:", "verified" if target else "not ready")

rules = call("GET", f"/zones/{zid}/email/routing/rules?per_page=50")
if ok(rules, "list routing rules"):
    for local in cfg["email_forwarding"]["addresses"]:
        addr = f"{local}@{cfg['zone']}"
        existing = [r for r in rules["result"] if any(m.get("field") == "to" and m.get("value") == addr for m in r.get("matchers", []))]
        if existing:
            print(f"ok   rule {addr} ({'on' if existing[0].get('enabled') else 'OFF'})"); continue
        if not target:
            print(f"wait rule {addr}: no verified destination yet"); continue
        print(f"add  rule {addr} -> forwarding address")
        if not DRY:
            ok(call("POST", f"/zones/{zid}/email/routing/rules", {
                "name": f"{local} to owner", "enabled": True,
                "matchers": [{"type": "literal", "field": "to", "value": addr}],
                "actions": [{"type": "forward", "value": [target]}]}), f"add rule {addr}")

if problems:
    print("\nPROBLEMS:"); [print(" -", p) for p in problems]; sys.exit(1)
print("\nDONE" + (" (dry run, nothing changed)" if DRY else ""))
