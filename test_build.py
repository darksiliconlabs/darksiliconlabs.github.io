#!/usr/bin/env python3
"""Automated self-test for BIZ-09 Studio Site Template."""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

def main():
    tmp = tempfile.mkdtemp(prefix="biz09_test_")
    try:
        # 1. Production build MUST reject unfilled placeholders in config.example.json
        r_fail = subprocess.run(
            [PY, os.path.join(ROOT, "build.py"), os.path.join(ROOT, "config.example.json"), "--out", os.path.join(tmp, "fail")],
            capture_output=True, text=True
        )
        assert r_fail.returncode != 0, "Expected placeholder guard to reject config.example.json without --allow-placeholders"

        # 2. Preview build with --allow-placeholders MUST succeed
        r_prev = subprocess.run(
            [PY, os.path.join(ROOT, "build.py"), os.path.join(ROOT, "config.example.json"), "--out", os.path.join(tmp, "prev"), "--allow-placeholders"],
            capture_output=True, text=True
        )
        assert r_prev.returncode == 0, f"Preview build failed: {r_prev.stderr}"

        # 3. XSS & safeUrl injection test (including protocol-relative //evil.com)
        with open(os.path.join(ROOT, "config.example.json"), "r", encoding="utf-8") as f:
            cfg = json.load(f)
        xss = '<img src=x onerror=alert(1)>"'
        cfg["brand_name"] = f"Slateway {xss}"
        cfg["llc_legal_name"] = "Slateway Labs LLC"
        cfg["business_address"] = "123 Main St, Suite 100, Boston, MA 02110"
        cfg["business_phone"] = "+1 (617) 555-0199"
        cfg["github_org_url"] = "//evil.example/hijack"
        cfg["apps"][0]["url"] = "javascript:alert(2)"
        cfg_path = os.path.join(tmp, "xss_config.json")
        with open(cfg_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f)

        dist = os.path.join(tmp, "dist")
        r_ok = subprocess.run([PY, os.path.join(ROOT, "build.py"), cfg_path, "--out", dist], capture_output=True, text=True)
        assert r_ok.returncode == 0, f"Production build failed: {r_ok.stderr}"

        for fname in ("index.html", "privacy.html", "terms.html"):
            txt = open(os.path.join(dist, fname), "r", encoding="utf-8").read()
            assert "<img src=x onerror=alert(1)>" not in txt, f"Unescaped XSS in {fname}!"
            assert "javascript:alert" not in txt, f"Unsafe javascript: URL survived in {fname}!"
            assert "//evil.example" not in txt, f"Protocol-relative URL survived in {fname}!"
            assert "Content-Security-Policy" in txt, f"Missing CSP in {fname}"
            assert "frame-ancestors" not in txt, f"Invalid meta CSP frame-ancestors in {fname}"
            assert " style=" not in txt, f"Inline style attribute violates style-src 'self' in {fname}"
            assert 'id="aboutBtn"' in txt and 'id="aboutDlg"' in txt, f"Missing About popup in {fname}"

        # 4. JS syntax check
        r_js = subprocess.run(["node", "--check", os.path.join(dist, "app.js")], capture_output=True, text=True)
        assert r_js.returncode == 0, f"app.js syntax error: {r_js.stderr}"

        # 5. Dark Silicon Labs config (pre-LLC, v1.4.0): must build for production, with no "LLC" claim,
        #    no address/phone rows, CNAME + robots.txt + sitemap.xml, OBD Clinic page, OG card, and About popup.
        dsl_cfg = os.path.join(ROOT, "config.darksiliconlabs.json")
        dsl_out = os.path.join(tmp, "dsl")
        r_dsl = subprocess.run([PY, os.path.join(ROOT, "build.py"), dsl_cfg, "--out", dsl_out], capture_output=True, text=True)
        assert r_dsl.returncode == 0, f"Dark Silicon Labs production build failed: {r_dsl.stderr}"
        for fname in ("index.html", "privacy.html", "terms.html", os.path.join("obd-clinic", "index.html")):
            txt = open(os.path.join(dsl_out, fname), "r", encoding="utf-8").read()
            assert "LLC" not in txt, f"'LLC' must not appear before the LLC exists ({fname})"
            assert "Business Address" not in txt and "Business Phone" not in txt, f"Empty contact rows rendered in {fname}"
            assert "support@darksiliconlabs.com" in txt and 'id="aboutDlg"' in txt
            assert "Build Time:</strong> 20" in txt, f"Build time not filled in {fname}"
            assert "Content-Security-Policy" in txt, f"Missing CSP in {fname}"
            assert " style=" not in txt, f"Inline style attribute violates style-src 'self' in {fname}"

        obd_html = open(os.path.join(dsl_out, "obd-clinic", "index.html"), "r", encoding="utf-8").read()
        assert "{{GOOGLE_GROUP_URL}}" in obd_html, "Missing {{GOOGLE_GROUP_URL}} placeholder on OBD Clinic page"
        assert "{{PLAY_OPTIN_URL}}" in obd_html, "Missing {{PLAY_OPTIN_URL}} placeholder on OBD Clinic page"
        assert "{{WEB_APP_URL}}" in obd_html, "Missing {{WEB_APP_URL}} placeholder on OBD Clinic page"
        assert "Vgate iCar Pro BLE" in obd_html and "OBDLink" in obd_html, "Missing adapter section on OBD Clinic page"
        assert "How It Works in 3 Simple Steps" in obd_html, "Missing 3-step guide on OBD Clinic page"
        assert "Built for Every Kind of Driver" in obd_html, "Missing 4-persona section on OBD Clinic page"
        assert "How OBD Clinic Compares" in obd_html, "Missing comparison table on OBD Clinic page"
        assert "Offline vs. Optional Account" in obd_html, "Missing offline/account/shop tier table on OBD Clinic page"
        assert "Trust, Privacy &amp; Permissions at a Glance" in obd_html, "Missing trust & permissions table on OBD Clinic page"
        assert "class=\"table-wrap\"" in obd_html, "Tables must be wrapped in responsive .table-wrap containers"
        assert "0x22" in obd_html and "ATCRA" in obd_html, "Missing DIY/hybrid technical proof points"
        assert "Mode 0A" in obd_html and "PDF Vehicle Health Report" in obd_html, "Missing used-car PPI & offline PDF hooks"
        assert "Shop Account" in obd_html and "3 different cars" in obd_html, "Missing shop account & daily limit disclosure"
        assert "closed-source" in obd_html and "Wi-Fi adapters" in obd_html, "Missing closed-source or Wi-Fi exclusion disclosure"
        assert "0 open GATT handles" in obd_html and "after 30 days" in obd_html, "Missing Bluetooth footprint or drive retention disclosure"
        assert "Open in Chrome" in obd_html and "Join group" in obd_html, "Missing Closed Beta bounce-trap protections"
        assert os.path.isfile(os.path.join(dsl_out, "assets", "og-card.svg")), "Missing assets/og-card.svg"
        assert os.path.isfile(os.path.join(dsl_out, "assets", "logo.svg")), "Missing assets/logo.svg"
        assert open(os.path.join(dsl_out, "CNAME")).read().strip() == "darksiliconlabs.com"
        assert "Sitemap: https://darksiliconlabs.com/sitemap.xml" in open(os.path.join(dsl_out, "robots.txt")).read()
        assert "https://darksiliconlabs.com/obd-clinic/" in open(os.path.join(dsl_out, "sitemap.xml")).read()

        print("ALL BIZ-09 v1.4.0 TESTS PASSED (placeholder guard, Dark Silicon Labs + OBD Clinic, persona upgrades, XSS/safeUrl, CSP, patent guardrail, About popup, node --check)!")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
