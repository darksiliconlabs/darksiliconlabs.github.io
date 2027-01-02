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

        # 5. Dark Silicon Labs config (pre-LLC, v1.6.0): must build for production, with no "LLC" claim,
        #    no address/phone rows, 0 raw {{...}} tokens in HTML, self-hosted video + poster, CNAME + robots.txt + sitemap.xml,
        #    OBD Clinic + Privacy pages, OG PNG card, JSON-LD, and About popup.
        dsl_cfg = os.path.join(ROOT, "config.darksiliconlabs.json")
        dsl_out = os.path.join(tmp, "dsl")
        r_dsl = subprocess.run([PY, os.path.join(ROOT, "build.py"), dsl_cfg, "--out", dsl_out], capture_output=True, text=True)
        assert r_dsl.returncode == 0, f"Dark Silicon Labs production build failed: {r_dsl.stderr}"

        # 5a. --strict-placeholders MUST reject unfilled {{...}} tokens in config during production deploy
        r_strict_fail = subprocess.run(
            [PY, os.path.join(ROOT, "build.py"), dsl_cfg, "--out", os.path.join(tmp, "dsl_strict"), "--strict-placeholders"],
            capture_output=True, text=True
        )
        assert r_strict_fail.returncode != 0, "Expected --strict-placeholders to reject unfilled {{...}} tokens"

        all_pages = (
            "index.html",
            "privacy.html",
            "terms.html",
            os.path.join("obd-clinic", "index.html"),
            os.path.join("obd-clinic", "privacy.html"),
        )
        descriptions = set()
        import re as _re
        mustache_re = _re.compile(r"\{\{[A-Z0-9_]+\}\}")
        for fname in all_pages:
            txt = open(os.path.join(dsl_out, fname), "r", encoding="utf-8").read()
            assert not mustache_re.search(txt), f"Raw {{{{...}}}} token leaked into rendered {fname}!"
            assert "LLC" not in txt, f"'LLC' must not appear before the LLC exists ({fname})"
            assert "Business Address" not in txt and "Business Phone" not in txt, f"Empty contact rows rendered in {fname}"
            assert "support@darksiliconlabs.com" in txt and 'id="aboutDlg"' in txt
            assert "Site Version:</strong> v1.6.0" in txt, f"Expected v1.6.0 in {fname}"
            assert "&copy; 2027 Dark Silicon Labs" in txt, f"Expected 2027 copyright year in {fname}"
            assert "Build Time:</strong> 20" in txt, f"Build time not filled in {fname}"
            assert "Content-Security-Policy" in txt, f"Missing CSP in {fname}"
            assert "media-src 'self'" in txt, f"Missing media-src 'self' in CSP ({fname})"
            assert " style=" not in txt, f"Inline style attribute violates style-src 'self' in {fname}"
            assert 'class="skip-link"' in txt, f"Missing skip-link in {fname}"
            assert 'id="main-content" tabindex="-1" class="wrap"' in txt, f"Missing main-content landmark in {fname}"
            assert '<link rel="canonical" href="https://darksiliconlabs.com/' in txt, f"Missing canonical in {fname}"
            assert '<meta property="og:url" content="https://darksiliconlabs.com/' in txt, f"Missing og:url in {fname}"
            assert 'https://darksiliconlabs.com/assets/og-card.png' in txt, f"OG image must be PNG in {fname}"
            assert 'og-card.svg' not in txt, f"OG image must not reference .svg in {fname}"
            assert 'href="#top"' in txt, f"Missing Back to top link in {fname}"
            assert "dsolovyo@gmail.com" not in txt and "dsolovyo-debug.github.io" not in txt, f"Personal leak in {fname}"
            m_desc = _re.search(r'<meta name="description" content="([^"]+)"', txt)
            assert m_desc, f"Missing meta description in {fname}"
            descriptions.add(m_desc.group(1))
        assert len(descriptions) == len(all_pages), f"Expected unique meta descriptions across all {len(all_pages)} pages, got {len(descriptions)}"

        # 5b. Validate JSON-LD on / and /obd-clinic/
        home_html = open(os.path.join(dsl_out, "index.html"), "r", encoding="utf-8").read()
        m_org = _re.search(r'<script type="application/ld\+json">(.*?)</script>', home_html)
        assert m_org, "Missing Organization JSON-LD on index.html"
        org_ld = json.loads(m_org.group(1))
        assert org_ld.get("@type") == "Organization", f"Unexpected JSON-LD type on home: {org_ld}"

        obd_html = open(os.path.join(dsl_out, "obd-clinic", "index.html"), "r", encoding="utf-8").read()
        m_app = _re.search(r'<script type="application/ld\+json">(.*?)</script>', obd_html)
        assert m_app, "Missing SoftwareApplication JSON-LD on obd-clinic/index.html"
        app_ld = json.loads(m_app.group(1))
        assert app_ld.get("@type") == "SoftwareApplication", f"Unexpected JSON-LD type on obd-clinic: {app_ld}"

        # Early-access fallbacks when {{...}} tokens are present in config (zero raw tokens in HTML)
        assert "mailto:support@darksiliconlabs.com?subject=OBD%20Clinic%20Closed%20Beta%20Access" in obd_html, "Missing Closed Beta mailto fallback"
        assert "Request Closed Beta Invite" in obd_html, "Missing Request Closed Beta Invite CTA"
        assert "Public self-signup link is being finalized" in obd_html, "Missing early-access inline note"
        assert "mailto:support@darksiliconlabs.com?subject=OBD%20Clinic%20Web%20App%20Access" in obd_html, "Missing Web App mailto fallback"
        assert "Web App (Chrome/Edge) &mdash; Request Access" in obd_html, "Missing Web App fallback button label"

        # Self-hosted 31s promo video showcase + quick-nav link
        assert 'href="#demo-video">Demo Video</a>' in obd_html, "Missing Demo Video link in quick-nav"
        assert 'class="video-showcase"' in obd_html, "Missing .video-showcase container"
        assert 'poster="/assets/video-poster.png"' in obd_html, "Missing video poster attribute"
        assert 'src="/assets/obd-clinic-promo-web.mp4"' in obd_html, "Missing self-hosted MP4 source"

        # 5b2. Live URLs mode: when real https:// URLs are provided, --strict-placeholders passes & live 2-step buttons render
        with open(dsl_cfg, "r", encoding="utf-8") as f:
            live_cfg = json.load(f)
        live_cfg["obd_clinic"]["google_group_url"] = "https://groups.google.com/g/obd-clinic-beta"
        live_cfg["obd_clinic"]["play_optin_url"] = "https://play.google.com/apps/testing/com.dmitry.obd2prolink"
        live_cfg["obd_clinic"]["web_app_url"] = "https://app.darksiliconlabs.com/"
        live_cfg_path = os.path.join(tmp, "live_dsl.json")
        with open(live_cfg_path, "w", encoding="utf-8") as f:
            json.dump(live_cfg, f)
        live_out = os.path.join(tmp, "dsl_live")
        r_live = subprocess.run(
            [PY, os.path.join(ROOT, "build.py"), live_cfg_path, "--out", live_out, "--strict-placeholders"],
            capture_output=True, text=True
        )
        assert r_live.returncode == 0, f"Expected live URLs + --strict-placeholders to succeed: {r_live.stderr}"
        live_obd_html = open(os.path.join(live_out, "obd-clinic", "index.html"), "r", encoding="utf-8").read()
        assert 'href="https://groups.google.com/g/obd-clinic-beta"' in live_obd_html, "Live Google Group URL not rendered"
        assert 'href="https://play.google.com/apps/testing/com.dmitry.obd2prolink"' in live_obd_html, "Live Play opt-in URL not rendered"
        assert 'href="https://app.darksiliconlabs.com/"' in live_obd_html, "Live Web App URL not rendered"
        assert "Join Google Group" in live_obd_html and "Opt In on Google Play" in live_obd_html, "Live 2-step button labels missing"
        assert 'class="quick-nav"' in obd_html, "Missing quick-nav bar on OBD Clinic page"
        assert obd_html.count('class="table-scroll-hint"') == 3, "Expected scroll hints on all 3 tables"
        assert "No Forced Subscription" in obd_html and "No Subscriptions" not in obd_html, "Must use 'No Forced Subscription'"
        assert "mailto:reports@darksiliconlabs.com" not in obd_html, "reports@ must not be a beta feedback mailto"
        assert "LexisNexis" in obd_html and "Verisk" in obd_html, "Missing Zero Insurance / Data-Broker Guarantee"
        assert "com.dmitry.obd2prolink" in obd_html, "Missing Play package ID FAQ"
        assert 'href="privacy.html"' in obd_html and 'href="privacy.html#delete-account"' in obd_html, "Missing OBD Clinic privacy policy links"
        assert "Vgate iCar Pro BLE" in obd_html and "OBDLink" in obd_html, "Missing adapter section on OBD Clinic page"
        assert "How It Works in 3 Simple Steps" in obd_html, "Missing 3-step guide on OBD Clinic page"
        assert "Built for Every Kind of Driver" in obd_html, "Missing 4-persona section on OBD Clinic page"
        assert "How OBD Clinic Compares" in obd_html, "Missing comparison table on OBD Clinic page"
        assert "Offline vs. Optional Account" in obd_html, "Missing offline/account/shop tier table on OBD Clinic page"
        assert "Trust, Privacy &amp; Permissions at a Glance" in obd_html, "Missing trust & permissions table on OBD Clinic page"
        assert 'class="table-wrap"' in obd_html, "Tables must be wrapped in responsive .table-wrap containers"
        assert "0x22" in obd_html and "ATCRA" in obd_html, "Missing DIY/hybrid technical proof points"
        assert "Mode 0A" in obd_html and "PDF Vehicle Health Report" in obd_html, "Missing used-car PPI & offline PDF hooks"
        assert "Shop Account" in obd_html and "3 different cars" in obd_html, "Missing shop account & daily limit disclosure"
        assert "closed-source" in obd_html and "Wi-Fi adapters" in obd_html, "Missing closed-source or Wi-Fi exclusion disclosure"
        assert "0 open GATT handles" in obd_html and "after 30 days" in obd_html, "Missing Bluetooth footprint or drive retention disclosure"
        assert "Open in Chrome" in obd_html and "Join group" in obd_html, "Missing Closed Beta bounce-trap protections"

        obd_priv = open(os.path.join(dsl_out, "obd-clinic", "privacy.html"), "r", encoding="utf-8").read()
        assert 'id="delete-account"' in obd_priv, "Missing #delete-account anchor in obd-clinic/privacy.html"
        assert "Supabase" in obd_priv and "Google Gemini API" in obd_priv and "Resend" in obd_priv and "NHTSA" in obd_priv
        assert "30 days" in obd_priv and "LexisNexis" in obd_priv and "legal@darksiliconlabs.com" in obd_priv

        # 5c. Expanded patent guardrail must catch subtle patent-risk phrases
        pat_cfg = dict(cfg)
        pat_cfg["tagline"] = "Shows verified fixes and top fixes by repair score."
        pat_cfg_path = os.path.join(tmp, "patent_fail.json")
        with open(pat_cfg_path, "w", encoding="utf-8") as f:
            json.dump(pat_cfg, f)
        r_pat = subprocess.run([PY, os.path.join(ROOT, "build.py"), pat_cfg_path, "--out", os.path.join(tmp, "pat_out")], capture_output=True, text=True)
        assert r_pat.returncode != 0, "Expected expanded patent_pat to reject 'verified fixes' / 'top fixes'"

        # 5d. Verify og-card.png (1200x630), video-poster.png (1280x720), and obd-clinic-promo-web.mp4 exist in dist/assets/
        og_png = os.path.join(dsl_out, "assets", "og-card.png")
        assert os.path.isfile(og_png), "Missing assets/og-card.png"
        with open(og_png, "rb") as f:
            hdr = f.read(24)
        assert hdr[:8] == b"\x89PNG\r\n\x1a\n", "og-card.png is not a valid PNG"
        w = int.from_bytes(hdr[16:20], "big")
        h = int.from_bytes(hdr[20:24], "big")
        assert (w, h) == (1200, 630), f"Expected og-card.png to be 1200x630, got {w}x{h}"

        poster_png = os.path.join(dsl_out, "assets", "video-poster.png")
        assert os.path.isfile(poster_png), "Missing assets/video-poster.png"
        with open(poster_png, "rb") as f:
            phdr = f.read(24)
        assert phdr[:8] == b"\x89PNG\r\n\x1a\n", "video-poster.png is not a valid PNG"
        pw = int.from_bytes(phdr[16:20], "big")
        ph = int.from_bytes(phdr[20:24], "big")
        assert (pw, ph) == (1280, 720), f"Expected video-poster.png to be 1280x720, got {pw}x{ph}"

        promo_mp4 = os.path.join(dsl_out, "assets", "obd-clinic-promo-web.mp4")
        assert os.path.isfile(promo_mp4), "Missing assets/obd-clinic-promo-web.mp4"
        assert os.path.getsize(promo_mp4) > 500_000, "obd-clinic-promo-web.mp4 looks unexpectedly small"

        assert os.path.isfile(os.path.join(dsl_out, "assets", "logo.svg")), "Missing assets/logo.svg"
        assert open(os.path.join(dsl_out, "CNAME")).read().strip() == "darksiliconlabs.com"
        assert "Sitemap: https://darksiliconlabs.com/sitemap.xml" in open(os.path.join(dsl_out, "robots.txt")).read()
        sitemap_txt = open(os.path.join(dsl_out, "sitemap.xml")).read()
        assert "https://darksiliconlabs.com/obd-clinic/" in sitemap_txt
        assert "https://darksiliconlabs.com/obd-clinic/privacy.html" in sitemap_txt
        assert "<lastmod>" in sitemap_txt

        print("ALL BIZ-09 v1.6.0 TESTS PASSED (placeholder guard + --strict-placeholders, zero raw {{...}} in HTML, Early-Access fallbacks + Live URL mode, self-hosted 720p promo video + poster, media-src CSP, Dark Silicon Labs + OBD Clinic + Privacy, OG PNG 1200x630, canonical/JSON-LD, A11y/UX, red-team FAQs, XSS/safeUrl, expanded patent guardrail, About popup, node --check)!")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
