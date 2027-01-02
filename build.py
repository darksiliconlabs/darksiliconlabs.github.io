#!/usr/bin/env python3
"""Build static studio website (index.html, obd-clinic/index.html, privacy.html, terms.html) from config.json.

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
PLACEHOLDER_TOKEN_RE = re.compile(r"^\{\{[A-Z0-9_]+\}\}$")

def esc(val):
    return html.escape(str(val or ""), quote=True)

def safe_url(url):
    s = str(url or "").strip()
    if (
        s == "#"
        or (s.startswith("/") and not s.startswith("//"))
        or s.startswith("https://")
        or s.startswith("mailto:")
        or PLACEHOLDER_TOKEN_RE.fullmatch(s)
    ):
        return esc(s)
    return "#"

def shell_page(cfg, title, body_html, prefix="", active="", description=""):
    brand = esc(cfg["brand_name"])
    llc = esc(cfg["llc_legal_name"])
    ver = esc(cfg.get("version", "1.0.0"))
    bdate = esc(cfg.get("build_date", ""))
    btime = esc(cfg.get("build_time_et", ""))
    year = esc(str(cfg.get("effective_date", "2026"))[:4])
    desc = esc(description or cfg.get("tagline", ""))
    domain = str(cfg.get("domain", "")).strip()
    og_meta = ""
    if domain:
        og_img = esc(f"https://{domain}/assets/og-card.svg")
        og_meta = (
            f'\n  <meta property="og:title" content="{esc(title)} — {brand}">'
            f'\n  <meta property="og:description" content="{desc}">'
            f'\n  <meta property="og:type" content="website">'
            f'\n  <meta property="og:image" content="{og_img}">'
            f'\n  <meta name="twitter:card" content="summary_large_image">'
            f'\n  <meta name="twitter:image" content="{og_img}">'
        )
    has_obd = bool(cfg.get("obd_clinic"))
    obd_nav = ""
    obd_cta = ""
    if has_obd:
        cur_obd = ' aria-current="page"' if active == "obd" else ""
        obd_nav = f'          <li><a href="{prefix}obd-clinic/"{cur_obd}>OBD Clinic</a></li>\n'
        obd_cta = f'          <li><a class="nav-cta" href="{prefix}obd-clinic/#closed-beta">Join Beta</a></li>\n'

    cur_home = ' aria-current="page"' if active == "home" else ""
    cur_priv = ' aria-current="page"' if active == "privacy" else ""
    cur_terms = ' aria-current="page"' if active == "terms" else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="{CSP}">
  <meta name="referrer" content="no-referrer">
  <meta name="description" content="{desc}">{og_meta}
  <title>{esc(title)} — {brand}</title>
  <link rel="icon" href="{prefix}assets/logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}styles.css">
</head>
<body>
  <header>
    <div class="wrap nav">
      <button id="aboutBtn" class="brand-btn" type="button" aria-label="About {brand}">
        <span class="brand-mark" aria-hidden="true"><img src="{prefix}assets/logo.svg" alt="" width="32" height="32"></span>
        <span>{brand}</span>
      </button>
      <nav aria-label="Primary">
        <ul>
          <li><a href="{prefix}index.html"{cur_home}>Home</a></li>
{obd_nav}          <li><a href="{prefix}privacy.html"{cur_priv}>Privacy Policy</a></li>
          <li><a href="{prefix}terms.html"{cur_terms}>Terms of Service</a></li>
          <li><a href="{prefix}index.html#contact">Contact</a></li>
{obd_cta}        </ul>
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
        {f'<a href="{prefix}obd-clinic/">OBD Clinic</a> &middot; ' if has_obd else ''}<a href="{prefix}privacy.html">Privacy Policy</a> &middot;
        <a href="{prefix}terms.html">Terms of Service</a> &middot;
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
  <script src="{prefix}app.js"></script>
</body>
</html>
"""

