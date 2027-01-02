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
        <p>Plain-English car diagnostics for Android and desktop Chrome/Edge. Works with your own standard Bluetooth OBD-II adapter (OBDLink, Vgate, or ELM327—no proprietary dongle), runs read-only checks beyond the engine light, records whole drives hands-free, and exports 100% offline PDF reports with zero subscriptions.</p>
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
      <div class="eyebrow"><span class="eyebrow-dot" aria-hidden="true"></span> Android Closed Beta &amp; Free Desktop Web App</div>
      <h1>OBD Clinic</h1>
      <p class="lead">Plain-English car health checks from a standard ~$25&ndash;$35 Bluetooth plug-in adapter. Understand Check Engine Lights, browse alphabetical possible causes with typical repair price ranges, record drives hands-free, and check beyond the engine (transmission, hybrid battery, climate, and TPMS)&mdash;read-only, ad-free, and no subscriptions required.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="#closed-beta">Join Android Closed Beta</a>
        <a class="btn btn-secondary" href="{web_url}" rel="noopener noreferrer">Try Free Web App (Chrome / Edge)</a>
      </div>
      <div class="spec-strip">
        <span class="pill pill-green">No Subscriptions</span>
        <span class="pill pill-green">Read-Only Safe</span>
        <span class="pill">BYO Bluetooth Adapter</span>
        <span class="pill">Works on Laptop (Chrome / Edge)</span>
        <span class="pill">Zero Ads &middot; No GPS Tracking</span>
      </div>
    </section>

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
        <p>Open OBD Clinic on your Android phone&mdash;or try it in 60 seconds with zero install in <strong>Chrome or Edge</strong> on a Windows, Mac, Linux, or Chromebook laptop. No account is required, and it stays polite around your car stereo and earbuds.</p>
      </article>
      <article class="card">
        <div class="step-badge" aria-hidden="true">3</div>
        <h3>Read Plain-English Results &amp; Keep a Health Log</h3>
        <p>See what any Check Engine Light code means, review an alphabetical list of possible causes with typical repair price ranges, check official NHTSA safety recalls, and let OBD Clinic quietly record drives so intermittent issues don&apos;t vanish at the shop.</p>
      </article>
    </section>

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
        <p>A fast, no-nonsense Bluetooth companion for mobile calls and service bays that respects your trade and never pushes fake ranked-fix gimmicks.</p>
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
            <td class="col-highlight"><strong>No subscription</strong>, no per-VIN fees, zero ads/GPS</td>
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
            <td>Official NHTSA safety recalls &amp; owner complaints, NHTSA VIN spec decode, public OBDb signal sets, and optional <em>Ask AI</em> (only when you tap it).</td>
            <td><strong>Unlimited lookups.</strong> Sends year/make/model + at most the <strong>first 8&ndash;11 VIN characters</strong> (never your unique 6-digit serial).</td>
          </tr>
          <tr>
            <th scope="row">Standard Account (Optional Google Sign-In)</th>
            <td>Optional Google Sign-In</td>
            <td>Everything above + server-computed plain-English <strong>Health Checks &amp; Trends</strong>, proprietary multi-ECU brand Car Files (cached encrypted for offline reuse), phone &harr; desktop Web Bluetooth sync, and optional double opt-in email health digests.</td>
            <td><strong>Up to 3 different cars / day</strong> for server Health Checks &amp; brand Car Files. <em>Note:</em> Linking a phone ties its shared drives to your account (no longer anonymous). Full in-app data/account deletion built in.</td>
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

    <section class="contact-box" aria-label="Engineering privacy and coexistence commitments">
      <p><strong>Shared Bluetooth footprint:</strong> Your phone&apos;s Bluetooth is shared with earbuds, smartwatches, car stereos, and sometimes medical BLE devices. On Android 8+, OBD Clinic runs <strong>0 idle timer scans</strong>, filters strictly to adapters this phone has recorded with (<strong>&le;3 filters</strong>), limits car-stereo wakeups to a <strong>30-minute window</strong>, and holds <strong>0 open GATT handles</strong> when idle.</p>
      <p><strong>Permanent local retention &amp; VIN cap:</strong> Unsynced drives remain on your phone permanently; synced drives trim locally after 30 days to keep storage lean. Optional cloud lookups truncate VINs to at most <strong>8&ndash;11 characters</strong>&mdash;never your unique 6-digit vehicle serial number.</p>
      <p><strong>Privacy-first, closed-source &amp; verifiable:</strong> OBD Clinic is closed-source (not FOSS), with zero ads, zero trackers, and all UI assets bundled locally. Inspect offline network traffic anytime with NetGuard, RethinkDNS, or Chrome DevTools on the Web Bluetooth app. <a href="../privacy.html">Read the studio Privacy Policy &rarr;</a></p>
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
          <div class="btn-row">
            <a class="btn btn-primary" href="{group_url}" rel="noopener noreferrer">Join Google Group &rarr;</a>
          </div>
        </article>
        <article class="step-card">
          <div>
            <div class="step-num">Step 2 of 2</div>
            <h3>Opt In &amp; Install on Google Play</h3>
            <p>Open Google Play with that <strong>same</strong> Google account, tap <strong>Become a tester</strong>, then tap <strong>Download it on Google Play</strong>. <em>(If it says &ldquo;Item not found,&rdquo; tap your top-right profile icon to switch Gmail accounts or wait 1&ndash;2 minutes and refresh.)</em></p>
          </div>
          <div class="btn-row">
            <a class="btn btn-primary" href="{play_url}" rel="noopener noreferrer">Opt In on Google Play &rarr;</a>
          </div>
        </article>
      </div>
      <div class="callout callout-emerald">
        <strong>Don&apos;t have an adapter yet?</strong> You can still install OBD Clinic today to explore the app. When not paired to an adapter, it runs <strong>0 background Bluetooth scans</strong> and uses virtually zero battery. Or test it in 60 seconds with zero install in <a href="{web_url}" rel="noopener noreferrer">Chrome / Edge Web Bluetooth</a>.
      </div>
    </section>
    <p class="beta-footnote"><strong>Android Compatibility:</strong> <strong>Android 7.0+</strong> installs and updates directly through Google Play above. Running an older <strong>Android 6.0</strong> phone? A signed standalone APK is available on request&mdash;email <a href="mailto:{sup_email}">{sup_email}</a>.</p>

    <h2 id="faq" class="section-title">Frequently Asked Questions</h2>

    <h3 class="faq-group-title">Everyday Drivers &amp; Safety</h3>
    <section class="faq-list">
      <details class="faq-item">
        <summary>Will plugging an adapter into my car hurt it, void my warranty, or drain my car battery?</summary>
        <div class="faq-body">
          <p>No. OBD Clinic is read-only (plus standard trouble code clearing)&mdash;it listens to the same diagnostic port your mechanic and state inspection station use, and will not void your warranty. To avoid battery drain when parked for days, either unplug the adapter when finished or choose an adapter with automatic sleep mode (like the Vgate iCar Pro BLE or OBDLink CX/MX+).</p>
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
        <summary>I have an iPhone&mdash;can I still use OBD Clinic?</summary>
        <div class="faq-body">
          <p>There is no iPhone app yet (Android 7.0+ via Google Play). However, if you have a Windows, Mac, Linux, or Chromebook laptop with Bluetooth and a BLE adapter, you can use our <strong>free Web Bluetooth version</strong> directly in Google Chrome or Microsoft Edge with no software download required. (iPhone Safari does not support Web Bluetooth.)</p>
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
        <summary>Is OBD Clinic open-source, and why does Android 8&ndash;11 ask for Location permission?</summary>
        <div class="faq-body">
          <p>OBD Clinic is <strong>privacy-first, closed-source</strong> software (diagnostic rules and brand layouts are studio IP), with zero ads, zero tracking SDKs, and zero external CDNs. Android 8&ndash;11 requires Location permission at the OS level solely to scan for BLE devices&mdash;OBD Clinic never collects, stores, or transmits GPS coordinates (and sets <code>neverForLocation</code> on Android 12+).</p>
        </div>
      </details>
      <details class="faq-item">
        <summary>How do I send beta feedback, bug reports, or vehicle requests?</summary>
        <div class="faq-body">
          <p>Email us anytime at <a href="mailto:{rep_email}">{rep_email}</a> or <a href="mailto:{sup_email}">{sup_email}</a>{gh_note}. Include your phone model &amp; Android version, app version (tap the top-left icon &rarr; About), Bluetooth adapter model, and vehicle year/make/model (no full 17-character VIN needed).</p>
        </div>
      </details>
    </section>

    <h2 class="section-title">Beta Feedback &amp; Support</h2>
    <section class="contact-box">
      <p><strong>Reports &amp; Beta Feedback:</strong> <a href="mailto:{rep_email}">{rep_email}</a></p>
      <p><strong>General Support &amp; Shop Accounts:</strong> <a href="mailto:{sup_email}">{sup_email}</a></p>
      <p><strong>GitHub Studio Org:</strong> {f'<a href="{gh_safe}" rel="noopener noreferrer">{gh_safe}</a>' if gh_safe != '#' else 'Dark Silicon Labs'} <em>(OBD Clinic itself is privacy-first closed-source.)</em></p>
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
