#!/usr/bin/env python3
"""Build static studio website (index.html, obd-clinic/index.html, obd-clinic/privacy.html, privacy.html, terms.html) from config.json.

Usage:
  python3 build.py config.json [--out dist] [--allow-placeholders] [--strict-placeholders]
"""
import argparse
import html
import json
import os
import re
import shutil
import sys

CSP = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; media-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'"
PLACEHOLDER_TOKEN_RE = re.compile(r"^\{\{[A-Z0-9_]+\}\}$")
SAFE_REL_URL_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._/#-]*$")

def is_placeholder(val):
    return bool(PLACEHOLDER_TOKEN_RE.fullmatch(str(val or "").strip()))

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
        or (SAFE_REL_URL_RE.fullmatch(s) and ".." not in s and "//" not in s)
    ):
        return esc(s)
    return "#"

def shell_page(
    cfg,
    title,
    body_html,
    prefix="",
    active="",
    description="",
    canonical_path="/",
    page_title=None,
    json_ld_list=None,
):
    brand = esc(cfg["brand_name"])
    llc = esc(cfg["llc_legal_name"])
    ver = esc(cfg.get("version", "1.0.0"))
    bdate = esc(cfg.get("build_date", ""))
    btime = esc(cfg.get("build_time_et", ""))
    raw_year = str(cfg.get("build_date") or cfg.get("effective_date") or "2027")[:4]
    year = esc(raw_year if raw_year.isdigit() else "2027")
    desc = esc(description or cfg.get("tagline", ""))
    full_title = esc(page_title) if page_title else f"{esc(title)} &mdash; {brand}"
    og_title = esc(page_title) if page_title else f"{esc(title)} — {brand}"
    domain = str(cfg.get("domain", "")).strip()
    og_meta = ""
    if domain:
        canon_url = esc(f"https://{domain}{canonical_path}")
        og_img = esc(f"https://{domain}/assets/og-card.png")
        og_alt = esc(f"OBD Clinic by {cfg['brand_name']} — Plain-English Car Diagnostics")
        og_meta = (
            f'\n  <link rel="canonical" href="{canon_url}">'
            f'\n  <meta property="og:site_name" content="{brand}">'
            f'\n  <meta property="og:title" content="{og_title}">'
            f'\n  <meta property="og:description" content="{desc}">'
            f'\n  <meta property="og:type" content="website">'
            f'\n  <meta property="og:url" content="{canon_url}">'
            f'\n  <meta property="og:image" content="{og_img}">'
            f'\n  <meta property="og:image:type" content="image/png">'
            f'\n  <meta property="og:image:width" content="1200">'
            f'\n  <meta property="og:image:height" content="630">'
            f'\n  <meta property="og:image:alt" content="{og_alt}">'
            f'\n  <meta name="twitter:card" content="summary_large_image">'
            f'\n  <meta name="twitter:title" content="{og_title}">'
            f'\n  <meta name="twitter:description" content="{desc}">'
            f'\n  <meta name="twitter:image" content="{og_img}">'
        )
    json_ld_html = ""
    if json_ld_list:
        blocks = []
        for obj in json_ld_list:
            payload = (
                json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
                .replace("<", "\\u003c")
                .replace(">", "\\u003e")
                .replace("&", "\\u0026")
            )
            blocks.append(f'  <script type="application/ld+json">{payload}</script>')
        json_ld_html = "\n" + "\n".join(blocks)

    has_obd = bool(cfg.get("obd_clinic"))
    obd_nav = ""
    obd_cta = ""
    if has_obd:
        cur_obd = ' aria-current="page"' if active == "obd" else ""
        obd_nav = f'          <li><a href="{prefix}obd-clinic/"{cur_obd}>OBD Clinic</a></li>\n'
        obd_cta = f'          <li><a class="nav-cta" href="{prefix}obd-clinic/#closed-beta">Join Beta</a></li>\n'

    home_href = prefix if prefix else "./"
    contact_href = f"{home_href}#contact"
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
  <title>{full_title}</title>
  <link rel="icon" href="{prefix}assets/logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}styles.css">{json_ld_html}
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header id="top">
    <div class="wrap nav">
      <button id="aboutBtn" class="brand-btn" type="button" aria-label="About {brand}">
        <span class="brand-mark" aria-hidden="true"><img src="{prefix}assets/logo.svg" alt="" width="32" height="32"></span>
        <span>{brand}</span>
      </button>
      <nav aria-label="Primary">
        <ul>
          <li><a href="{home_href}"{cur_home}>Home</a></li>
{obd_nav}          <li><a href="{prefix}privacy.html"{cur_priv}>Privacy Policy</a></li>
          <li><a href="{prefix}terms.html"{cur_terms}>Terms of Service</a></li>
          <li><a href="{contact_href}">Contact</a></li>
{obd_cta}        </ul>
      </nav>
    </div>
  </header>

  <main id="main-content" tabindex="-1" class="wrap">
{body_html}
  </main>

  <footer>
    <div class="wrap footer-row">
      <div>&copy; {year} {llc}. All rights reserved.</div>
      <div class="footer-links">
        {f'<a href="{prefix}obd-clinic/">OBD Clinic</a>' if has_obd else ''}{f'<a href="{prefix}obd-clinic/privacy.html">OBD Clinic Privacy</a>' if has_obd else ''}<a href="{prefix}privacy.html">Privacy Policy</a>
        <a href="{prefix}terms.html">Terms of Service</a>
        <a href="mailto:{esc(cfg['support_email'])}">{esc(cfg['support_email'])}</a>
        <a href="#top">&uarr; Back to top</a>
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
        <p>Plain-English car diagnostics for Android and desktop Chrome/Edge. Works with your own standard Bluetooth OBD-II adapter (OBDLink, Vgate, or ELM327—no proprietary dongle), runs read-only checks beyond the engine light, records whole drives hands-free, and exports 100% offline PDF reports with no forced subscription.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="obd-clinic/">Explore OBD Clinic &rarr;</a>
          <a class="btn btn-secondary" href="obd-clinic/#closed-beta">Join Android Closed Beta</a>
        </div>
      </div>
      <div class="telemetry-panel" aria-label="OBD Clinic diagnostic capabilities summary">
        <div class="telemetry-header">
          <span>DIAGNOSTIC PROFILE</span>
          <span class="status-badge">READ-ONLY SAFE</span>
        </div>
        <div class="telemetry-row"><span>Health Checks</span><strong class="ok">Plain English</strong></div>
        <div class="telemetry-row"><span>Drive Capture</span><strong class="cyan">Hands-Free</strong></div>
        <div class="telemetry-row"><span>Adapters</span><strong class="cyan">BYO Bluetooth</strong></div>
        <div class="telemetry-row"><span>Desktop Access</span><strong>Chrome / Edge</strong></div>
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
        <p>We validate readings against real vehicles and translate cryptic car codes into plain-English explanations you can actually act on.</p>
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
    domain = str(cfg.get("domain", "")).strip()
    org_ld = None
    if domain:
        org_obj = {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": cfg["brand_name"],
            "url": f"https://{domain}/",
            "logo": f"https://{domain}/assets/logo.svg",
            "contactPoint": [
                {
                    "@type": "ContactPoint",
                    "email": cfg["support_email"],
                    "contactType": "customer support",
                }
            ],
        }
        gh_url = str(cfg.get("github_org_url", "")).strip()
        if gh_url.startswith("https://"):
            org_obj["sameAs"] = [gh_url]
        org_ld = [org_obj]
    return shell_page(
        cfg,
        "Home",
        body,
        prefix="",
        active="home",
        canonical_path="/",
        page_title=f"{cfg['brand_name']} — Privacy-First Diagnostics & Utility Software",
        json_ld_list=org_ld,
    )

