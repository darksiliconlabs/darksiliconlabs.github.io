# Persona Review 02 — Skeptical DIY Mechanic, Car Enthusiast & Hybrid/EV Owner

**Reviewer Lens:** Experienced DIYer / wrench-turner / hybrid or EV owner who already keeps an OBDLink MX+/CX, Vgate iCar Pro BLE, or budget ELM327 dongle in the car, has used **Torque Pro**, **Car Scanner ELM OBD2**, **BlueDriver**, **Carly**, or **Dr. Prius**, and immediately spots generic "plain-English OBD2 app" marketing fluff.

**Scope Audited:** `config.darksiliconlabs.json`, `build.py`, `dist/index.html`, `dist/obd-clinic/index.html`, and `launch-kit/README.md`, `01-brand-and-handles.md`, `02-play-store-listing.md`, `03-reddit-and-forum-posts.md`, `04-launch-sequence.md`.

**Compliance Check:** All proposed copy below strictly respects the patent guardrail (no repair ranking, no fix-frequency scoring, no mileage-based failure prediction), exposes zero proprietary vault rules/thresholds or personal/client vehicles, and avoids "LLC" in public copy.

---

## 1. Executive Verdict: Why a Skeptical DIYer Currently Bounces

Right now, `darksiliconlabs.com/obd-clinic/` reads well for a casual driver, but to someone who already paid $5 for Torque Pro or $6 for Car Scanner Pro, **it sounds like a consumer Fixd-style code reader**. The actual engineering differentiators that would make an enthusiast install it *alongside* or *instead of* their current app are either hidden or softened into vague marketing phrases:

1. **"Plain-English car diagnostics"** is the hero hook, which enthusiasts associate with dumbed-down Mode 01/03 code lookup apps.
2. **"Multi-ECU deep scans"** doesn't mention **read-only UDS (`0x22`) safety** (never sending `0x10 03` extended session switches that light up ABS/ESC dash warnings, and staying off steering/airbag/ADAS modules) or **TPMS / inverter / transmission / HV battery** visibility.
3. **"Hands-free drive recording"** doesn't contrast against Torque/Car Scanner's manual-dashboard workflow (full ignition-on to ignition-off capture, adaptive sampling on long trips so multi-hour drives stay lean without dropping transient spikes, and clean shutdown backoff).
4. **"Works around common firmware quirks"** is too vague—naming **`ATCRA` CAN-filter recovery**, **multi-PID batching**, and **per-adapter latency/drop benchmarking** instantly proves the author actually knows ELM327 hardware.
5. **No signal-trust story:** Enthusiasts have all been burned by community PID CSVs that display garbage values (e.g., mis-scaled 12V readings or frozen bytes). Explaining that OBD Clinic cross-checks auxiliary 12V signals against standard ECU voltage and flags stuck/unverified signals is a massive credibility win.
6. **No honest scope boundary:** Enthusiasts will immediately ask *"Can it do BMW/VAG coding, EPB retraction, or bi-directional actuator tests?"* and *"Does it work with Wi-Fi adapters?"* Neither is answered on the landing page.
7. **No comparison table:** Every DIYer mentally compares a new OBD app to Torque Pro, Car Scanner, BlueDriver, Carly, and Dr. Prius. If the site doesn't frame that honestly, Reddit comments will do it for you.

---

## 2. File-by-File Audit (Fluff vs. Hard Proof Points)

### A. `config.darksiliconlabs.json` & `dist/index.html`
- **Current fluff:** Telemetry panel shows `Health Checks: Plain English`, `Drive Capture: Hands-Free`, `ECU Coverage: Multi-Module`.
- **Gap:** Zero mention of **standard Bluetooth adapter support (no proprietary dongle)**, **read-only ECU safety**, or **local drive export**.
- **Suggested micro-upgrade:** Add a row or swap one generic label in the spotlight copy to emphasize *"Works with your existing OBDLink, Vgate, or ELM327 Bluetooth adapter—no proprietary dongle and no forced subscription."*