def build_index(cfg):
    cards = []
    for app in cfg.get("apps", []):
        link_html = ""
        url = str(app.get("url", "")).strip()
        if url and url != "#":
            safe = safe_url(url)
            rel = ' rel="noopener noreferrer"' if url.startswith("https://") else ""
            link_html = f'<a href="{safe}"{rel}>Explore &rarr;</a>'
        cards.append(f"""      <article class="card">
        <div class="badges">
          <span class="badge badge-accent">{esc(app.get("category", ""))}</span>
          <span class="badge">{esc(app.get("platform", ""))}</span>
          <span class="badge badge-green">{esc(app.get("status", ""))}</span>
        </div>
        <h3>{esc(app.get("name", ""))}</h3>
        <p>{esc(app.get("summary", ""))}</p>
        {link_html}
      </article>""")
    cards_html = "\n".join(cards)

    spotlight_html = ""
    if cfg.get("obd_clinic"):
        spotlight_html = """    <section class="spotlight" aria-labelledby="flagshipTitle">
      <div>
        <div class="eyebrow"><span class="eyebrow-dot" aria-hidden="true"></span> Flagship Product &middot; Closed Beta</div>
        <h2 id="flagshipTitle">OBD Clinic</h2>
        <p>Plain-English vehicle diagnostics for Android and desktop Web Bluetooth. Run live health checks, capture whole drives automatically in the background, and scan multiple ECUs—with local-first storage and zero subscriptions required for core diagnostics.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="obd-clinic/">Explore OBD Clinic &rarr;</a>
          <a class="btn btn-secondary" href="obd-clinic/#closed-beta">Join Android Closed Beta</a>
        </div>
      </div>
      <div class="telemetry-panel" aria-label="OBD Clinic diagnostic capabilities summary">
        <div class="telemetry-header">
          <span>DIAGNOSTIC PROFILE</span>
          <span class="status-badge">LOCAL-FIRST</span>
        </div>
        <div class="telemetry-row"><span>Health Checks</span><strong class="ok">Plain English</strong></div>
        <div class="telemetry-row"><span>Drive Capture</span><strong class="cyan">Hands-Free</strong></div>
        <div class="telemetry-row"><span>ECU Coverage</span><strong class="cyan">Multi-Module</strong></div>
        <div class="telemetry-row"><span>Desktop Access</span><strong>Web Bluetooth</strong></div>
        <div class="telemetry-row"><span>Ads / GPS Tracking</span><strong class="ok">Zero</strong></div>
      </div>
    </section>
"""

    gh_line = ""
    phone_line = f'<p><strong>Business Phone:</strong> {esc(cfg["business_phone"])}</p>' if cfg.get("business_phone") else ""
    addr_line = f'<p><strong>Business Address:</strong> {esc(cfg["business_address"])}</p>' if cfg.get("business_address") else ""
    gh_safe = safe_url(cfg.get("github_org_url", ""))
    if gh_safe != "#":
        gh_line = f'<p><strong>GitHub:</strong> <a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a></p>'

    hero_cta = ""
    if cfg.get("obd_clinic"):
        hero_cta = """      <div class="btn-row">
        <a class="btn btn-primary" href="obd-clinic/">Explore OBD Clinic</a>
        <a class="btn btn-secondary" href="#apps">View All Applications</a>
      </div>"""

    body = f"""    <section class="hero">
      <div class="eyebrow"><span class="eyebrow-dot" aria-hidden="true"></span> Diagnostics &amp; Utility Software Lab</div>
      <h1>{esc(cfg["brand_name"])}</h1>
      <p class="lead">{esc(cfg["tagline"])}</p>
{hero_cta}
      <div class="spec-strip">
        <span class="pill pill-green">Zero Ads &amp; Trackers</span>
        <span class="pill">Local-First Architecture</span>
        <span class="pill">Field-Tested Hardware Tools</span>
      </div>
    </section>

{spotlight_html}
    <h2 id="apps" class="section-title">Applications &amp; Tools</h2>
    <p class="section-sub">Focused software engineered for clarity, speed, and respect for your data.</p>
    <section class="grid">
{cards_html}
    </section>

    <h2 class="section-title">Engineering Principles</h2>
    <section class="grid-3">
      <article class="card">
        <div class="card-icon" aria-hidden="true">01</div>
        <h3>Hardware-Grade Clarity</h3>
        <p>We validate readings against real hardware and translate raw protocol outputs into plain-English explanations you can actually act on.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">02</div>
        <h3>Privacy by Default</h3>
        <p>Core tools run locally on your phone or browser. Optional cloud features are off by default, and we never sell data or embed ad SDKs.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">03</div>
        <h3>No Bloat, No Dark Patterns</h3>
        <p>Zero external tracking scripts, transparent data handling, and straightforward tools built for everyday drivers and power users.</p>
      </article>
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
    return shell_page(cfg, "Home", body, prefix="", active="home")

def build_obd_clinic(cfg):
    obd = cfg.get("obd_clinic", {})
    group_url = safe_url(obd.get("google_group_url", "{{GOOGLE_GROUP_URL}}"))
    play_url = safe_url(obd.get("play_optin_url", "{{PLAY_OPTIN_URL}}"))
    web_url = safe_url(obd.get("web_app_url", "{{WEB_APP_URL}}"))
    sup_email = esc(cfg["support_email"])
    rep_email = esc(obd.get("reports_email", cfg["support_email"]))
    gh_safe = safe_url(cfg.get("github_org_url", ""))
    gh_note = (
        f' or open a thread via <a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a>'
        if gh_safe != "#"
        else ""
    )

    body = f"""    <section class="hero">
      <div class="eyebrow"><span class="eyebrow-dot" aria-hidden="true"></span> Android Closed Beta &amp; Free Web App</div>
      <h1>OBD Clinic</h1>
      <p class="lead">Plain-English car diagnostics through a Bluetooth OBD-II adapter. Live health checks, hands-free drive recording, multi-ECU deep scans, and a permanent vehicle record—with local-first privacy and no subscriptions required.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="#closed-beta">Join Android Closed Beta</a>
        <a class="btn btn-secondary" href="{web_url}" rel="noopener noreferrer">Try Web Version in Chrome / Edge</a>
      </div>
      <div class="spec-strip">
        <span class="pill pill-green">No Subscriptions</span>
        <span class="pill">Android 7+ (Google Play)</span>
        <span class="pill">Android 6 Sideload</span>
        <span class="pill">Chrome &amp; Edge Web Bluetooth</span>
        <span class="pill">Zero Ads &middot; No GPS Tracking</span>
      </div>
    </section>

    <h2 class="section-title">What OBD Clinic Does</h2>
    <p class="section-sub">Built to turn cryptic OBD-II codes and raw sensor streams into clear, trustworthy information for real drivers.</p>
    <section class="grid-3">
      <article class="card">
        <div class="card-icon" aria-hidden="true">HC</div>
        <h3>Plain-English Health Checks</h3>
        <p>Live health checks explain trouble codes and sensor behavior in plain English, alongside possible causes (alphabetical) with typical repair price ranges.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">DR</div>
        <h3>Hands-Free Drive Recording</h3>
        <p>Automatically records whole drives in the background from start to ignition-off while keeping a light Bluetooth footprint around your other devices.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">EC</div>
        <h3>Multi-ECU Deep Scans</h3>
        <p>Goes beyond basic generic engine codes to read transmission, hybrid/EV battery, climate, and other supported vehicle modules.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">VR</div>
        <h3>Permanent Vehicle Record</h3>
        <p>Builds a longitudinal health history of drives, trouble codes, NHTSA recalls, and owner-complaint summaries for every vehicle you track.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">PR</div>
        <h3>Privacy-First Local Storage</h3>
        <p>Diagnostic logs stay on your device by default. Cloud sync, multi-device accounts, and email digests are strictly opt-in, and you can download or delete your data anytime.</p>
      </article>
      <article class="card">
        <div class="card-icon" aria-hidden="true">WB</div>
        <h3>Free Desktop Web App</h3>
        <p>Connect directly from Chrome or Edge on Windows, macOS, Linux, or Chromebook over Web Bluetooth—no desktop installation required.</p>
      </article>
    </section>

    <h2 id="closed-beta" class="section-title">Join the Android Closed Beta</h2>
    <p class="section-sub">Google Play Closed Testing takes two quick steps using the same Google account on your phone.</p>
    <section class="beta-box">
      <div class="grid-2">
        <article class="step-card">
          <div>
            <div class="step-num">Step 1 of 2</div>
            <h3>Join the Tester Google Group</h3>
            <p>Join the official OBD Clinic Closed Beta Google Group so Google Play authorizes your account to see the beta release.</p>
          </div>
          <div class="btn-row">
            <a class="btn btn-primary" href="{group_url}" rel="noopener noreferrer">Join Google Group &rarr;</a>
          </div>
        </article>
        <article class="step-card">
          <div>
            <div class="step-num">Step 2 of 2</div>
            <h3>Opt In on Google Play</h3>
            <p>Open the Google Play Closed Testing opt-in link with the same Google account, tap <strong>Become a tester</strong>, and install OBD Clinic.</p>
          </div>
          <div class="btn-row">
            <a class="btn btn-primary" href="{play_url}" rel="noopener noreferrer">Opt In on Google Play &rarr;</a>
          </div>
        </article>
      </div>
      <div class="callout">
        <strong>Android Compatibility:</strong> <strong>Android 7.0+</strong> phones install and update directly through Google Play Closed Testing. Running an older <strong>Android 6.0</strong> phone? A signed standalone sideload APK is available on request—email <a href="mailto:{sup_email}">{sup_email}</a>.
      </div>
    </section>

    <h2 id="adapters" class="section-title">Supported Bluetooth OBD-II Adapters</h2>
    <p class="section-sub">OBD Clinic works with standard Bluetooth Low Energy (BLE) and Bluetooth Classic ELM327-compatible adapters, and automatically adapts to common adapter quirks.</p>
    <section class="grid-3">
      <article class="card">
        <div class="badges"><span class="badge badge-green">Recommended BLE</span></div>
        <h3>Vgate iCar Pro BLE</h3>
        <p>Fast, reliable Bluetooth Low Energy adapter with low idle draw. Works seamlessly with both Android and the desktop Chrome/Edge Web Bluetooth app.</p>
      </article>
      <article class="card">
        <div class="badges"><span class="badge badge-accent">Pro / High-Speed</span></div>
        <h3>OBDLink MX+ &amp; OBDLink CX</h3>
        <p>High-throughput adapters with rock-solid multi-ECU framing and battery-saver sleep mode—ideal for continuous background drive capture.</p>
      </article>
      <article class="card">
        <div class="badges"><span class="badge">Broad Support</span></div>
        <h3>Standard ELM327 BLE &amp; Classic</h3>
        <p>Compatible with compliant ELM327 v1.5 / v2.1 BLE and Bluetooth Classic dongles. Built-in link diagnostics detect and work around common firmware quirks.</p>
      </article>
    </section>

    <h2 class="section-title">Privacy Guarantees</h2>
    <section class="contact-box">
      <p><strong>Local-first by default:</strong> Reading your car, viewing trouble codes, and recording drives require no account and stay on your device.</p>
      <p><strong>No full 17-character VIN stored on servers:</strong> Optional cloud lookups and opt-in diagnostic sharing truncate VINs to at most the first 11 characters (year/make/model/plant)—never your unique 6-digit vehicle serial number.</p>
      <p><strong>Zero ads, zero GPS tracking:</strong> No advertising SDKs, no cross-app trackers, and no GPS location collection. Download or delete your shared data and account at any time. <a href="../privacy.html">Read the full Privacy Policy &rarr;</a></p>
    </section>

    <h2 id="faq" class="section-title">Frequently Asked Questions</h2>
    <section class="faq-list">
      <details class="faq-item">
        <summary>Do I need a subscription to use OBD Clinic?</summary>
        <div class="faq-body">
          <p>No. Core OBD-II diagnostics, live sensor readings, trouble code explanations, hands-free drive recording, and the desktop Web Bluetooth app work without a mandatory subscription.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>How does the free desktop Web Bluetooth version work?</summary>
        <div class="faq-body">
          <p>Open the Web App in Google Chrome or Microsoft Edge on a Bluetooth-equipped laptop or desktop, plug a BLE OBD-II adapter into your car's OBD-II port, and pair directly from the browser—no software install required.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>Why does Android 8–11 ask for Location permission?</summary>
        <div class="faq-body">
          <p>Older Android versions require Location permission at the OS level solely to scan for Bluetooth Low Energy (BLE) devices. OBD Clinic never collects, stores, or transmits your GPS location.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>How do I send beta feedback, bug reports, or vehicle requests?</summary>
        <div class="faq-body">
          <p>Email us anytime at <a href="mailto:{rep_email}">{rep_email}</a> or <a href="mailto:{sup_email}">{sup_email}</a>{gh_note}. Tell us your vehicle year/make/model and which Bluetooth adapter you are using.</p>
        </div>
      </details>
    </section>

    <h2 class="section-title">Beta Feedback &amp; Support</h2>
    <section class="contact-box">
      <p><strong>Reports &amp; Beta Feedback:</strong> <a href="mailto:{rep_email}">{rep_email}</a></p>
      <p><strong>General Support:</strong> <a href="mailto:{sup_email}">{sup_email}</a></p>
      <p><strong>GitHub:</strong> {f'<a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a>' if gh_safe != '#' else 'Dark Silicon Labs'}</p>
    </section>"""
    return shell_page(
        cfg,
        "OBD Clinic",
        body,
        prefix="../",
        active="obd",
        description="OBD Clinic by Dark Silicon Labs — plain-English car diagnostics, live health checks, hands-free drive recording, and multi-ECU scans for Android and Web Bluetooth.",
    )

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
    return shell_page(cfg, "Privacy Policy", body, prefix="", active="privacy")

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
    return shell_page(cfg, "Terms of Service", body, prefix="", active="terms")

def check_privacy_and_placeholders(dist_dir, allow_placeholders):
    # Ensure no placeholder brackets, external CDNs, inline styles, personal leaks, or patent-risky phrases exist
    placeholder_pat = re.compile(r"\[(?:STUDIO_NAME|CMRA STREET ADDRESS|BUSINESS PHONE)|\+1 \(000\) 000-0000")
    cdn_pat = re.compile(r"https?://(?:fonts\.googleapis\.com|cdn\.jsdelivr\.net|unpkg\.com|cdnjs\.cloudflare\.com)")
    personal_leak_pat = re.compile(r"dsolovyo-debug\.github\.io|dmitry|solovyov", re.IGNORECASE)
    inline_style_pat = re.compile(r"\sstyle\s*=", re.IGNORECASE)
    patent_pat = re.compile(
        r"ranks?\s+most\s+likely|most\s+likely\s+fix|likely\s+fixes|predicts?\s+(?:repairs?|failures?)\s+by\s+mileage|learns?\s+from\s+repairs?",
        re.IGNORECASE,
    )
    pages = ["index.html", "privacy.html", "terms.html"]
    if os.path.exists(os.path.join(dist_dir, "obd-clinic", "index.html")):
        pages.append(os.path.join("obd-clinic", "index.html"))

    for fname in pages:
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
        if patent_pat.search(txt):
            raise SystemExit(f"ERROR: Patent-guardrail phrase detected in {fname}.")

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

    assets_src = os.path.join(tmpl_dir, "assets")
    if os.path.isdir(assets_src):
        assets_dst = os.path.join(args.out, "assets")
        os.makedirs(assets_dst, exist_ok=True)
        for name in os.listdir(assets_src):
            src_path = os.path.join(assets_src, name)
            if os.path.isfile(src_path):
                shutil.copy2(src_path, os.path.join(assets_dst, name))

    with open(os.path.join(args.out, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index(cfg))
    with open(os.path.join(args.out, "privacy.html"), "w", encoding="utf-8") as f:
        f.write(build_privacy(cfg))
    with open(os.path.join(args.out, "terms.html"), "w", encoding="utf-8") as f:
        f.write(build_terms(cfg))

    built_files = ["index.html", "privacy.html", "terms.html", "styles.css", "app.js"]
    if cfg.get("obd_clinic"):
        obd_dir = os.path.join(args.out, "obd-clinic")
        os.makedirs(obd_dir, exist_ok=True)
        with open(os.path.join(obd_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(build_obd_clinic(cfg))
        built_files.append("obd-clinic/index.html")

    with open(os.path.join(args.out, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")
    if cfg.get("domain"):
        dom = cfg["domain"].strip()
        with open(os.path.join(args.out, "CNAME"), "w", encoding="utf-8") as f:
            f.write(dom + "\n")
        with open(os.path.join(args.out, "robots.txt"), "w", encoding="utf-8") as f:
            f.write(f"User-agent: *\nAllow: /\n\nSitemap: https://{dom}/sitemap.xml\n")
        urls = [
            (f"https://{dom}/", "weekly", "1.0"),
            (f"https://{dom}/privacy.html", "monthly", "0.5"),
            (f"https://{dom}/terms.html", "monthly", "0.5"),
        ]
        if cfg.get("obd_clinic"):
            urls.insert(1, (f"https://{dom}/obd-clinic/", "weekly", "0.9"))
        url_entries = "\n".join(
            f"  <url>\n    <loc>{esc(u)}</loc>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
            for u, freq, prio in urls
        )
        with open(os.path.join(args.out, "sitemap.xml"), "w", encoding="utf-8") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_entries}\n</urlset>\n')

    check_privacy_and_placeholders(args.out, args.allow_placeholders)
    print(f"Built static studio site into {args.out}/ ({', '.join(built_files)})")

if __name__ == "__main__":
    main()