def build_obd_clinic(cfg):
    obd = cfg.get("obd_clinic", {})
    group_raw = str(obd.get("google_group_url", "{{GOOGLE_GROUP_URL}}")).strip()
    play_raw = str(obd.get("play_optin_url", "{{PLAY_OPTIN_URL}}")).strip()
    web_raw = str(obd.get("web_app_url", "{{WEB_APP_URL}}")).strip()
    sup_email = esc(cfg["support_email"])
    rep_email = esc(obd.get("reports_email", cfg["support_email"]))

    beta_mailto = f"mailto:{sup_email}?subject=OBD%20Clinic%20Closed%20Beta%20Access"
    web_mailto = f"mailto:{sup_email}?subject=OBD%20Clinic%20Web%20App%20Access"
    early_access_note = (
        f'<p class="card-note">Public self-signup link is being finalized &mdash; '
        f'email <a href="{beta_mailto}">{sup_email}</a> to join today.</p>'
    )

    if is_placeholder(web_raw) or not web_raw:
        hero_web_btn = f'<a class="btn btn-secondary" href="{web_mailto}">Web App (Chrome/Edge) &mdash; Request Access</a>'
        callout_web_link = f'<a href="{web_mailto}">request access to the Chrome / Edge Web App</a>'
    else:
        web_url = safe_url(web_raw)
        hero_web_btn = f'<a class="btn btn-secondary" href="{web_url}" rel="noopener noreferrer">Try Free Web App (Chrome / Edge)</a>'
        callout_web_link = f'test it in 60 seconds with zero install in <a href="{web_url}" rel="noopener noreferrer">Chrome / Edge Web Bluetooth</a>'

    if is_placeholder(group_raw) or not group_raw:
        group_btn_block = (
            f'          <div class="btn-row">\n'
            f'            <a class="btn btn-primary" href="{beta_mailto}">Request Closed Beta Invite &rarr;</a>\n'
            f'          </div>\n'
            f'          {early_access_note}'
        )
    else:
        group_url = safe_url(group_raw)
        group_btn_block = (
            f'          <div class="btn-row">\n'
            f'            <a class="btn btn-primary" href="{group_url}" rel="noopener noreferrer">Join Google Group &rarr;</a>\n'
            f'          </div>'
        )

    if is_placeholder(play_raw) or not play_raw:
        play_btn_block = (
            f'          <div class="btn-row">\n'
            f'            <a class="btn btn-primary" href="{beta_mailto}">Request Closed Beta Invite &rarr;</a>\n'
            f'          </div>\n'
            f'          {early_access_note}'
        )
    else:
        play_url = safe_url(play_raw)
        play_btn_block = (
            f'          <div class="btn-row">\n'
            f'            <a class="btn btn-primary" href="{play_url}" rel="noopener noreferrer">Opt In on Google Play &rarr;</a>\n'
            f'          </div>'
        )

    gh_safe = safe_url(cfg.get("github_org_url", ""))
    gh_note = (
        f' or open a thread via <a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a>'
        if gh_safe != "#"
        else ""
    )

    body = f"""    <section class="hero">
      <div class="eyebrow"><span class="eyebrow-dot" aria-hidden="true"></span> Android Closed Beta &amp; Free Desktop Web App</div>
      <h1>OBD Clinic</h1>
      <p class="lead">Plain-English car health checks from a standard ~$25&ndash;$35 Bluetooth plug-in adapter. Understand Check Engine Lights, browse alphabetical possible causes with typical repair price ranges, record drives hands-free, and check beyond the engine (transmission, hybrid battery, climate, and TPMS)&mdash;read-only, ad-free, and no forced subscription.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="#closed-beta">Join Android Closed Beta</a>
        {hero_web_btn}
      </div>
      <div class="spec-strip">
        <span class="pill pill-green">No Forced Subscription</span>
        <span class="pill pill-green">Read-Only Safe</span>
        <span class="pill">BYO Bluetooth Adapter</span>
        <span class="pill">Works on Laptop (Chrome / Edge)</span>
        <span class="pill">Zero Ads &middot; Zero GPS &middot; Zero Data Brokers</span>
      </div>
    </section>

    <nav class="quick-nav" aria-label="On this page">
      <a href="#how-it-works">How it works</a>
      <a href="#demo-video">Demo Video</a>
      <a href="#who-its-for">Who it&apos;s for</a>
      <a href="#compare">Compare</a>
      <a href="#tiers">Tiers</a>
      <a href="#trust">Privacy</a>
      <a href="#adapters">Adapters</a>
      <a class="quick-nav-cta" href="#closed-beta">Join Beta</a>
      <a href="#faq">FAQ</a>
    </nav>

    <h2 id="how-it-works" class="section-title">How It Works in 3 Simple Steps</h2>
    <p class="section-sub">No tools, no opening the hood, and no mechanic jargon&mdash;works on every gas and hybrid car sold in the U.S. since 1996.</p>
    <section class="grid-3">
      <article class="card">
        <div class="step-badge" aria-hidden="true">1</div>
        <h3>Plug In Under Your Steering Wheel (5 Seconds)</h3>
        <p>Snap a standard ~$25&ndash;$35 Bluetooth OBD-II adapter (sold separately) into the diagnostic port tucked under your dashboard near your knees. It is strictly <strong>read-only</strong> (plus standard trouble code clearing), so it will not hurt your car or void your warranty.</p>
      </article>
      <article class="card">
        <div class="step-badge" aria-hidden="true">2</div>
        <h3>Connect Your Phone or Laptop</h3>
        <p>Open OBD Clinic on your Android phone&mdash;or try it in 60 seconds with zero install in <strong>Chrome or Edge</strong> on a Windows, Mac, Linux, or Chromebook laptop. Core scanning, recording, and offline PDFs need no account (optional Google Sign-In unlocks server Health Checks and extended brand Car Files), and it stays polite around your car stereo and earbuds.</p>
      </article>
      <article class="card">
        <div class="step-badge" aria-hidden="true">3</div>
        <h3>Read Plain-English Results &amp; Keep a Health Log</h3>
        <p>See what any Check Engine Light code means, review an alphabetical list of possible causes with typical repair price ranges, check official NHTSA safety recalls, and let OBD Clinic quietly record drives so intermittent issues don&apos;t vanish at the shop.</p>
      </article>
    </section>

    <figure id="demo-video" class="video-showcase">
      <div class="video-frame">
        <video controls preload="metadata" playsinline poster="/assets/video-poster.png" width="1280" height="720" aria-label="OBD Clinic 31-second product walkthrough video">
          <source src="/assets/obd-clinic-promo-web.mp4" type="video/mp4">
          Your browser does not support HTML5 video. <a href="/assets/obd-clinic-promo-web.mp4">Download the 31-second OBD Clinic demo video (MP4)</a>.
        </video>
      </div>
      <figcaption class="video-caption">
        <span class="badge badge-green">31s Demo Video</span>
        <span>See OBD Clinic in action &mdash; plain-English health checks, hands-free drive logging, and offline PDF reports. Self-hosted MP4 with zero YouTube cookies or trackers.</span>
      </figcaption>
    </figure>

    <h2 id="who-its-for" class="section-title">Built for Every Kind of Driver</h2>
    <p class="section-sub">Whether you just want Check Engine Light peace of mind or you already keep an OBDLink in your glovebox, OBD Clinic meets you where you are.</p>
    <section class="grid-2">
      <article class="card">
        <div class="badges">
          <span class="badge badge-green">Family Garage</span>
          <span class="badge">No Per-VIN Fees</span>
        </div>
        <h3>Everyday &amp; Family Drivers</h3>
        <p>Skip the 30-second AutoZone parking-lot code slip and walk into the repair shop prepared. Track every car in your driveway with no per-VIN paywalls.</p>
        <ul class="card-list">
          <li><strong>Plain-English codes &amp; cost context:</strong> Clear explanations plus alphabetical possible causes with typical repair price ranges&mdash;zero sales pitch.</li>
          <li><strong>Catch intermittent issues:</strong> Hands-free drive recording logs temperatures, battery health, and sensors automatically while you drive.</li>
          <li><strong>One app for all family cars:</strong> Separate permanent health logs and official NHTSA safety recalls for each vehicle.</li>
        </ul>
      </article>

      <article class="card">
        <div class="badges">
          <span class="badge badge-accent">DIY &amp; Enthusiasts</span>
          <span class="badge badge-green">Hybrid / EV Ready</span>
        </div>
        <h3>DIY Mechanics &amp; Hybrid / EV Owners</h3>
        <p>Already own an OBDLink, Vgate, or ELM327? Skip manual dashboard babysitting and get clone-resilient, read-only multi-ECU visibility.</p>
        <ul class="card-list">
          <li><strong>Read-only UDS (<code>0x22</code>) sweeps:</strong> Queries supported engine, transmission, hybrid/EV battery, inverter, climate, and TPMS modules&mdash;never sends <code>0x10 03</code> session switches or touches steering, airbag, or ADAS.</li>
          <li><strong>Clone recovery &amp; benchmarking:</strong> Automatic <code>ATCRA</code> CAN-filter repair, verified multi-PID batching, and per-adapter latency/drop metrics.</li>
          <li><strong>Signal sanity &amp; Reading Check:</strong> Cross-checks auxiliary 12V readings against standard ECU voltage, flags static/doubtful signals, and shows exactly what your car answered.</li>
        </ul>
      </article>

      <article class="card">
        <div class="badges">
          <span class="badge badge-accent">Pre-Purchase (PPI)</span>
          <span class="badge badge-green">100% Offline PDF</span>
        </div>
        <h3>Used-Car Buyers</h3>
        <p>Screen a car on a dealer lot or private driveway in 5 minutes&mdash;even with zero cell signal&mdash;before you sign or pay for a lift inspection.</p>
        <ul class="card-list">
          <li><strong>Spot recently cleared lights:</strong> Reads <strong>Stored (Mode 03)</strong>, <strong>Pending (Mode 07)</strong>, and <strong>Permanent (Mode 0A)</strong> codes alongside <strong>I/M emissions readiness monitors</strong>.</li>
          <li><strong>Check beyond the engine:</strong> Parked multi-ECU sweeps check supported transmission, hybrid battery, and climate modules plus NHTSA recalls.</li>
          <li><strong>Instant offline PDF report:</strong> Export a printable, multi-page Vehicle Health Report right on the lot to compare cars or share with your mechanic.</li>
        </ul>
        <p class="card-note">An OBD-II scan complements&mdash;and never replaces&mdash;a mechanic&apos;s physical lift inspection for brakes, rust, suspension, and leaks.</p>
      </article>

      <article class="card">
        <div class="badges">
          <span class="badge badge-green">Unlimited Offline Core</span>
          <span class="badge">Shop Accounts</span>
        </div>
        <h3>Small Shops &amp; Mobile Mechanics</h3>
        <p>A fast, no-nonsense Bluetooth companion for mobile calls and service bays that respects your trade and never pushes single-part &ldquo;magic fix&rdquo; gimmicks.</p>
        <ul class="card-list">
          <li><strong>100% offline core, unlimited cars:</strong> Live data, Mode 03/07/0A codes, I/M readiness, offline PDF customer reports, and CSV/JSONL exports need no account or Wi-Fi.</li>
          <li><strong>Transparent daily tiers:</strong> Standard signed-in accounts include server Health Checks &amp; brand Car Files for up to <strong>3 different cars/day</strong>.</li>
          <li><strong>Shop Accounts on request:</strong> Need higher daily limits for customer vehicles? Email <a href="mailto:{sup_email}">{sup_email}</a> with your shop name.</li>
        </ul>
      </article>
    </section>

    <h2 id="compare" class="section-title">How OBD Clinic Compares</h2>
    <p class="section-sub">Every OBD-II tool has a sweet spot. Many enthusiasts keep Torque Pro or Car Scanner for live track gauges or coding, and use OBD Clinic for hands-free drive logging, multi-ECU Reading Check, and desktop Web Bluetooth.</p>
    <div class="table-wrap" role="region" aria-label="OBD Clinic comparison table" tabindex="0">
      <table class="data-table data-table-wide">
        <thead>
          <tr>
            <th scope="col">Capability</th>
            <th scope="col" class="col-highlight">OBD Clinic</th>
            <th scope="col">Torque Pro</th>
            <th scope="col">Car Scanner</th>
            <th scope="col">BlueDriver / Carly</th>
            <th scope="col">Parts-Store Scan (AutoZone)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Primary Strength</th>
            <td class="col-highlight"><strong>Hands-free whole-drive logging, plain-English health checks &amp; offline PDF reports</strong></td>
            <td>Custom live gauge dashboards</td>
            <td>Broad multi-ECU profiles &amp; select coding</td>
            <td>Bundled proprietary dongle / brand coding (Carly)</td>
            <td>One-time 30-second parked code printout</td>
          </tr>
          <tr>
            <th scope="row">Adapter Hardware</th>
            <td class="col-highlight"><strong>BYO Bluetooth</strong> (Vgate, OBDLink, ELM327; no Wi-Fi)</td>
            <td>BYO Bluetooth / Wi-Fi</td>
            <td>BYO Bluetooth / Wi-Fi</td>
            <td>Proprietary locked dongle required</td>
            <td>Store counter tool only</td>
          </tr>
          <tr>
            <th scope="row">Hands-Free Drive Recording</th>
            <td class="col-highlight"><span class="tag-ok">Built-in</span> Auto start-to-off, adaptive sampling</td>
            <td>Manual start / plugin</td>
            <td>Manual connect &amp; log</td>
            <td>Manual scan</td>
            <td>None (parked only)</td>
          </tr>
          <tr>
            <th scope="row">ECU Coding / Actuators</th>
            <td class="col-highlight"><span class="tag-no">No (Read-Only)</span> Standard DTC clear only</td>
            <td>No</td>
            <td>Select makes</td>
            <td>Carly: Yes &middot; BlueDriver: No</td>
            <td>No</td>
          </tr>
          <tr>
            <th scope="row">Desktop Web App</th>
            <td class="col-highlight"><span class="tag-ok">Free</span> Chrome / Edge Web Bluetooth, zero install</td>
            <td>No</td>
            <td>No</td>
            <td>No</td>
            <td>No</td>
          </tr>
          <tr>
            <th scope="row">Pricing &amp; Privacy</th>
            <td class="col-highlight"><strong>No forced subscription</strong> (core free; optional Pro / Ask AI via Google Play), no per-VIN fees, zero ads/GPS/data brokers</td>
            <td>~$5 one-time; local logs</td>
            <td>Free (ads) + Pro / sub</td>
            <td>~$100+ dongle or ~$60&ndash;$100/yr sub</td>
            <td>Free (parts sales pitch)</td>
          </tr>
        </tbody>
      </table>
    </div>
    <p class="table-scroll-hint">Swipe horizontally on smaller screens to compare all columns.</p>

    <h2 id="tiers" class="section-title">Offline vs. Optional Account &amp; Shop Tiers</h2>
    <p class="section-sub">You do not need an account, a subscription, or an internet connection to scan your car, clear standard codes, record drives, or export PDF reports.</p>
    <div class="table-wrap" role="region" aria-label="Offline vs optional account and shop tiers" tabindex="0">
      <table class="data-table">
        <thead>
          <tr>
            <th scope="col">Tier / Mode</th>
            <th scope="col">Account Needed?</th>
            <th scope="col">What&apos;s Included</th>
            <th scope="col">Daily Car Limit &amp; Data Leaving Device</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">100% Offline Core (Default)</th>
            <td><span class="tag-ok">None</span></td>
            <td>Live OBD-II sensors, Stored/Pending/Permanent codes (Mode 03/07/0A), I/M readiness, hands-free whole-drive recording, permanent local drive history, 100% offline PDF reports, CSV/JSONL export, and on-device critical safety alerts.</td>
            <td><strong>Unlimited cars locally.</strong> Zero outbound network traffic.</td>
          </tr>
          <tr>
            <th scope="row">Online Lookups (No Account)</th>
            <td><span class="tag-ok">None</span></td>
            <td>Official NHTSA safety recalls &amp; owner complaints, NHTSA VIN spec decode, public OBDb signal sets, and optional <em>Ask AI</em> (only when you tap it; sends your question + scrubbed readings snapshot ephemerally to Google Gemini API, not stored on our servers).</td>
            <td><strong>Unlimited lookups.</strong> Sends year/make/model + at most the <strong>first 8&ndash;11 VIN characters</strong> (never your unique 6-digit serial).</td>
          </tr>
          <tr>
            <th scope="row">Standard Account (Optional Google Sign-In)</th>
            <td>Optional Google Sign-In</td>
            <td>Everything above + server-computed plain-English <strong>Health Checks &amp; Trends</strong>, proprietary multi-ECU brand Car Files (cached encrypted for offline reuse), phone &harr; desktop Web Bluetooth sync, optional Pro / Ask AI upgrades via Google Play Billing, and optional double opt-in email health digests <em>(activates at public Play release)</em>.</td>
            <td><strong>Up to 3 different cars / day</strong> for server Health Checks &amp; brand Car Files. <em>Note:</em> Linking a phone ties its shared drives to your account (no longer anonymous). In-app data &amp; account deletion built in (de-identified scanner speed stats &amp; short-lived anti-abuse counters are retained; see <a href="privacy.html#delete-account">OBD Clinic Privacy Policy</a>).</td>
          </tr>
          <tr>
            <th scope="row">Shop Account</th>
            <td>Request via email</td>
            <td>Same privacy-first workflow built for independent shops and mobile mechanics who inspect multiple customer vehicles daily.</td>
            <td><strong>Higher daily car limits</strong> on request&mdash;email <a href="mailto:{sup_email}">{sup_email}</a> with your shop name.</td>
          </tr>
        </tbody>
      </table>
    </div>
    <p class="table-scroll-hint">Swipe horizontally on smaller screens to view all columns.</p>

    <h2 id="trust" class="section-title">Trust, Privacy &amp; Permissions at a Glance</h2>
    <p class="section-sub">OBD Clinic is <strong>privacy-first, closed-source</strong> software (not open-source): our diagnostic rules and custom brand layouts are proprietary, while our permissions, zero-CDN bundled UI, and offline network behavior are strictly minimal and independently verifiable.</p>
    <div class="table-wrap" role="region" aria-label="Permissions and data handling table" tabindex="0">
      <table class="data-table">
        <thead>
          <tr>
            <th scope="col">Permission / Surface</th>
            <th scope="col">Scope</th>
            <th scope="col">Why It&apos;s Needed</th>
            <th scope="col">What We Never Do</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Bluetooth / Nearby Devices</th>
            <td>Android 12+ (<code>neverForLocation</code>)</td>
            <td>Connect to your paired Bluetooth OBD-II adapter and detect your car stereo cue.</td>
            <td><strong>0 idle background scans</strong> on Android 8+, &le;3 known-adapter filters, 30-min car-stereo window, never opens BLE GATT to Classic-only devices, <strong>0 open GATT handles idle</strong>.</td>
          </tr>
          <tr>
            <th scope="row">Location (<code>ACCESS_FINE_LOCATION</code>)</th>
            <td>Android 8&ndash;11 only</td>
            <td>Required by older Android OS versions solely to scan for BLE devices.</td>
            <td><strong>Zero GPS collection.</strong> Coordinates are never read, stored, or transmitted.</td>
          </tr>
          <tr>
            <th scope="row">Notifications</th>
            <td>Android 13+ (optional)</td>
            <td>Show active drive-recording status, critical fault warnings, and end-of-drive summaries.</td>
            <td>Never sends marketing, promo, or re-engagement spam.</td>
          </tr>
          <tr>
            <th scope="row">Internet</th>
            <td>Optional online features only</td>
            <td>NHTSA recalls, car signal files, opt-in Health Checks, Ask AI, or account sync.</td>
            <td>Zero ad SDKs, zero analytics trackers, zero external CDN or font requests inside the app UI.</td>
          </tr>
          <tr>
            <th scope="row">Local Storage &amp; Retention</th>
            <td>On-device</td>
            <td>Stores drive logs, trouble codes, offline PDFs, and cached car files locally.</td>
            <td><strong>Unsynced drives stay on your phone permanently</strong> (never auto-deleted). Only already-synced drives trim locally after 30 days. Export your data from drive #1.</td>
          </tr>
        </tbody>
      </table>
    </div>
    <p class="table-scroll-hint">Swipe horizontally on smaller screens to view all columns.</p>

    <section class="contact-box" aria-label="Engineering privacy and coexistence commitments">
      <p><strong>Zero Insurance / Data-Broker Guarantee:</strong> Never sold or shared with insurance companies, LexisNexis, Verisk, or data brokers; zero GPS collection. Architecturally, OBD Clinic never reads GPS coordinates, never uploads your unique 6-digit VIN serial number, and keeps local drive recordings on your device by default.</p>
      <p><strong>Shared Bluetooth footprint:</strong> Your phone&apos;s Bluetooth is shared with earbuds, smartwatches, car stereos, and sometimes medical BLE devices. On Android 8+, OBD Clinic runs <strong>0 idle timer scans</strong>, filters strictly to adapters this phone has recorded with (<strong>&le;3 filters</strong>), limits car-stereo wakeups to a <strong>30-minute window</strong>, and holds <strong>0 open GATT handles</strong> when idle.</p>
      <p><strong>Permanent local retention, VIN cap &amp; processors:</strong> Unsynced drives remain on your phone permanently; synced drives trim locally after 30 days to keep storage lean. Optional cloud features use <strong>Supabase</strong> (backend/storage), <strong>Google Gemini API</strong> (ephemeral Ask AI), <strong>Resend</strong> (future opt-in email digests at public launch), and public <strong>NHTSA</strong> databases, with VINs truncated to at most <strong>8&ndash;11 characters</strong>.</p>
      <p><strong>Privacy-first, closed-source &amp; verifiable:</strong> OBD Clinic is closed-source (not FOSS), with zero ads, zero trackers, and all UI assets bundled locally. Inspect offline network traffic anytime with NetGuard, RethinkDNS, or Chrome DevTools on the Web Bluetooth app. <a href="privacy.html">Read the OBD Clinic Privacy Policy &rarr;</a> &middot; <a href="privacy.html#delete-account">Delete account &amp; data &rarr;</a></p>
    </section>

    <h2 id="adapters" class="section-title">Supported Bluetooth OBD-II Adapters</h2>
    <p class="section-sub">No expensive proprietary dongle required. Pick a standard <strong>~$25&ndash;$35</strong> Bluetooth OBD-II adapter for everyday use, or bring one you already own.</p>
    <section class="grid-3">
      <article class="card">
        <div class="badges">
          <span class="badge badge-green">Best Everyday Pick</span>
          <span class="price-tag">~$30&ndash;$35</span>
        </div>
        <h3>Vgate iCar Pro BLE</h3>
        <p>Our #1 pick for family cars and everyday drivers. Fast Bluetooth Low Energy connection, works with both Android phones and desktop Chrome/Edge Web Bluetooth, and automatically sleeps when the car turns off so it won&apos;t drain your battery.</p>
      </article>
      <article class="card">
        <div class="badges">
          <span class="badge badge-accent">Pro / Heavy Daily</span>
          <span class="price-tag">~$60&ndash;$140</span>
        </div>
        <h3>OBDLink CX &amp; OBDLink MX+</h3>
        <p>High-throughput adapters with rock-solid multi-ECU speed and battery-saver sleep mode&mdash;ideal if you leave an adapter plugged in full-time for daily background drive capture. <em>(CX is BLE for Android &amp; Web; MX+ is Bluetooth Classic for Android.)</em></p>
      </article>
      <article class="card">
        <div class="badges">
          <span class="badge">Already Own One?</span>
          <span class="price-tag">~$15&ndash;$30</span>
        </div>
        <h3>Standard ELM327 BLE &amp; Classic</h3>
        <p>Works with compliant Bluetooth ELM327 dongles. Built-in link diagnostics automatically detect and repair common clone <code>ATCRA</code> CAN-filter bugs, verify multi-PID batching, and benchmark reply latency under <em>Your scanners</em>.</p>
      </article>
    </section>
    <div class="callout">
      <strong>Bluetooth Only &mdash; No Wi-Fi or Proprietary Dongles:</strong> OBD Clinic requires a standard <strong>Bluetooth</strong> (BLE or Bluetooth Classic) OBD-II adapter. <strong>Wi-Fi adapters</strong> and locked proprietary dongles (such as BlueDriver, Carly, or Fixd) are <strong>not supported</strong>. Desktop Chrome/Edge Web Bluetooth requires a <strong>BLE</strong> adapter.
    </div>

    <h2 id="closed-beta" class="section-title">Join the Android Closed Beta</h2>
    <p class="section-sub">Google Play Closed Testing takes two quick steps. No spam&mdash;you can mute group emails immediately after joining.</p>
    <section class="beta-box">
      <div class="beta-guard">
        <strong>Quick tips so Step 2 works on the first try:</strong>
        <ul>
          <li><strong>Use the exact same Google account</strong> in both Step 1 and Step 2 (the Gmail signed into your Google Play Store).</li>
          <li><strong>Opening from Reddit, Facebook, or Nextdoor?</strong> Tap the menu (<code>&#8943;</code>) and choose <strong>Open in Chrome</strong> first so Google recognizes your account.</li>
          <li><strong>Zero spam:</strong> The Google Group exists only because Google Play requires it to authorize early-access testers.</li>
        </ul>
      </div>
      <div class="grid-2">
        <article class="step-card">
          <div>
            <div class="step-num">Step 1 of 2</div>
            <h3>Join the Tester Google Group</h3>
            <p>Open the official OBD Clinic Beta Google Group, confirm your Play Store Gmail, and tap <strong>Join group</strong> (wait ~10 seconds for access to sync).</p>
          </div>
{group_btn_block}
        </article>
        <article class="step-card">
          <div>
            <div class="step-num">Step 2 of 2</div>
            <h3>Opt In &amp; Install on Google Play</h3>
            <p>Open Google Play with that <strong>same</strong> Google account, tap <strong>Become a tester</strong>, then tap <strong>Download it on Google Play</strong>. <em>(If it says &ldquo;Item not found,&rdquo; tap your top-right profile icon to switch Gmail accounts or wait 1&ndash;2 minutes and refresh.)</em></p>
          </div>
{play_btn_block}
        </article>
      </div>
      <div class="callout callout-emerald">
        <strong>Don&apos;t have an adapter yet?</strong> You can still install OBD Clinic today to explore the app. When not paired to an adapter, it runs <strong>0 background Bluetooth scans</strong> and uses virtually zero battery. Or {callout_web_link}.
      </div>
    </section>
    <p class="beta-footnote"><strong>Android Compatibility:</strong> <strong>Android 7.0+</strong> installs and updates directly through Google Play above. Running an older <strong>Android 6.0</strong> phone? A signed standalone APK is available on request&mdash;email <a href="mailto:{sup_email}">{sup_email}</a>.</p>

    <h2 id="faq" class="section-title">Frequently Asked Questions</h2>

    <h3 class="faq-group-title">Everyday Drivers &amp; Safety</h3>
    <section class="faq-list">
      <details class="faq-item">
        <summary>Will plugging an adapter into my car hurt it, void my warranty, or drain my car battery?</summary>
        <div class="faq-body">
          <p><strong>Software side:</strong> OBD Clinic cannot flash, code, or modify ECU firmware. It is strictly read-only (standard OBD-II + read-only UDS <code>0x22</code> queries, plus standard trouble code clearing), never sends extended-session switches (<code>0x10 03</code>), and never touches steering, airbag, or ADAS modules. Reading OBD-II data does not void your warranty&mdash;though avoid clearing codes right before a dealer warranty visit so the technician can see the original freeze-frame data. <strong>Hardware side:</strong> Use a reputable auto-sleep adapter (like Vgate iCar Pro BLE or OBDLink CX/MX+) rather than leaving an ultra-cheap $5 no-name clone permanently plugged in; if a defective clone ever causes a dash glitch, unplugging it immediately restores the bus.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>How is OBD Clinic better than a free Check Engine Light scan at AutoZone?</summary>
        <div class="faq-body">
          <p>A parts-store scan only pulls basic engine codes for 30 seconds while parked and hands you a code slip. OBD Clinic explains codes in plain English with alphabetical possible causes and typical repair price ranges, checks official NHTSA safety recalls, records full drives automatically to catch intermittent issues, scans supported transmission/hybrid/climate/TPMS modules, and tracks every car in your driveway.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>My Check Engine Light is on&mdash;can OBD Clinic tell me if it&apos;s safe to drive?</summary>
        <div class="faq-body">
          <p>OBD Clinic translates the code into plain English and shows live engine temperature and battery readings so you understand what triggered the light. As a general rule: a <strong>steady</strong> light usually means schedule a check soon, while a <strong>flashing</strong> Check Engine Light, overheating warning, or loss of power means pull over safely and call a mechanic right away. Never operate your phone while driving.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>Will this work on my car, and can I track 2&ndash;4 family cars without per-VIN fees?</summary>
        <div class="faq-body">
          <p>Yes. Every gas and hybrid passenger vehicle sold in the U.S. since 1996 has the standard OBD-II port under the dashboard near the steering wheel. OBD Clinic has <strong>no per-VIN paywalls</strong>&mdash;switch between family vehicles in one tap, each with its own permanent history of drives, trouble codes, and NHTSA recalls.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>What about iPhone, iOS, Apple CarPlay, or Android Auto head units?</summary>
        <div class="faq-body">
          <p>Right now OBD Clinic is <strong>Android (7.0+) + desktop Chrome/Edge Web Bluetooth</strong> only. There is no iPhone/iOS app and no CarPlay or Android Auto head-unit projection app (OBD Clinic is deliberately screen-free while driving, and we are focusing on Android before promising any iOS timeline). If you use an iPhone, you can still use our <strong>free Web Bluetooth version</strong> on any Windows, Mac, Linux, or Chromebook laptop with a BLE adapter. (iPhone Safari does not support Web Bluetooth.)</p>
        </div>
      </details>
    </section>

    <h3 class="faq-group-title">DIY, Hybrid/EV &amp; Technical</h3>
    <section class="faq-list">
      <details class="faq-item">
        <summary>Why use OBD Clinic if I already own Torque Pro or Car Scanner?</summary>
        <div class="faq-body">
          <p>Torque Pro and Car Scanner are great for live windshield-mount gauge dashboards or brand coding. OBD Clinic focuses on <strong>hands-free, longitudinal diagnostics</strong>: automatic whole-drive capture with adaptive sampling, signal sanity checks that filter bogus PIDs, transparent Reading Check coverage, and instant desktop review in Chrome/Edge Web Bluetooth&mdash;without a $60/year subscription.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>Can OBD Clinic do ECU coding, flashing, or bi-directional actuator resets?</summary>
        <div class="faq-body">
          <p><strong>No&mdash;by design.</strong> OBD Clinic is strictly a <strong>read-only diagnostic tool</strong> (plus standard OBD-II trouble code clearing). Parked multi-ECU sweeps use standard OBD-II and read-only UDS (<code>0x22</code>) queries and never send invasive extended-session switches (<code>0x10 03</code>) or touch steering, airbag, or ADAS modules.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>What hybrid, EV, transmission, and TPMS data can it read?</summary>
        <div class="faq-body">
          <p>Depending on what your vehicle&apos;s computers expose, parked multi-ECU sweeps discover supported transmission, hybrid/EV battery, inverter, climate, cluster, and TPMS modules&mdash;such as HV battery state of charge/temperatures, inverter and transmission temps, 12V auxiliary charging behavior, and tire pressures. The built-in <strong>Reading Check</strong> card shows exactly which basic, standard, and brand-specific signals your car answered.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>Will it work with a budget ELM327 / KONNWEI clone, or Wi-Fi adapters?</summary>
        <div class="faq-body">
          <p>Vgate iCar Pro BLE and OBDLink CX/MX+ deliver the best speed and sleep behavior, and standard Bluetooth ELM327 adapters also work&mdash;OBD Clinic automatically repairs common clone <code>ATCRA</code> CAN-filter bugs, verifies multi-PID batching, and benchmarks reply latency under <em>Your scanners</em>. <strong>Wi-Fi adapters and locked proprietary dongles (BlueDriver, Carly, Fixd) are not supported.</strong></p>
        </div>
      </details>
    </section>

    <h3 class="faq-group-title">Used-Car Pre-Purchase &amp; Shops</h3>
    <section class="faq-list">
      <details class="faq-item">
        <summary>Can OBD Clinic tell if a seller recently cleared the Check Engine Light&mdash;and export a PDF offline?</summary>
        <div class="faq-body">
          <p>Yes. OBD Clinic checks <strong>I/M emissions readiness monitors</strong> alongside <strong>Stored (Mode 03)</strong>, <strong>Pending (Mode 07)</strong>, and <strong>Permanent (Mode 0A)</strong> trouble codes&mdash;multiple incomplete monitors or a remaining Mode 0A code can signal a recent clear. You can export a printable multi-page <strong>PDF Vehicle Health Report</strong> (or CSV/JSONL drive log) <strong>100% offline</strong> right from the lot.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>I scan more than 3 customer cars a day&mdash;how do Shop Accounts work?</summary>
        <div class="faq-body">
          <p>Core offline scanning (live data, Mode 03/07/0A codes, I/M readiness, offline PDF reports, and CSV/JSONL exports) has <strong>no daily car limit and requires no account</strong>. Server-side Health Checks and brand-specific Car Files cover up to <strong>3 different cars/day</strong> on a standard signed-in account. Independent shops and mobile mechanics can request a higher-limit <strong>Shop Account</strong> anytime by emailing <a href="mailto:{sup_email}">{sup_email}</a>.</p>
        </div>
      </details>
    </section>

    <h3 class="faq-group-title">Privacy, Permissions &amp; Beta</h3>
    <section class="faq-list">
      <details class="faq-item">
        <summary>How do you make money? Are you selling driving data to insurance companies or planning a post-beta rug-pull?</summary>
        <div class="faq-body">
          <p><strong>Never.</strong> We never sell, rent, or share driving data, VINs, or personal info with insurance companies, telematics brokers (such as LexisNexis or Verisk), or ad networks&mdash;and OBD Clinic collects zero GPS data. Everything that runs locally on your phone (live readings, Mode 03/07/0A codes, I/M readiness, local drive recording, offline PDF reports, and CSV/JSONL exports) has zero ongoing server cost to us, so there is <strong>no forced subscription</strong> and no rug-pull. Optional paid upgrades with real server or AI costs (such as optional Pro features, Ask AI usage via Google Play Billing, or high-volume Shop Accounts) fund development directly&mdash;and you can export all your local logs from drive #1.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>Why does the Google Play URL say <code>com.dmitry.obd2prolink</code>?</summary>
        <div class="faq-body">
          <p>OBD Clinic started as an independent project originally called <em>OBD2 Pro Link</em> before it was renamed to <strong>OBD Clinic</strong> under Dark Silicon Labs. Google Play permanently locks an app&apos;s package ID after the first upload&mdash;changing it would force existing testers to uninstall and lose their local history&mdash;so the original package ID remains in the Play URL. Same independent developer, cleaner product name.</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>Is OBD Clinic open-source, what does Google Sign-In access, and why does Android 8&ndash;11 ask for Location?</summary>
        <div class="faq-body">
          <p>OBD Clinic is <strong>privacy-first, closed-source</strong> software (diagnostic rules and brand layouts are studio IP), with zero ads, zero tracking SDKs, and zero external CDNs. Core scanning and local recording require <strong>no account</strong>. If you opt into Google Sign-In for server Health Checks, brand Car Files, or phone&harr;desktop sync, it uses system-browser PKCE OAuth with minimal scope (<code>openid email profile</code> only&mdash;zero Gmail, Drive, or Contacts access). Android 8&ndash;11 requires Location permission at the OS level solely to scan for BLE devices&mdash;OBD Clinic never collects, stores, or transmits GPS coordinates (and sets <code>neverForLocation</code> on Android 12+). <a href="privacy.html">Read full OBD Clinic Privacy Policy &rarr;</a></p>
        </div>
      </details>
      <details class="faq-item">
        <summary>How do I send beta feedback, bug reports, or vehicle requests?</summary>
        <div class="faq-body">
          <p>Email us anytime at <a href="mailto:{sup_email}">{sup_email}</a>{gh_note}. Include your phone model &amp; Android version, app version (tap the top-left icon &rarr; About), Bluetooth adapter model, and vehicle year/make/model (no full 17-character VIN needed). <em>(Note: <code>{rep_email}</code> is outbound-only for future opt-in email health digests.)</em></p>
        </div>
      </details>
    </section>

    <h2 id="support" class="section-title">Beta Feedback &amp; Support</h2>
    <section class="contact-box">
      <p><strong>Beta Feedback, Bug Reports &amp; Shop Accounts:</strong> <a href="mailto:{sup_email}">{sup_email}</a></p>
      <p><strong>Privacy &amp; Data Deletion:</strong> <a href="mailto:{esc(cfg['legal_email'])}">{esc(cfg['legal_email'])}</a> &middot; <a href="privacy.html#delete-account">Account Deletion Guide</a></p>
      <p><strong>Automated Email Digests (Outbound Only):</strong> <code>{rep_email}</code> <em>(opt-in digests activate at public Play release; do not send support emails there).</em></p>
      <p><strong>GitHub Studio Org:</strong> {f'<a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a>' if gh_safe != '#' else 'Dark Silicon Labs'} <em>(OBD Clinic itself is privacy-first closed-source.)</em></p>
    </section>"""
    domain = str(cfg.get("domain", "")).strip()
    obd_ld = None
    if domain:
        obd_ld = [
            {
                "@context": "https://schema.org",
                "@type": "SoftwareApplication",
                "name": "OBD Clinic",
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Android 7.0+, Web Bluetooth (Chrome, Edge)",
                "url": f"https://{domain}/obd-clinic/",
                "offers": {
                    "@type": "Offer",
                    "price": "0",
                    "priceCurrency": "USD",
                },
                "publisher": {
                    "@type": "Organization",
                    "name": cfg["brand_name"],
                    "url": f"https://{domain}/",
                },
            }
        ]
    return shell_page(
        cfg,
        "OBD Clinic",
        body,
        prefix="../",
        active="obd",
        description="OBD Clinic by Dark Silicon Labs — plain-English OBD2 car diagnostics, hands-free drive recording, read-only multi-ECU scans, and offline PDF reports for Android and Web Bluetooth.",
        canonical_path="/obd-clinic/",
        page_title="OBD Clinic — Plain-English OBD2 Car Diagnostics (Android & Web)",
        json_ld_list=obd_ld,
    )