### B. `build.py` -> `dist/obd-clinic/index.html`
- **Hero & Spec Strip:** Good platform clarity (`Android 7+`, `Android 6 Sideload`, `Chrome & Edge Web Bluetooth`), but no mention of **Read-Only Safe** or **BYO Bluetooth Adapter**.
- **Feature Cards ("What OBD Clinic Does"):**
  - *Multi-ECU Deep Scans:* Needs to explicitly name **engine, transmission, hybrid/EV battery & inverter, climate, TPMS, and instrument modules** (where supported) and state **read-only UDS (`0x22`) queries—never writes to ECUs or triggers unsafe diagnostic sessions**.
  - *Hands-Free Drive Recording:* Should explicitly note **whole-drive capture (up to 4 hours per log) with adaptive sampling on long trips** and **local permanent retention + export**.
  - *Missing proof points:* **Reading Check** (transparency on Basic / Standard / Brand-specific signals your car actually reports) and **Signal Sanity / Trust Checks** aren't even mentioned on the web page, even though they're in the Play Store listing and app!
- **Adapters Section (`#adapters`):**
  - Upgrade *"work around common firmware quirks"* -> *"automatic `ATCRA` CAN-filter recovery for budget clones, multi-PID request batching when verified by both car and adapter, and built-in reply-latency & dropped-frame diagnostics."*
  - **Critical omission:** Explicitly state **"Not supported: Wi-Fi adapters and locked proprietary dongles (e.g., BlueDriver, Carly, Fixd)"** right below the adapter cards. Leaving Wi-Fi out of the landing page guarantees avoidable support emails.
- **FAQ (`#faq`):** Currently 4 basic/admin questions. Needs 4–5 hard technical FAQs (provided in Section 5 below).

### C. `launch-kit/01-brand-and-handles.md`
- Voice guidelines are strong ("calm, technical, direct, mechanic-respecting").
- **Gap:** Add two messaging pillars to Section 2:
  - **Read-only safety:** *"Read-only standard OBD-II and UDS (`0x22`) queries plus standard DTC clearing. Never flashes ECUs, never codes modules, and never sends invasive session switches to safety-critical systems."*
  - **Verified signals over raw dumps:** *"Cross-checks auxiliary readings against standard ECU values and flags doubtful or static signals instead of showing misleading numbers."*

### D. `launch-kit/02-play-store-listing.md`
- Strong baseline (mentions Wi-Fi exclusion, Reading Check, scanner speed).
- **Gaps to close before Gate 4:**
  - Add **TPMS** and **inverter/EV thermal** mentions alongside hybrid battery metrics.
  - Add one explicit sentence under *Multi-ECU Deep Scans*: *"Read-only diagnostics (plus standard DTC clearing)—does not perform ECU coding or bi-directional actuator resets."* This prevents 1-star reviews from users expecting Carly/OBDeleven coding.
  - Mention **exportable drive logs** directly in the *Automatic, Hands-Free Drive Recording* bullets (not buried in Privacy).
  - In **Screenshot #5 (Live Telemetry & Trends)**, explicitly show a hybrid/thermal multi-signal trace (e.g., coolant + transmission/inverter temp + 12V voltage) to appeal visually to enthusiasts browsing Play.

### E. `launch-kit/03-reddit-and-forum-posts.md`
- Wave 1 posts (`r/AndroidClosedTesting`, `r/TestersCommunity`, `r/alphaandbetausers`) are well-calibrated for Play's 14-day gate.
- **Wave 2 (`r/obd2`, `r/hybrids`, `r/AndroidAuto`, XDA):** Respectful and non-spammy, but their hooks are still slightly soft. Enthusiast subreddits reward **leading with the specific engineering problem you solved** and **answering the obvious comparison question ("Why not Car Scanner / Torque / Dr. Prius?") inside the post itself**. Full upgraded drafts are in Section 6 below.

