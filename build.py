#!/usr/bin/env python3
"""Build static LLC studio website (index.html, privacy.html, terms.html) from config.json.

Usage:
  python3 build.py config.json [--out dist] [--allow-placeholders]
"""
import argparse
import html
import json
import os
import re
import shutil
import sys

CSP = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'; form-action 'self'"

def esc(val):
    return html.escape(str(val or ""), quote=True)

def safe_url(url):
    s = str(url or "").strip()
    if s == "#" or (s.startswith("/") and not s.startswith("//")) or s.startswith("https://") or s.startswith("mailto:"):
        return esc(s)
    return "#"

def brand_initials(name):
    cleaned = re.sub(r"[^A-Za-z0-9 ]+", "", str(name or "")).strip()
    parts = [p for p in cleaned.split() if p]
    if len(parts) >= 2:
        return esc((parts[0][0] + parts[1][0]).upper())
    if parts:
        return esc(parts[0][:2].upper())
    return "SL"

def shell_page(cfg, title, body_html):
    brand = esc(cfg["brand_name"])
    llc = esc(cfg["llc_legal_name"])
    ver = esc(cfg.get("version", "1.0.0"))
    bdate = esc(cfg.get("build_date", ""))
    btime = esc(cfg.get("build_time_et", ""))
    initials = brand_initials(cfg["brand_name"])
    year = esc(str(cfg.get("effective_date", "2026"))[:4])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP}">
  <meta name="referrer" content="no-referrer">
  <title>{esc(title)} — {brand}</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header>
    <div class="wrap nav">
      <button id="aboutBtn" class="brand-btn" type="button" aria-label="About {brand}">
        <span class="brand-mark" aria-hidden="true">{initials}</span>
        <span>{brand}</span>
      </button>
      <nav aria-label="Primary">
        <ul>
          <li><a href="index.html">Apps</a></li>
          <li><a href="privacy.html">Privacy Policy</a></li>
          <li><a href="terms.html">Terms of Service</a></li>
          <li><a href="index.html#contact">Contact</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main class="wrap">
{body_html}
  </main>

  <footer>
    <div class="wrap footer-row">
      <div>&copy; {year} {llc}. All rights reserved.</div>
      <div>
        <a href="privacy.html">Privacy Policy</a> &middot;
        <a href="terms.html">Terms of Service</a> &middot;
        <a href="mailto:{esc(cfg['support_email'])}">{esc(cfg['support_email'])}</a>
      </div>
    </div>
  </footer>

  <dialog id="aboutDlg" aria-labelledby="aboutTitle">
    <h2 id="aboutTitle">About {brand}</h2>
    <p><strong>Publisher:</strong> {llc}</p>
    <p><strong>Site Version:</strong> v{ver}</p>
    <p><strong>Build Date:</strong> {bdate}</p>
    <p><strong>Build Time:</strong> {btime}</p>
    <p class="about-note">Static zero-CDN site. No third-party tracking scripts or cookies.</p>
    <button id="aboutClose" class="dlg-close" type="button">Close</button>
  </dialog>
  <script src="app.js"></script>