def build_obd_privacy(cfg):
    llc = esc(cfg["llc_legal_name"])
    eff = esc(cfg["effective_date"])
    sup = esc(cfg["support_email"])
    leg = esc(cfg["legal_email"])
    obd = cfg.get("obd_clinic", {})
    web_raw = str(obd.get("web_app_url", "{{WEB_APP_URL}}")).strip()
    if is_placeholder(web_raw) or not web_raw:
        web_priv_link = f'<a href="mailto:{sup}?subject=OBD%20Clinic%20Web%20App%20Access">OBD Clinic Web App (Request Access)</a>'
    else:
        web_url = safe_url(web_raw)
        web_priv_link = f'<a href="{web_url}" rel="noopener noreferrer">OBD Clinic Web App</a>'
    rep_email = esc(obd.get("reports_email", "reports@darksiliconlabs.com"))
    body = f"""    <article class="legal-doc">
      <h1>OBD Clinic &mdash; Privacy Policy</h1>
      <p class="meta"><strong>Effective Date:</strong> {eff} &middot; <strong>Publisher:</strong> {llc} &middot; <strong>Package:</strong> <code>com.dmitry.obd2prolink</code></p>

      <div class="callout callout-emerald">
        <strong>Summary:</strong> OBD Clinic is an automotive diagnostics app published by {llc}. It shows <strong>no ads</strong>, includes <strong>no third-party advertising or cross-app tracking SDKs</strong>, <strong>never collects GPS location</strong>, and <strong>never sells or shares your driving data with insurance companies, LexisNexis, Verisk, or data brokers</strong>. Diagnostic sharing, server Health Checks, accounts, and email health reports are strictly opt-in (off by default).
      </div>

      <h2>1. Data Collected &amp; How It Is Used</h2>
      <ul>
        <li><strong>On-Device Vehicle Diagnostics &amp; VIN:</strong> When connected to an OBD-II Bluetooth adapter, the app reads vehicle telemetry (RPM, speed, temperatures, fuel trims, battery metrics, fault codes) and the Vehicle Identification Number (VIN) to display live diagnostics and keep local health logs on your phone.</li>
        <li><strong>Opt-In Anonymous Car Data Sharing (Off by Default):</strong> Only if you explicitly turn on <em>Share anonymous car data</em> in Setup or <em>Settings &rarr; App</em>, the app uploads one summary per drive over HTTPS to our <strong>Supabase</strong> backend to improve fault detection and model support. Each upload contains a random app-generated install ID (UUID), the first <strong>11 characters of the VIN</strong> (year/make/model/plant&mdash;never the unique 6-digit vehicle serial number), vehicle make/model/year, odometer reading, per-signal min/max/average ranges, supported PID flags, diagnostic trouble codes, and the name of the OBD-II scanner with how well it answered (reply time, missed replies; never its Bluetooth address). After each drive it also uploads that drive&apos;s compressed full sensor log to private Supabase Storage. VINs in the log are truncated to the first 11 characters. No GPS location, name, or email is included.</li>
        <li><strong>Optional Account (Google Sign-In):</strong> Reading your car, trouble codes, local recording, and offline PDF reports require no account; server Health Checks and proprietary brand Car Files require an account. If you choose to sign in with Google (via system-browser PKCE OAuth), we request minimal scope (<code>openid email profile</code>&mdash;never Gmail, Drive, or Contacts) and store your name and email address with the list of phones and computers you link. Once a phone is linked (by signing in on it or entering a code from the web version), its shared drives belong to your account and are <strong>no longer anonymous</strong>: they appear when you sign in on another device or the web version, and the developer can see which account they belong to. Drives recorded on a computer stay in that browser unless you choose to upload them. If you request a Shop Account, we also store the shop name you provide.</li>
        <li><strong>Optional Automated Email Health Reports (Off by Default):</strong> When enabled at public Play release, if you enter your email address in Settings and confirm via double opt-in, your email address and optional greeting name are stored in Supabase tied to your install ID and delivered via <strong>Resend</strong> (from outbound-only <code>{rep_email}</code>) for monthly vehicle digests, 5,000-mile reports, and post-drive fault alerts. Every email includes a one-tap unsubscribe link.</li>
        <li><strong>Recall &amp; Owner-Complaint Lookup:</strong> To show official U.S. <strong>NHTSA</strong> recalls, owner complaints, and service bulletins, the app sends your vehicle&apos;s year, make, model, and at most the first <strong>11 characters of the VIN</strong> (never the unique 6-digit serial) over HTTPS to our Supabase backend, which queries NHTSA and caches results per model for 7 days without storing personal identifiers. On desktop Web Bluetooth, requesting brand signal sets sends year, make, model, and the first <strong>8 VIN characters</strong> (year/make/model kept up to 2 days for car-count limits).</li>
        <li><strong>Health Checks:</strong> Health findings are computed on our server and require an account. Only if you turn on <em>Share anonymous car data</em> or tap <em>Turn on health checks</em>, the app or web version sends recent drive summary numbers (min/max/average, drive start/length), vehicle year/make/model/engine/nickname, trouble codes, your responses to earlier findings, the random install ID, and a scrambled car code derived from the first 11 VIN characters (never the raw VIN or location). The server responds immediately without storing the readings. For anti-abuse integrity, it retains drive start/length and a one-way fingerprint for 7 days, scrambled car code + Y/M/M for up to 2 days (to enforce the 3 cars/day standard limit; higher for Shop Accounts), scrambled IP request counts for up to 2 days, and a pause note if impossible/synthetic drives trigger a pause.</li>
        <li><strong>Reading Check &amp; Opt-In Platform Discovery:</strong> Only with <em>Share anonymous car data</em> enabled: Reading Check compares recorded readings against expected signals using the first 11 VIN characters so missing signals can be retried; Shared Platform Discovery shares which read-only diagnostic requests your car&apos;s modules answered, learned signal labels, and module part/software numbers (never serial numbers or full VIN), keyed by install ID + first 8 VIN characters + model year.</li>
        <li><strong>Optional Ask AI Assistant:</strong> If you tap <em>Ask AI</em>, the question you type and a scrubbed snapshot of current vehicle readings (with identifying fields removed) are sent over HTTPS through our Supabase backend to the <strong>Google Gemini API</strong> to generate an answer. Your question text is <strong>not</strong> stored on our servers; we store only per-install usage counts and token totals to enforce plan limits.</li>
        <li><strong>In-App Purchases &amp; Optional Upgrades:</strong> Core local diagnostics have no forced subscription. Optional Pro and AI Add-on upgrades are processed by <strong>Google Play Billing</strong>; we verify purchase tokens server-side with Google Play and store entitlement status in Supabase tied to your install ID. We never see or store payment card details.</li>
        <li><strong>VIN Specification Lookup &amp; Car Files:</strong> Unfamiliar vehicles may be decoded via the public U.S. <strong>NHTSA vPIC</strong> service using only the first 11 VIN characters. Car Files (brand-specific read-only signal definitions) are fetched from our server using the first 8 VIN characters, Y/M/M/engine, and install ID, cached encrypted on your device for offline reuse, and deleted when you sign out.</li>
        <li><strong>Zero-CDN Bundled Interface:</strong> All screens, styles, fonts, and charts are bundled inside the app. Offline scans generate zero outbound network traffic.</li>
      </ul>

      <h2>2. Device Permissions</h2>
      <ul>
        <li><strong>Bluetooth / Nearby Devices:</strong> Used exclusively to connect to your paired Bluetooth OBD-II adapter and detect your car stereo cue. On Android 8+, OBD Clinic runs 0 idle timer scans, &le;3 known-adapter filters, and holds 0 open GATT handles when idle.</li>
        <li><strong>Location (Android 8&ndash;11 Only):</strong> Requested on older Android OS versions solely because Android requires Location permission to scan for BLE devices. OBD Clinic <strong>never</strong> collects, stores, or transmits GPS coordinates (and declares <code>neverForLocation</code> on Android 12+).</li>
        <li><strong>Notifications (Android 13+, Optional):</strong> Used for active drive-recording status, critical fault warnings, and end-of-drive summaries&mdash;never marketing spam.</li>
      </ul>

      <h2>3. Data Sharing, Retention &amp; Local Trim</h2>
      <ul>
        <li><strong>Zero Insurance / Data-Broker Sharing:</strong> Data is never sold, rented, or shared with insurance companies, telematics brokers (such as LexisNexis or Verisk), advertisers, or data brokers.</li>
        <li><strong>Service Providers Only:</strong> We use <strong>Supabase</strong> (database, sign-in, serverless functions, private storage), <strong>Google Sign-In</strong> (only if you create an account), <strong>Google Gemini API</strong> (only when you tap Ask AI), <strong>Resend</strong> (only if you opt into email health reports), <strong>NHTSA</strong> public APIs (recalls/vPIC), and <strong>Google Play</strong> (billing verification).</li>
        <li><strong>Local Retention &amp; 30-Day Synced Trim:</strong> Unsynced drives stay on your phone permanently and are never auto-deleted. Already-synced drives trim locally after <strong>30 days</strong> to keep phone storage lean. You can export your data (PDF/CSV/JSONL) from drive #1.</li>
        <li><strong>In-App Shared Data Deletion:</strong> Turn off <em>Share anonymous car data</em> anytime and tap <strong>Delete my shared data</strong> in <em>Settings &rarr; App</em>. This immediately deletes your install record, vehicles, drive summaries, full drive logs, health reports, and email report preferences from Supabase. De-identified scanner performance stats (scanner model name, reply time, missed replies, readings/min, vehicle Y/M/M, app version, and month&mdash;with no user, install, VIN, or drive identifier) are retained.</li>
        <li><strong>Data on Your Phone:</strong> Clear app storage in Android settings or uninstall OBD Clinic.</li>
      </ul>

      <h2 id="delete-account">4. Delete Your OBD Clinic Account and Data</h2>
      <p>You can permanently delete your OBD Clinic account and synced data in any of three ways:</p>
      <ol>
        <li><strong>In the Android app:</strong> Open <em>Settings &rarr; App &rarr; Your account</em>, tap <em>Delete account</em>, confirm Google Sign-In, type <code>DELETE</code>, and tap <em>Delete everything</em>.</li>
        <li><strong>On the Web Bluetooth app:</strong> Open the {web_priv_link}, sign in, tap your name &rarr; <em>Delete account</em>, and type <code>DELETE</code> to confirm.</li>
        <li><strong>By email (without the app):</strong> Email <a href="mailto:{leg}?subject=Delete%20my%20OBD%20Clinic%20account">{leg}</a> from your account&apos;s email address and request account deletion.</li>
      </ol>
      <p><strong>Deleted immediately:</strong> Your name and email address, account settings, linked phones/computers list, and from every linked device all vehicles, drive summaries, full drive logs, health reports, and email report preferences.</p>
      <p><strong>Retained (de-identified or anti-abuse):</strong></p>
      <ul>
        <li>De-identified scanner performance statistics (<code>scanner_history</code>) with nothing that identifies you, your phone, your VIN, or a drive.</li>
        <li>Records keyed only by random install ID (without your name or email): Google Play purchase entitlement records, Ask AI usage counts, and opt-in shared platform discovery capabilities.</li>
        <li>If Health Checks were paused due to impossible/synthetic drives, a pause note and reason under a random ID, plus short-lived (2&ndash;7 day) anti-abuse counters described in Section 1.</li>
      </ul>
      <p>To also request removal of records stored under your random install ID, email <a href="mailto:{leg}">{leg}</a>.</p>

      <h2>5. Contact</h2>
      <p>{llc}<br>Privacy &amp; Data Deletion: <a href="mailto:{leg}">{leg}</a><br>General Support &amp; Beta Feedback: <a href="mailto:{sup}">{sup}</a><br><a href="./">&larr; Back to OBD Clinic</a> &middot; <a href="../privacy.html">Studio Privacy Policy</a></p>
    </article>"""
    return shell_page(
        cfg,
        "OBD Clinic Privacy Policy",
        body,
        prefix="../",
        active="privacy",
        description="OBD Clinic Privacy Policy — how Dark Silicon Labs handles local vehicle diagnostics, optional Google Sign-In, Supabase storage, Gemini Ask AI, NHTSA lookups, and account deletion.",
        canonical_path="/obd-clinic/privacy.html",
        page_title=f"OBD Clinic Privacy Policy — {cfg['brand_name']}",
    )