### F. `launch-kit/04-launch-sequence.md`
- Gate sequence is solid.
- **Gap in Gate 3:** Add a 3-line **tester report template** to Wave 2 posts (`Year/Make/Model/Trim`, `Adapter model + Classic vs BLE`, `Modules shown in Reading Check + any latency/drop notes`) so enthusiast feedback lands cleanly and actionably.

---

## 3. Ready-to-Use Copy: Honest "How OBD Clinic Compares" Table

*(Fair, accurate, non-defamatory, patent-safe. Designed for a new section on `darksiliconlabs.com/obd-clinic/` between `#adapters` and `#faq`, or linked from Wave 2 posts.)*

> **Section heading:** How OBD Clinic Compares
> **Subtitle:** Every OBD-II tool has a sweet spot. Many drivers run OBD Clinic alongside a live-gauge or coding app—here is where it fits honestly.

| Capability | **OBD Clinic** | **Torque Pro** | **Car Scanner ELM OBD2** | **BlueDriver** | **Carly** | **Dr. Prius / Hybrid Assistant** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Strength** | Hands-free whole-drive logging, longitudinal health history & multi-ECU visibility | Customizable live gauge dashboards & track/boost overlays | Broad multi-ECU profiles, live gauges & select coding | Polished consumer DTC reports paired with its own dongle | Brand-specific coding, customizations & multi-ECU scans | Deep Toyota/Lexus (and select) HV pack cell testing |
| **Adapter Hardware** | BYO Bluetooth Classic / BLE (OBDLink, Vgate, ELM327) | BYO Bluetooth Classic / BLE / Wi-Fi | BYO Bluetooth Classic / BLE / Wi-Fi | Proprietary BlueDriver dongle required | Proprietary Carly adapter required | BYO Bluetooth (OBDLink / Vgate recommended) |
| **Hands-Free Whole-Drive Recording** | **Built-in** (auto-starts on drive, adaptive sampling, polite idle BT) | Manual start / plugin setup | Manual session connect & log | Manual scan / live session | Manual scan | Manual trip session |
| **Multi-ECU Depth** | Read-only parked sweeps (engine, trans, hybrid/EV, climate, cluster, TPMS where supported) | Engine + user-imported custom PID CSVs | Broad multi-ECU & custom PIDs | Multi-ECU (varies by make/year) | Broad multi-ECU + coding | Deep hybrid/HV pack (narrower vehicle list) |
| **ECU Coding / Bi-Directional** | **No** (read-only + standard DTC clear by design) | No | Select coding on supported makes | No | **Yes** (core focus) | Limited (e.g., battery fan/beep on select models) |
| **Desktop Web App** | **Yes** (free Chrome/Edge Web Bluetooth, zero install) | No | No | No | No | No |
| **Pricing Model** | Free core diagnostics, logging & Web app; no forced subscription | One-time purchase (~$5) | Free tier + one-time Pro or subscription | Hardware cost (~$100+); no app sub | Annual subscription (~$60–$100+/yr) | Free tier + one-time unlock |
| **Privacy & Ads** | Zero ads, zero GPS tracking, local-first + export | No ads (Pro); local logs | Ads in free tier | Account-centric | Account + subscription | Minimal; local focus |

*Bottom note:* **Running Torque Pro or Car Scanner already?** Keep them for custom track dashboards or brand coding—use OBD Clinic as your hands-free background drive recorder, multi-ECU Reading Check, and desktop Web Bluetooth companion.

---

## 4. Ready-to-Use Copy: DIY / Enthusiast & Hybrid Owner "Who This Is For" Card

*(Drop into a "Who OBD Clinic Is Built For" grid on `darksiliconlabs.com/obd-clinic/`, alongside the Everyday Driver and Used-Car Buyer cards from peer reviewers.)*