</body>
</html>
"""

def build_index(cfg):
    cards = []
    for app in cfg.get("apps", []):
        link_html = ""
        if app.get("url") and app["url"] != "#":
            link_html = f'<a href="{safe_url(app["url"])}" rel="noopener noreferrer">Learn more &rarr;</a>'
        cards.append(f"""      <article class="card">
        <div class="badges">
          <span class="badge">{esc(app.get("category", ""))}</span>
          <span class="badge">{esc(app.get("platform", ""))}</span>
          <span class="badge">{esc(app.get("status", ""))}</span>
        </div>
        <h3>{esc(app.get("name", ""))}</h3>
        <p>{esc(app.get("summary", ""))}</p>
        {link_html}
      </article>""")
    cards_html = "\n".join(cards)
    gh_line = ""
    phone_line = f'<p><strong>Business Phone:</strong> {esc(cfg["business_phone"])}</p>' if cfg.get("business_phone") else ""
    addr_line = f'<p><strong>Business Address:</strong> {esc(cfg["business_address"])}</p>' if cfg.get("business_address") else ""
    gh_safe = safe_url(cfg.get("github_org_url", ""))
    if gh_safe != "#":
        gh_line = f'<p><strong>GitHub:</strong> <a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a></p>'
    body = f"""    <section class="hero">
      <h1>{esc(cfg["brand_name"])}</h1>
      <p>{esc(cfg["tagline"])}</p>
    </section>

    <h2 class="section-title">Applications &amp; Tools</h2>
    <section class="grid">
{cards_html}
    </section>

    <h2 id="contact" class="section-title">Support &amp; Business Contact</h2>
    <section class="contact-box">
      <p><strong>Publisher:</strong> {esc(cfg["llc_legal_name"])}</p>
      <p><strong>Support Email:</strong> <a href="mailto:{esc(cfg['support_email'])}">{esc(cfg["support_email"])}</a></p>
      <p><strong>Legal &amp; Privacy:</strong> <a href="mailto:{esc(cfg['legal_email'])}">{esc(cfg["legal_email"])}</a></p>
      {phone_line}
      {addr_line}
      {gh_line}
    </section>"""
    return shell_page(cfg, "Home", body)

def build_privacy(cfg):
    llc = esc(cfg["llc_legal_name"])
    eff = esc(cfg["effective_date"])
    sup = esc(cfg["support_email"])
    leg = esc(cfg["legal_email"])
    addr = esc(cfg["business_address"])
    body = f"""    <article class="legal-doc">
      <h1>Privacy Policy</h1>
      <p class="meta"><strong>Effective Date:</strong> {eff} &middot; <strong>Publisher:</strong> {llc}</p>

      <p>{llc} ("we," "us," or "our") builds privacy-first mobile and web software. This Privacy Policy explains how our applications and websites handle information.</p>

      <h2>1. Local-First Design &amp; Data We Do Not Collect</h2>
      <ul>
        <li><strong>On-device processing where possible:</strong> Many of our utilities (including browser-based calculators, tax estimators, and local diagnostic apps) process your inputs directly on your device.</li>
        <li><strong>No sale of personal data:</strong> We do not sell, rent, or trade personal information to third parties or data brokers.</li>
        <li><strong>No third-party ad trackers:</strong> Our studio website and offline apps do not embed third-party advertising networks or behavioral tracking pixels.</li>
      </ul>

      <h2>2. This Website and Each App</h2>
      <ul>
        <li><strong>This website:</strong> has no cookies, analytics or tracking scripts. It is hosted on GitHub Pages, and GitHub may log visitors' IP addresses for security under the GitHub Privacy Statement.</li>
        <li><strong>Each app:</strong> has its own privacy notice, shown in the app or on its store listing, that lists exactly what that app collects, why, and where it is sent. Where an app's notice differs from this page, the app's notice applies to that app.</li>
        <li><strong>Paid features:</strong> if an app offers paid plans, billing is handled by Google Play or another store under its own privacy policy.</li>
      </ul>

      <h2>3. Data Retention &amp; Deletion</h2>
      <p>Data stored locally on your phone or browser remains under your control and can be cleared at any time via in-app reset controls or by uninstalling the app. For any account or support-email records you have sent us, email <a href="mailto:{leg}">{leg}</a> to request access or deletion.</p>

      <h2>4. Children's Privacy</h2>
      <p>Our applications are not directed to children under 13, and we do not knowingly collect personal information from children.</p>

      <h2>5. Contact Us</h2>
      <p>{llc}<br>{addr + "<br>" if addr else ""}Privacy &amp; Legal: <a href="mailto:{leg}">{leg}</a><br>Support: <a href="mailto:{sup}">{sup}</a></p>
    </article>"""
    return shell_page(cfg, "Privacy Policy", body)

def build_terms(cfg):
    llc = esc(cfg["llc_legal_name"])
    eff = esc(cfg["effective_date"])
    leg = esc(cfg["legal_email"])
    state = esc(cfg["governing_state"])
    body = f"""    <article class="legal-doc">
      <h1>Terms of Service</h1>
      <p class="meta"><strong>Effective Date:</strong> {eff} &middot; <strong>Publisher:</strong> {llc}</p>

      <p>By downloading, accessing, or using software or websites published by {llc}, you agree to these Terms of Service.</p>

      <h2>1. License</h2>
      <p>We grant you a limited, non-exclusive, non-transferable, revocable license to use our applications and websites for lawful personal or internal business purposes.</p>

      <h2>2. Informational &amp; Tool Disclaimers</h2>
      <ul>
        <li><strong>Financial, Tax &amp; Portfolio Tools:</strong> Calculations and estimates are provided for informational and planning purposes only and do not constitute tax, legal, accounting, or investment advice. Verify results with official government forms or a qualified professional.</li>
        <li><strong>Automotive Diagnostics:</strong> Diagnostic data is informational; never operate a mobile device while driving, and consult a certified mechanic for safety-critical repairs.</li>
        <li><strong>Medical / Pharmaceutical History Reference:</strong> Historical and educational drug information is not medical advice and must not replace guidance from a licensed healthcare provider.</li>
      </ul>

      <h2>3. Subscriptions &amp; Billing</h2>
      <p>Where optional paid plans are offered through Google Play or another store, billing, renewals, and cancellations are governed by the applicable store's terms.</p>

      <h2>4. Disclaimer of Warranties &amp; Limitation of Liability</h2>
      <p>All software and content are provided "AS IS" and "AS AVAILABLE" without warranties of any kind. To the maximum extent permitted by law, {llc} shall not be liable for indirect, incidental, special, or consequential damages arising from your use of our software.</p>

      <h2>5. Governing Law &amp; Contact</h2>
      <p>These Terms are governed by the laws of the {state}, without regard to conflict-of-law principles. Questions may be directed to <a href="mailto:{leg}">{leg}</a>.</p>
    </article>"""
    return shell_page(cfg, "Terms of Service", body)

def check_privacy_and_placeholders(dist_dir, allow_placeholders):
    # Ensure no placeholder brackets, external CDNs, inline styles, or personal github.io/owner leaks exist
    placeholder_pat = re.compile(r"\[(?:STUDIO_NAME|CMRA STREET ADDRESS|BUSINESS PHONE)|\+1 \(000\) 000-0000")
    cdn_pat = re.compile(r"https?://(?:fonts\.googleapis\.com|cdn\.jsdelivr\.net|unpkg\.com|cdnjs\.cloudflare\.com)")
    personal_leak_pat = re.compile(r"dsolovyo-debug\.github\.io|dmitry|solovyov", re.IGNORECASE)
    inline_style_pat = re.compile(r"\sstyle\s*=", re.IGNORECASE)
    for fname in ("index.html", "privacy.html", "terms.html"):
        with open(os.path.join(dist_dir, fname), "r", encoding="utf-8") as f:
            txt = f.read()
        if not allow_placeholders and placeholder_pat.search(txt):
            raise SystemExit(f"ERROR: Unfilled placeholder detected in {fname}. Edit config.json before production deploy.")
        if cdn_pat.search(txt):
            raise SystemExit(f"ERROR: External CDN reference detected in {fname}.")
        if personal_leak_pat.search(txt):
            raise SystemExit(f"ERROR: Personal identifier or personal github.io URL detected in {fname}.")
        if inline_style_pat.search(txt):
            raise SystemExit(f"ERROR: Inline style attribute violates strict style-src 'self' CSP in {fname}.")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("config", help="Path to config.json")
    p.add_argument("--out", default="dist", help="Output directory")
    p.add_argument("--allow-placeholders", action="store_true", help="Allow template placeholders for preview builds")
    args = p.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    if cfg.get("build_time_et") in (None, "", "auto"):
        from datetime import datetime
        from zoneinfo import ZoneInfo
        now = datetime.now(ZoneInfo("America/New_York"))
        cfg["build_date"] = now.strftime("%Y-%m-%d")
        cfg["build_time_et"] = now.strftime("%Y-%m-%d %H:%M ET")

    os.makedirs(args.out, exist_ok=True)
    tmpl_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
    shutil.copy2(os.path.join(tmpl_dir, "styles.css"), os.path.join(args.out, "styles.css"))
    shutil.copy2(os.path.join(tmpl_dir, "app.js"), os.path.join(args.out, "app.js"))

    with open(os.path.join(args.out, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index(cfg))
    with open(os.path.join(args.out, "privacy.html"), "w", encoding="utf-8") as f:
        f.write(build_privacy(cfg))
    with open(os.path.join(args.out, "terms.html"), "w", encoding="utf-8") as f:
        f.write(build_terms(cfg))
    with open(os.path.join(args.out, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")
    if cfg.get("domain"):
        with open(os.path.join(args.out, "CNAME"), "w", encoding="utf-8") as f:
            f.write(cfg["domain"].strip() + "\n")

    check_privacy_and_placeholders(args.out, args.allow_placeholders)
    print(f"Built static studio site into {args.out}/ (index.html, privacy.html, terms.html, styles.css, app.js)")

if __name__ == "__main__":
    main()