def build_privacy(cfg):
    llc = esc(cfg["llc_legal_name"])
    eff = esc(cfg["effective_date"])
    sup = esc(cfg["support_email"])
    leg = esc(cfg["legal_email"])
    addr = esc(cfg["business_address"])
    obd_link = ' (see the <a href="obd-clinic/privacy.html">OBD Clinic Privacy Policy</a> and <a href="obd-clinic/privacy.html#delete-account">Account Deletion Guide</a>)' if cfg.get("obd_clinic") else ""
    body = f"""    <article class="legal-doc">
      <h1>Privacy Policy</h1>
      <p class="meta"><strong>Effective Date:</strong> {eff} &middot; <strong>Publisher:</strong> {llc}</p>

      <p>{llc} ("we," "us," or "our") builds privacy-first mobile and web software. This Privacy Policy explains how our applications and websites handle information.</p>

      <h2>1. Local-First Design &amp; Data We Do Not Collect</h2>
      <ul>
        <li><strong>On-device processing where possible:</strong> Many of our utilities (including browser-based calculators, tax estimators, and local diagnostic apps) process your inputs directly on your device.</li>
        <li><strong>No sale of personal data:</strong> We do not sell, rent, or trade personal information to third parties, insurance companies, telematics brokers (such as LexisNexis or Verisk), or data brokers.</li>
        <li><strong>No third-party ad trackers:</strong> Our studio website and offline apps do not embed third-party advertising networks or behavioral tracking pixels.</li>
      </ul>

      <h2>2. This Website and Each App</h2>
      <ul>
        <li><strong>This website:</strong> has no cookies, analytics or tracking scripts. It is hosted on GitHub Pages, and GitHub may log visitors&apos; IP addresses for security under the GitHub Privacy Statement.</li>
        <li><strong>Each app:</strong> has its own privacy notice{obd_link}, shown in the app or on its store listing, that lists exactly what that app collects, why, and where it is sent. Where an app&apos;s notice differs from this page, the app&apos;s notice applies to that app.</li>
        <li><strong>Paid features:</strong> if an app offers optional paid upgrades or plans, billing is handled by Google Play or another store under its own privacy policy.</li>
      </ul>

      <h2>3. Data Retention &amp; Deletion</h2>
      <p>Data stored locally on your phone or browser remains under your control and can be cleared at any time via in-app reset controls or by uninstalling the app. For any account or support-email records you have sent us, email <a href="mailto:{leg}">{leg}</a> to request access or deletion.</p>

      <h2>4. Children&apos;s Privacy</h2>
      <p>Our applications are not directed to children under 13, and we do not knowingly collect personal information from children.</p>

      <h2>5. Contact Us</h2>
      <p>{llc}<br>{addr + "<br>" if addr else ""}Privacy &amp; Legal: <a href="mailto:{leg}">{leg}</a><br>Support: <a href="mailto:{sup}">{sup}</a></p>
    </article>"""
    return shell_page(
        cfg,
        "Privacy Policy",
        body,
        prefix="",
        active="privacy",
        description=f"Privacy Policy for {cfg['brand_name']} websites and local-first software — zero ads, zero trackers, zero data-broker sharing, and transparent opt-in data handling.",
        canonical_path="/privacy.html",
    )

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
    return shell_page(
        cfg,
        "Terms of Service",
        body,
        prefix="",
        active="terms",
        description=f"Terms of Service for {cfg['brand_name']} websites and applications, including automotive diagnostic and informational tool disclaimers.",
        canonical_path="/terms.html",
    )