```html
<article class="card">
  <div class="badges">
    <span class="badge badge-accent">DIY &amp; Enthusiasts</span>
    <span class="badge badge-green">Hybrid / EV Ready</span>
  </div>
  <h3>DIY Mechanics &amp; Hybrid Owners</h3>
  <p>Already have an OBDLink, Vgate, or ELM327 in your glovebox? Skip the manual dashboard routine. OBD Clinic records whole drives hands-free, runs read-only multi-ECU sweeps across engine, transmission, hybrid/EV battery, inverter, climate, and TPMS modules, benchmarks adapter reliability, and opens full drive logs on your laptop over Chrome/Edge Web Bluetooth—with local data export and no $60/year subscription.</p>
</article>
```

---

## 5. Ready-to-Use Copy: 5 Technical FAQs for `obd-clinic/index.html`

*(Designed to append directly inside `<section class="faq-list">` in `build.py`.)*

### FAQ 1: Why use OBD Clinic if I already own Torque Pro or Car Scanner?
> Torque Pro and Car Scanner are great when you want a live dashboard open on your windshield mount or brand-specific coding. OBD Clinic solves a different problem: **hands-free, longitudinal diagnostics**. Leave your Bluetooth adapter plugged in and it automatically records whole drives from start to ignition-off with adaptive sampling, tracks changes across drives (coolant, transmission/clutch/inverter temps, fuel trims, 12V charging, misfire behavior), cross-checks auxiliary readings to filter out bogus PID values, and lets you inspect everything on a desktop monitor via Chrome/Edge Web Bluetooth—without constantly babysitting an app or paying an annual subscription.

### FAQ 2: Can OBD Clinic do ECU coding, flashing, or bi-directional actuator resets?
> **No—by design.** OBD Clinic is strictly a **read-only diagnostic tool** (plus standard OBD-II trouble code clearing). Parked multi-ECU sweeps use standard OBD-II and read-only UDS (`0x22`) queries and never send invasive extended-session switches (`0x10 03`) or touch steering, airbag, or driver-assistance modules. If you need BMW/VAG feature coding or service-bay actuator resets, pair OBD Clinic with a dedicated coding tool.

### FAQ 3: What hybrid, EV, transmission, and TPMS data can it read?
> Beyond generic OBD-II engine PIDs, OBD Clinic runs parked multi-ECU discovery across supported **transmission, hybrid/EV battery, inverter, climate, cluster, and TPMS** modules. Depending on what your vehicle's computers expose, you can monitor HV battery state of charge and pack temperatures, inverter/motor and transmission temperatures, 12V auxiliary battery voltage/charging behavior, and individual tire pressures. The built-in **Reading Check** card shows exactly which basic, standard, and brand-specific signals your specific car answered—no guesswork.

### FAQ 4: Will it work with my cheap ELM327 / KONNWEI clone, or do I need an OBDLink?
> High-speed adapters like **Vgate iCar Pro BLE**, **OBDLink MX+**, and **OBDLink CX** give the fastest multi-ECU throughput and cleanest sleep behavior, and are our top recommendation. That said, OBD Clinic also works with standard Bluetooth Classic and BLE ELM327 adapters and includes built-in link resilience: it detects and recovers from common clone `ATCRA` CAN-filter bugs, batches multiple standard PIDs per request only when both your car and adapter verify identical replies, and tracks reply latency and dropped frames under **Your scanners**. *(Note: Wi-Fi adapters and locked proprietary dongles like BlueDriver/Carly/Fixd are not supported.)*

### FAQ 5: Can I keep and export my own drive logs, and what works completely offline?
> Yes. Every drive is saved locally on your phone by default, and you can export your own data from day one—nothing is held hostage behind a subscription. Reading live sensors, viewing/clearing standard trouble codes, and recording full drives locally require **no account and no internet connection**. Signing in with Google is optional and unlocks multi-device sync (linking your phone with the desktop Web Bluetooth app), extended vehicle signal files, server-side health summaries, and opt-in email digests.

---

## 6. Upgraded Wave 2 Community Posts (`r/obd2`, `r/hybrids`, `r/AndroidAuto`, XDA)

*(Drop-in replacements for drafts #4, #6, #7, and #9 in `launch-kit/03-reddit-and-forum-posts.md`. Placeholders preserved.)*

### A. Upgraded `r/obd2` Draft
- **Flair:** `App` / `Software`

**Title:**
> Built a read-only multi-ECU OBD2 logger (Android + Chrome/Edge Web Bluetooth) with `ATCRA` clone recovery, signal sanity checks & hands-free whole-drive capture — seeking beta testers

**Body:**
> Hey r/obd2,
>
> If you already use Torque Pro or Car Scanner, you probably know the three things that still get annoying on daily drivers:
> 1. **Manual logging fatigue** — intermittent issues happen on the one commute you forgot to open your dashboard app.
> 2. **Flaky ELM327 clones & silent frame drops** — budget dongles that ignore plain `ATCRA` CAN filters and quietly return empty rows.
> 3. **Unverified community PIDs** — importing a CSV only to realize "12V battery voltage" is actually a mis-scaled current byte or a frozen register.
>
> I've been building **OBD Clinic** (Android 7+ Closed Beta + free desktop Web Bluetooth in Chrome/Edge) to tackle those specifically:
> - **Hands-free whole-drive recording:** Automatically logs start-to-ignition-off (up to 4 hours per log) with adaptive sampling so long highway runs don't bloat storage while keeping full detail during transients. Clean shutdown backoff and zero constant idle BLE scanning.
> - **Safe multi-ECU parked sweeps:** Uses standard OBD-II and read-only UDS (`0x22`) queries across engine, transmission, hybrid/EV, climate, cluster, and TPMS modules where supported. Explicitly **read-only** (+ standard DTC clear)—no coding, no flashing, no `0x10 03` extended session switches that light up ABS/ESC warnings.
> - **Adapter link diagnostics & recovery:** Automatically detects and repairs common `ATCRA` filter quirks on budget clones, verifies multi-PID batching before enabling it, and benchmarks your adapter's latency/drop rate under *Your scanners*.
> - **Signal sanity checks & Reading Check:** Cross-checks auxiliary 12V readings against standard ECU voltage, flags static/doubtful signals instead of showing fake numbers, and shows a transparent Basic / Standard / Brand breakdown of what your car actually answered.
> - **Local-first & no $60/yr subscription:** Core reading, codes, local drive logging/export, and the desktop Web Bluetooth app work without a subscription, ads, or GPS tracking. Works with standard Bluetooth Classic/BLE adapters (OBDLink MX+/CX, Vgate iCar Pro BLE, ELM327; no Wi-Fi adapters).
> - **Plain-English context:** Shows NHTSA recalls, owner complaints, and alphabetical possible causes with typical repair price ranges (no "AI ranked #1 fix" gimmick).
>
> **How to join the Closed Beta (2 steps for Google Play):**
> 1. Join Google Group: {{GOOGLE_GROUP_URL}}
> 2. Opt in on Play: {{PLAY_OPTIN_URL}}
>
> **Overview & Desktop Web Bluetooth version:** https://darksiliconlabs.com/obd-clinic/
> **Feedback / bug reports:** {{FEEDBACK_URL}}
>
> If you try it, a quick 3-line report in the comments or feedback link is gold:
> - **Vehicle:** Year / Make / Model / Engine
> - **Adapter:** Model (Classic vs. BLE)
> - **Results:** What showed up in *Reading Check* + any latency/drop notes under *Your scanners*

---

### B. Upgraded `r/hybrids` Draft
- **Flair:** `Discussion` / `Tools`

**Title:**
> [Beta] Hands-free OBD2 drive recorder for hybrids — logs HV battery, inverter/trans temps & 12V charging behavior automatically (Android + Web Bluetooth, works with Vgate/OBDLink)

**Body:**
> Hi r/hybrids,
>
> If you've tried monitoring a hybrid with a generic OBD2 app, you've probably hit two walls: standard engine PIDs miss the good stuff (HV pack SoC/temps, inverter/transaxle temps, and 12V auxiliary charging behavior), and great specialist apps like Dr. Prius are mostly manual-session tools focused primarily on Toyota/Lexus.
>
> I'm beta-testing **OBD Clinic** (Android + free Chrome/Edge Web Bluetooth on desktop) and would love more hybrid and EV owners putting it through real commutes:
> - **Hands-free whole-drive logging:** Plug in a standard Bluetooth adapter (Vgate iCar Pro BLE, OBDLink MX+/CX, ELM327) and just drive. It captures full trips automatically from startup to ignition-off and keeps every drive stored locally on your phone (exportable anytime).
> - **Multi-ECU parked discovery (read-only safe):** Discovers supported hybrid/HV battery, inverter, transmission, engine, climate, and TPMS modules using read-only UDS (`0x22`) queries—never writes to modules or sends session switches that trigger dash warnings.
> - **12V & signal sanity checks:** Cross-checks auxiliary 12V readings against standard ECU voltage and flags stuck or doubtful PIDs so you aren't chasing ghost readings.
> - **Desktop review in Chrome/Edge:** Want to inspect a 45-minute thermal or 12V charging trace on a real screen instead of pinching a phone? Open the Web Bluetooth companion on your laptop.
> - **No ads, no GPS tracking, no forced subscription:** Includes NHTSA recalls, owner complaints, and alphabetical possible causes with typical repair price ranges.
>
> **Join the Android Closed Beta (2 steps):**
> 1. Join Google Group: {{GOOGLE_GROUP_URL}}
> 2. Opt in on Google Play: {{PLAY_OPTIN_URL}}
>
> **Details & Web Bluetooth app:** https://darksiliconlabs.com/obd-clinic/
> **Feedback:** {{FEEDBACK_URL}}
>
> If you test it, let me know your **hybrid year/make/model + adapter** and which non-engine modules show up in the **Reading Check** card!

---

### C. Upgraded `r/AndroidAuto` Draft
- **Flair:** `Apps` / `Discussion`

**Title:**
> [Beta] Hands-free OBD2 drive recorder that uses your car stereo BT as a trigger — zero idle scanning, won't fight Android Auto or drain your battery

**Body:**
> Hey r/AndroidAuto,
>
> A lot of people ask about running OBD2 gauges on their head unit, only to find out that constant BLE scanning either drains phone battery, clashes with Android Auto / Bluetooth audio, or gives you one more thing to tap before pulling out of the driveway.
>
> I'm beta-testing **OBD Clinic**, which takes the opposite approach: **zero in-dash distraction, polite Bluetooth coexistence, and automatic post-drive diagnostics**:
> - **Stereo-cued hands-free capture:** Uses your paired car stereo connection as the cue to look for your OBD2 adapter, records the entire drive in the background, and backs off cleanly when the car shuts off.
> - **Stays quiet when you're away from the car:** Engineered with zero constant idle BLE scanning and tight Bluetooth handle cleanup so it doesn't interfere with earbuds, smartwatches, or other paired BLE devices.
> - **Review after you park (or on your laptop):** Check coolant, transmission/hybrid temps, 12V battery behavior, trouble codes, NHTSA recalls, and alphabetical possible causes on your phone after the drive—or via the free Chrome/Edge Web Bluetooth app on your computer.
> - **Zero ads, zero GPS tracking, local-first storage.** Works with Vgate iCar Pro BLE, OBDLink MX+/CX, and standard Bluetooth ELM327 adapters.
>
> *(Upfront note: This is intentionally a background companion rather than an Android Auto head-unit projection app, so you never have to touch a screen while driving.)*
>
> **Join the Closed Beta (Android 7+):**
> 1. Google Group: {{GOOGLE_GROUP_URL}}
> 2. Play Store opt-in: {{PLAY_OPTIN_URL}}
>
> **Info & Web version:** https://darksiliconlabs.com/obd-clinic/
> **Bug / phone-model BT feedback:** {{FEEDBACK_URL}}
>
> Especially interested in Bluetooth coexistence reports across **Samsung, Pixel, and Motorola** phones paired with wireless Android Auto!

---

### D. Upgraded XDA Developers Draft
- **Section:** `Android Apps and Games`

**Title:**
> [APP][7.0+][BETA] OBD Clinic — Read-Only Multi-ECU OBD2 Logger & Web Bluetooth Companion (Zero Ads/Trackers, Clone-Resilient)

**Body:**
> **OBD Clinic** is an independent, privacy-first Bluetooth OBD2 diagnostics and drive-logging app by Dark Silicon Labs, paired with a free Chrome/Edge Web Bluetooth companion for desktop (Windows/macOS/Linux/Chromebook).
>
> **Why Another OBD2 App? (Technical Highlights)**
> - **Read-Only Multi-ECU Parked Discovery:** Queries supported engine, transmission, hybrid/EV battery, inverter, climate, cluster, and TPMS modules using standard OBD-II and read-only UDS (`0x22`) requests. Explicitly **never** sends `0x10 03` extended diagnostic session switches and never touches steering, airbag, or ADAS modules. No coding/flashing—diagnostics and standard DTC clear only.
> - **Hands-Free Whole-Drive Capture:** Auto-records from drive start to ignition-off (up to 4 hours/log) with adaptive row thinning during steady-state cruising and full detail during changes. Every unsynced recording stays locally on-device with full user export.
> - **ELM327 Link Resilience & Benchmarking:** Automatically detects and repairs budget-clone `ATCRA` CAN-filter failures, tests multi-PID request batching before enabling it, and logs per-adapter reply latency and dropped frames under *Your scanners*.
> - **Signal Sanity Checks:** Cross-checks auxiliary 12V readings against standard ECU voltage and flags static/doubtful signals rather than rendering bad PID data.
> - **Zero-CDN Bundled UI & Polite BT Footprint:** All UI assets are bundled locally (no external CDNs, no ad SDKs, no analytics). Idle Bluetooth footprint keeps active scans and open GATT handles at zero when away from the car.
>
> **Offline vs. Optional Account**
> - **100% Local / No Account Needed:** Live sensor reading, standard DTC read/clear, hands-free local drive recording, and local data export.
> - **Optional Google Sign-In (PKCE via system browser—no embedded WebView OAuth):** Unlocks extended vehicle signal packs, server-side health summaries, multi-device sync with the desktop Web Bluetooth app, and opt-in email digests. VINs sent to optional cloud lookups are truncated to at most 11 characters (never the 6-digit serial).
>
> **Permissions & Compatibility**
> - **Android 7.0+** via Google Play Closed Testing (a signed **Android 6.0** standalone APK is available on request via `support@darksiliconlabs.com`).
> - **Bluetooth / Nearby Devices:** Adapter communication + car stereo cue.
> - **Location (Android 8–11 only):** Required by older Android OS versions for BLE scanning; GPS is never accessed, stored, or transmitted.
> - **Adapters:** Bluetooth Classic & BLE ELM327-compatible (Vgate iCar Pro BLE, OBDLink MX+/CX, standard ELM327). *Wi-Fi adapters and locked proprietary dongles are not supported.*
>
> **Join the Closed Beta**
> 1. Join Google Group: {{GOOGLE_GROUP_URL}}
> 2. Opt in on Google Play: {{PLAY_OPTIN_URL}}
>
> **Site & Web Bluetooth App:** https://darksiliconlabs.com/obd-clinic/
> **Feedback / Adapter Reports:** {{FEEDBACK_URL}}
>
> *Feedback template if you test:* `Phone model + Android version | Vehicle Year/Make/Model | Adapter (Classic/BLE) | Modules detected in Reading Check`