def check_privacy_and_placeholders(dist_dir, allow_placeholders, strict_placeholders=False, cfg=None):
    # Ensure no placeholder brackets, external CDNs, inline styles, personal leaks, or patent-risky phrases exist
    placeholder_pat = re.compile(r"\[(?:STUDIO_NAME|CMRA STREET ADDRESS|BUSINESS PHONE)|\+1 \(000\) 000-0000")
    mustache_pat = re.compile(r"\{\{[A-Z0-9_]+\}\}")
    cdn_pat = re.compile(r"https?://(?:fonts\.googleapis\.com|cdn\.jsdelivr\.net|unpkg\.com|cdnjs\.cloudflare\.com)")
    personal_leak_pat = re.compile(
        r"dsolovyo-debug\.github\.io|dsolovyo@gmail\.com|(?<!com\.)dmitry(?!\.obd2prolink)|solovyov",
        re.IGNORECASE,
    )
    inline_style_pat = re.compile(r"\sstyle\s*=", re.IGNORECASE)
    patent_pat = re.compile(
        r"ranks?\s+(?:most\s+likely|fixes?|repairs?)|most\s+(?:likely|common)\s+fix(?:es)?|"
        r"likely\s+fix(?:es)?|top\s+fix(?:es)?|verified\s+fix(?:es)?|"
        r"fix\s+probabilit|repair\s+scor|mileage[- ]based\s+(?:failure|repair|predict)|"
        r"predicts?\s+(?:repairs?|failures?)\s+by\s+mileage|learns?\s+from\s+(?:user\s+|owner\s+)?repairs?|"
        r"crowdsourced\s+(?:fix|repair)",
        re.IGNORECASE,
    )
    if strict_placeholders and cfg is not None and mustache_pat.search(json.dumps(cfg)):
        raise SystemExit("ERROR: Unfilled {{...}} placeholder detected in config (--strict-placeholders).")
    pages = ["index.html", "privacy.html", "terms.html"]
    if os.path.exists(os.path.join(dist_dir, "obd-clinic", "index.html")):
        pages.append(os.path.join("obd-clinic", "index.html"))
    if os.path.exists(os.path.join(dist_dir, "obd-clinic", "privacy.html")):
        pages.append(os.path.join("obd-clinic", "privacy.html"))

    for fname in pages:
        with open(os.path.join(dist_dir, fname), "r", encoding="utf-8") as f:
            txt = f.read()
        if not allow_placeholders and placeholder_pat.search(txt):
            raise SystemExit(f"ERROR: Unfilled placeholder detected in {fname}. Edit config.json before production deploy.")
        if mustache_pat.search(txt):
            raise SystemExit(f"ERROR: Raw {{{{...}}}} token leaked into rendered {fname}.")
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
    p.add_argument("--strict-placeholders", action="store_true", help="Fail if any {{...}} token remains in built HTML")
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
        with open(os.path.join(obd_dir, "privacy.html"), "w", encoding="utf-8") as f:
            f.write(build_obd_privacy(cfg))
        built_files.extend(["obd-clinic/index.html", "obd-clinic/privacy.html"])

    with open(os.path.join(args.out, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")
    if cfg.get("domain"):
        dom = cfg["domain"].strip()
        lastmod = esc(cfg.get("build_date", "2027-01-02"))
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
            urls.insert(2, (f"https://{dom}/obd-clinic/privacy.html", "monthly", "0.6"))
        url_entries = "\n".join(
            f"  <url>\n    <loc>{esc(u)}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
            for u, freq, prio in urls
        )
        with open(os.path.join(args.out, "sitemap.xml"), "w", encoding="utf-8") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_entries}\n</urlset>\n')

    check_privacy_and_placeholders(args.out, args.allow_placeholders, strict_placeholders=args.strict_placeholders, cfg=cfg)
    print(f"Built static studio site into {args.out}/ ({', '.join(built_files)})")

if __name__ == "__main__":
    main()
