# 03 — Reddit & Forum Post Drafts

All drafts are written to sound authentic, transparent, and non-spammy, aligned with [05-persona-messaging-matrix.md](./05-persona-messaging-matrix.md). **Do not post Wave 1 until Gate 1 is complete, do not post Wave 2 until Gate 0 + Gate 1 are live, and stagger Wave 3 once Wave 2 stability is confirmed.**

Replace `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{FEEDBACK_URL}}` before posting.

> **Hard Channel & AutoMod Guardrails:**
> - **NEVER post to `r/fossdroid` or F-Droid forums.** OBD Clinic is **privacy-first, closed-source** software.
> - **1-Link Rule outside tester subs & XDA:** Outside `r/AndroidClosedTesting`, `r/TestersCommunity`, and XDA Developers, post bodies carry **at most 1 URL** (`https://darksiliconlabs.com/obd-clinic/`) so AutoMod doesn't spam-filter 3–4 links (`groups.google.com` + `play.google.com/apps/testing` + site + feedback).
> - **Never pre-type `[Mod-Approved]` in draft titles.** Always modmail first where marked (`r/Cartalk`, `r/whatcarshouldibuy`, `r/usedcars`, `r/AndroidAuto`, `r/MechanicAdvice`), and put developer disclosure in sentence 1.
> - **High-removal-risk channels:** `r/MechanicAdvice` is strictly repair Q&A (do not rely on it); standalone `r/Android` `[Beta]` promo is routinely removed (Saturday showcase thread or Gate 4 public Play only); unsolicited `r/AndroidAuto` posts risk Off-Topic removal.

---

## Wave 1: Google Play 12-Tester / 14-Day Closed Testing Gate

*(**Spacing rule:** Space Wave 1 posts **24–48 hours apart** — e.g., `r/AndroidClosedTesting` Day 1, `r/TestersCommunity` Day 1–2, `r/alphaandbetausers` Day 3 — so a newer Reddit account doesn't trigger cross-post spam filters.)*

### 1. `r/AndroidClosedTesting`
- **Flair:** `Looking for Testers` (or `Test for Test`)
- **Self-promo note:** Built specifically to prevent the 4 Closed Testing bounce traps (Google account mismatch, forgetting to tap **Join group**, Reddit in-app WebView sign-out, and adapter-less tester confusion / battery anxiety).

**Title:**
> [Closed Beta] OBD Clinic — Privacy-first OBD2 car diagnostics (zero ads, zero idle battery drain — will test your app back for 14 days!)

**Body:**
> Hi everyone,
>
> I'm an independent developer running Google Play's 12-tester / 14-day Closed Test for **OBD Clinic**, a privacy-first Android OBD2 car diagnostics app (plus a free Chrome/Edge Web Bluetooth companion).
>
> **Why it's painless to keep installed for 14 days:**
> - **Zero ads, zero trackers, no account required** to open and explore the app.
> - **Zero idle Bluetooth/battery drain:** If you don't pair an OBD2 adapter, it runs **0 background BLE scans** and stays completely quiet (won't interfere with earbuds, smartwatches, or medical BLE devices).
> - **No car adapter required to help!**
>
> **How to join (please read to avoid Play's "Item not found" error):**
> - Use the **EXACT SAME Google account** for both steps (the one signed into Google Play).
> - If you're inside Reddit's built-in browser, tap the menu (⋯) → **Open in Chrome** first.
> 1. Join the Google Group — make sure to tap **Join group** and wait ~10 seconds: {{GOOGLE_GROUP_URL}}
> 2. Opt in & install on Google Play (tap **Become a tester** → **Download it on Google Play**): {{PLAY_OPTIN_URL}}
>
> **60-Second No-Adapter Test Checklist:**
> 1. Open OBD Clinic once after installing and browse the tabs, Settings → Privacy, and the **About** popup (tap the top-left app icon).
> 2. Check that text, dark/light contrast, and layout look clean on your screen size.
> 3. Keep it installed for **14 days** and open it briefly every few days. *(If you do own a Bluetooth ELM327 / Vgate / OBDLink adapter, real car feedback is hugely appreciated!)*
>
> **Overview & zero-install Chrome/Edge Web version:** https://darksiliconlabs.com/obd-clinic/  
> **Feedback / bugs:** {{FEEDBACK_URL}}
>
> **Test-for-test:** Reply with your Google Group + Play opt-in links (and a quick note/screenshot that you joined), and I'll install yours, open it regularly, and keep it for the full 14+ days too. Thanks!

---

### 2. `r/TestersCommunity`
- **Flair:** `Need Testers` / `Closed Testing`
- **Self-promo note:** Direct, polite, reciprocal testing with the account-match & zero-drain reassurances upfront.

**Title:**
> Need 12+ testers for OBD Clinic (privacy-first Bluetooth OBD2 car diagnostics, 0 idle battery drain) — happy to test yours back!

**Body:**
> Hey folks,
>
> I'm looking for Android testers (Android 7+) to help **OBD Clinic** complete Google Play's 14-day Closed Testing gate.
>
> **What it does:** Connects to standard Bluetooth OBD2 adapters to read trouble codes, run read-only multi-ECU scans, record drives automatically, export offline PDF Vehicle Health Reports, and show plain-English explanations, NHTSA recalls, and alphabetical possible causes with typical repair price ranges.
>
> **How to join (use the same Gmail for both links; open in Chrome if using Reddit's in-app browser):**
> 1. Join the beta Google Group (tap **Join group** and wait ~10s): {{GOOGLE_GROUP_URL}}
> 2. Opt in on Google Play: {{PLAY_OPTIN_URL}}
>
> **Feedback / bugs:** {{FEEDBACK_URL}}  
> **Overview & Chrome/Edge Web version:** https://darksiliconlabs.com/obd-clinic/
>
> You don't need an OBD2 adapter to help—just install, open it once to check the UI/Settings/About screen, and open it briefly every few days for 2 weeks. When not paired to a car adapter, it runs **0 background Bluetooth scans** and has no ads or forced login. Leave your app's links in the comments and I'll gladly return the favor!

---

### 3. `r/alphaandbetausers` *(Post Day 3 — 24–48h after Wave 1 #1/#2)*
- **Flair:** `Android` / `Beta`
- **Self-promo note:** Focus on actionable feedback + Web Bluetooth as a zero-install tryout wedge. Collapsed to **1 link** (`https://darksiliconlabs.com/obd-clinic/`, which holds the 2-step beta flow + feedback link) to avoid AutoMod multi-link filtering.

**Title:**
> [Android / Web Beta] OBD Clinic — Privacy-first OBD2 car diagnostics in plain English (try in Chrome/Edge with zero install)

**Body:**
> Hi r/alphaandbetausers — full disclosure up front: I'm an independent developer building **OBD Clinic**, a privacy-first (closed-source) Bluetooth OBD2 diagnostics app for Android with a free companion Web Bluetooth app for desktop Chrome/Edge.
>
> Most OBD2 apps either dump raw hex codes on you, bury everything behind ads or forced subscriptions, or require a proprietary dongle. OBD Clinic works with standard Bluetooth ELM327 / Vgate / OBDLink adapters (no Wi-Fi adapters) and focuses on:
> - **Plain-English explanations** for Check Engine Light codes and live sensor behavior
> - **Read-only multi-ECU scans** (engine, transmission, hybrid/EV, climate, TPMS where supported)
> - **Automatic hands-free drive recording** with polite shared Bluetooth behavior (0 idle BLE scans on Android 8+)
> - **100% offline PDF Vehicle Health Reports**, NHTSA recalls, owner complaints, and alphabetical possible causes with typical repair cost ranges
> - **Local-first privacy & no forced subscription:** zero ads, zero GPS tracking, zero insurance/LexisNexis/Verisk/data-broker sharing, no per-VIN paywalls, and cloud features are opt-in (off by default)
>
> **What I'm looking for feedback on:**
> - First-run setup and Bluetooth pairing clarity
> - Which adapters & vehicle models connect cleanly (or miss specific modules)
> - UI/readability on smaller screens (even without an adapter!)
>
> **Try the zero-install Chrome/Edge Web Bluetooth app or join the Android 7+ Closed Beta (2-step Google Group + Play opt-in instructions & feedback form on the page):**  
> https://darksiliconlabs.com/obd-clinic/
>
> *(Helpful comment/bug template: Phone + Android version | App version from top-left About icon | Adapter | Vehicle Y/M/M | What happened)*
>
> Happy to answer any technical or privacy questions in the comments!

---

## Wave 2: Technical, Enthusiast & Power-User Beta Push

*(Post only after Gate 0 engineering lockdown is merged and Wave 1 is stable. Space posts out by 2–4 days so they don't look like spam. Outside XDA, keep post bodies to **1 link**.)*

### 4. `r/obd2`
- **Flair:** `App` / `Software` (check current sub flairs before posting)
- **Self-promo note:** Engineer-to-engineer build-log tone (no SaaS competitor pitch), disclosure in sentence 1, **1 link** in body.

**Title:**
> Built a read-only multi-ECU OBD2 logger (Android + Chrome/Edge Web Bluetooth) to handle flaky ELM327 `ATCRA` filters & bogus PIDs — looking for beta testers

**Body:**
> Hey r/obd2 — I'm an independent dev building **OBD Clinic** (Android 7+ Closed Beta + free Chrome/Edge Web Bluetooth companion), and I'd appreciate real-world testing on different cars and adapters.
>
> I started this because I kept hitting three headaches on daily drivers: forgetting to start manual logging before an intermittent fault happened, cheap ELM327 clones ignoring plain `ATCRA` CAN filters and returning empty rows, and unverified community PIDs displaying mis-scaled or stuck values.
>
> **What it currently does (strictly read-only + standard DTC clear — no coding/flashing/bi-directional actuators):**
> - **Automatic whole-drive logging:** Start-to-ignition-off capture (up to 4 hrs/log, adaptive thinning) with zero idle timer BLE scans on Android 8+.
> - **Parked multi-ECU sweeps (`0x22` UDS):** Queries supported engine, transmission, hybrid/EV, climate, cluster, and TPMS modules. Never sends `0x10 03` session switches and stays off steering, airbag, and ADAS.
> - **Clone recovery & benchmarking:** Detects/repairs common `ATCRA` filter quirks, verifies multi-PID batching before enabling it, and logs per-adapter latency/drop rates under *Your scanners*.
> - **Signal sanity checks & Reading Check:** Cross-checks auxiliary 12V readings against standard ECU voltage, hides static/doubtful PIDs, and shows a Basic / Standard / Brand breakdown of what your car actually answered.
> - **Local-first, closed-source, no forced subscription:** Core reading, Mode 03/07/0A codes, I/M readiness, local logging, and PDF/CSV/JSONL export work offline with no account, no ads, no GPS, and zero data-broker/insurance sharing. Standard Bluetooth Classic/BLE adapters only (no Wi-Fi or locked dongles).
>
> **Try the Chrome/Edge Web Bluetooth version or join the Android Closed Beta (2-step Google Group + Play opt-in):**  
> https://darksiliconlabs.com/obd-clinic/
>
> If you test it, a 3-line comment here is huge: `Vehicle (Y/M/M/Engine) | Adapter (Classic/BLE) | What showed up in Reading Check & Your scanners`.

---

### 5. `r/hybrids`
- **Flair:** `Discussion` / `Tools` (check sub rules)
- **Self-promo note:** Disclosure in sentence 1, **1 link** in body, focused on real hybrid ECU validation (HV pack/inverter/12V).

**Title:**
> [Beta] Hands-free OBD2 drive recorder for hybrids — logs HV battery, inverter/trans temps & 12V charging behavior automatically (Android + Web Bluetooth, works with Vgate/OBDLink)

**Body:**
> Hi r/hybrids — full disclosure up front: I'm an independent developer beta-testing **OBD Clinic** (Android 7+ Closed Beta + free Chrome/Edge Web Bluetooth on desktop), and I'd love more hybrid and EV owners testing real-world module coverage across different makes.
>
> Standard engine PIDs miss the good hybrid telemetry (HV pack SoC/temps, inverter/transaxle temps, and 12V auxiliary charging behavior), and manual-session tools are easy to forget before a commute. Here's what I'm testing:
> - **Hands-free whole-drive logging:** Plug in a standard Bluetooth adapter (Vgate iCar Pro BLE, OBDLink MX+/CX, ELM327; no Wi-Fi) and just drive. Captures full trips from startup to ignition-off and keeps unsynced drives locally on your phone (exportable anytime as PDF/CSV/JSONL).
> - **Multi-ECU parked discovery (read-only safe):** Discovers supported hybrid/HV battery, inverter, transmission, engine, climate, and TPMS modules using read-only UDS (`0x22`) queries—never writes to modules or sends `0x10 03` session switches.
> - **12V & signal sanity checks:** Cross-checks auxiliary 12V readings against standard ECU voltage and flags stuck or doubtful PIDs so you aren't chasing ghost readings.
> - **Desktop review in Chrome/Edge:** Inspect a 45-minute thermal or 12V charging trace on a laptop screen instead of pinching a phone.
> - **No ads, no GPS, zero insurance/data-broker sharing, no forced subscription:** Includes NHTSA recalls, owner complaints, and alphabetical possible causes with typical repair price ranges.
>
> **Details, Chrome/Edge Web Bluetooth app & Android Closed Beta signup:**  
> https://darksiliconlabs.com/obd-clinic/
>
> Which hybrid models would you most like verified next? If you test it, a 3-line comment helps a ton: `Year/Make/Model | Adapter (Classic/BLE) | Non-engine modules shown in Reading Check`.

---

### 6. `r/AndroidAuto`
- **⚠️ MODMAIL REQUIRED BEFORE POSTING (HIGH OFF-TOPIC REMOVAL RISK):** Because OBD Clinic is intentionally *not* an Android Auto head-unit projection app, unsolicited posts risk removal under Rule 1 (Off-Topic). Modmail first to ask if a wireless-AA Bluetooth coexistence test thread is allowed; if mods decline, respect that and only mention it in relevant comment threads where users ask about OBD2 apps conflicting with wireless Android Auto.
- **Flair:** `Apps` / `Discussion` (if cleared by mods)

**Title:**
> Looking for wireless Android Auto users (Samsung/Pixel/Motorola) to test Bluetooth coexistence on a background OBD2 drive recorder

**Body:**
> Hi r/AndroidAuto — I'm an independent dev testing **OBD Clinic**, a background Android OBD2 drive recorder (note upfront: **not** an Android Auto head-unit projection app—it's intentionally screen-free while driving).
>
> I'm asking here specifically because many OBD2 apps clash with wireless Android Auto, earbuds, or car stereos by running constant background BLE scans. I built a stricter Bluetooth footprint to avoid that:
> - Uses your paired car stereo connection as a 30-minute trigger window to connect to your OBD2 adapter, then backs off cleanly when the car turns off.
> - **0 idle timer BLE scans** on Android 8+, ≤3 known-adapter filters, never opens BLE GATT to Classic-only devices, and **0 open GATT handles** when idle.
> - Zero ads, zero GPS, zero insurance/data-broker sharing, local-first storage (standard Bluetooth ELM327 / Vgate / OBDLink adapters; no Wi-Fi).
>
> If you run wireless Android Auto on a **Samsung, Pixel, or Motorola** phone and have a Bluetooth OBD2 adapter, I'd really appreciate real-world coexistence reports (any audio hiccups, AA drops, or unexpected battery drain).
>
> **Beta instructions & Chrome/Edge Web Bluetooth version:** https://darksiliconlabs.com/obd-clinic/

---

### 7. XDA Developers Forum (Android Apps & Games)
- **Section:** `Android Apps and Games`
- **Format:** Structured, technical, transparent on permissions, offline vs. account, and closed-source status.

**Title:**
> [APP][7.0+][BETA] OBD Clinic — Read-Only Multi-ECU OBD2 Logger & Web Bluetooth Companion (Privacy-First, Zero Ads/Trackers, Clone-Resilient)

**Body:**
> **OBD Clinic** is an independent, **privacy-first, closed-source** Bluetooth OBD2 diagnostics and drive-logging app by Dark Silicon Labs, paired with a free Chrome/Edge Web Bluetooth companion for desktop (Windows/macOS/Linux/Chromebook).
>
> **Technical Highlights**
> - **Read-Only Multi-ECU Parked Discovery:** Queries supported engine, transmission, hybrid/EV battery, inverter, climate, cluster, and TPMS modules using standard OBD-II and read-only UDS (`0x22`) requests. Explicitly **never** sends `0x10 03` extended diagnostic session switches and never touches steering, airbag, or ADAS modules. Diagnostics and standard DTC clear only—no coding or flashing.
> - **Hands-Free Whole-Drive Capture:** Auto-records from drive start to ignition-off (up to 4 hours/log) with adaptive row thinning during steady-state cruising and full detail during changes. Unsynced local recordings stay on-device permanently (already-synced drives trim locally after 30 days) with PDF/CSV/JSONL export from drive #1.
> - **ELM327 Link Resilience & Benchmarking:** Automatically detects and repairs budget-clone `ATCRA` CAN-filter failures, tests multi-PID request batching before enabling it, and logs per-adapter reply latency and dropped frames under *Your scanners*.
> - **Signal Sanity Checks:** Cross-checks auxiliary 12V readings against standard ECU voltage and flags static/doubtful signals rather than rendering bad PID data.
> - **Zero-CDN Bundled UI & Polite Shared BT Footprint:** All styles, fonts, and charts are bundled locally (zero external CDNs, zero ad/tracking SDKs). On Android 8+, zero idle timer BLE scans, ≤3 known-adapter filters, 30-min car-stereo trigger window, and 0 open GATT handles while idle.
>
> **Offline vs. Optional Account**
> - **100% Local / No Account Needed:** Live sensor reading, Mode 03/07/0A trouble codes, I/M readiness, standard DTC clear, hands-free local drive recording, offline PDF Vehicle Health Reports, and CSV/JSONL export.
> - **Optional Google Sign-In (PKCE via system browser—no embedded WebView OAuth):** Unlocks extended brand vehicle signal files (cached encrypted on-device), server-side Health Checks & Trends (up to 3 cars/day; Shop Accounts on request), multi-device sync with desktop Web Bluetooth, and opt-in email digests. VINs sent to optional cloud lookups are truncated to at most 8–11 characters (never the 6-digit serial). Linking a phone ties its *shared* drives to your account.
>
> **Permissions & Compatibility**
> - **Android 7.0+** via Google Play Closed Testing (a signed **Android 6.0** standalone APK is available on request via `support@darksiliconlabs.com`).
> - **`BLUETOOTH_SCAN` / `BLUETOOTH_CONNECT` (Android 12+, `neverForLocation`):** Adapter communication + car stereo cue.
> - **`ACCESS_FINE_LOCATION` (Android 8–11 only):** OS requirement for BLE scanning; GPS is never accessed, stored, or transmitted.
> - **`POST_NOTIFICATIONS` (Android 13+, optional):** Active drive-recording status and fault alerts; zero marketing spam.
> - **Adapters:** Bluetooth Classic & BLE ELM327-compatible (Vgate iCar Pro BLE, OBDLink MX+/CX, standard ELM327). *Wi-Fi adapters and locked proprietary dongles are not supported.*
>
> **Join the Closed Beta (use the SAME Google account for both steps)**
> 1. Join Google Group (tap **Join group**): {{GOOGLE_GROUP_URL}}
> 2. Opt in on Google Play: {{PLAY_OPTIN_URL}}
>
> **Site & Zero-Install Web Bluetooth App:** https://darksiliconlabs.com/obd-clinic/  
> **Feedback / Adapter Reports:** {{FEEDBACK_URL}}
>
> *3-line tester report template:* `Phone + Android version | Vehicle Y/M/M | Adapter (Classic/BLE) | Modules detected in Reading Check`

---

### 8. `r/Android` (**HIGH REMOVAL RISK — Saturday App Appreciation Thread or Gate 4 Public Play ONLY**)
- **⚠️ DO NOT POST AS A STANDALONE `[Beta]` SELF-PROMO THREAD:** `r/Android` routinely removes standalone `[Beta]` promo posts, and commenters dislike Google Group closed-beta hoops. Either hold until **Gate 4 (public Play Production)** OR post strictly as a comment inside the official **Saturday App Appreciation / Dev Showcase thread**, leading with the zero-install Chrome/Edge Web Bluetooth tryout and **1 link**.

**Comment / Showcase Text:**
> Full disclosure: I'm an independent developer building **OBD Clinic** — a **privacy-first, closed-source** (not FOSS—our diagnostic rules and custom brand signal layouts are proprietary) Bluetooth OBD2 diagnostics app for Android (7.0+ Closed Beta; signed Android 6.0 APK on request) + a free zero-install Chrome/Edge Web Bluetooth desktop companion.
>
> **Why I built it:** Most OBD2 apps either ship ad SDKs, demand a $60/yr forced subscription, or run aggressive background BLE scans that drain battery and clash with earbuds, car stereos, and medical BLE devices.
>
> **Technical highlights:**
> - **100% offline core (no account needed, no forced subscription):** Live OBD-II readings, Mode 03/07/0A codes, I/M readiness, hands-free whole-drive recording, permanent local storage for unsynced drives (synced trim after 30 days), offline PDF reports, and CSV/JSONL export from drive #1.
> - **Polite shared Bluetooth footprint:** Zero timer-based idle scanning on Android 8+, scans filtered strictly to adapters this phone has recorded with (≤3 filters), 30-min car-stereo cue window, never opens BLE GATT to Classic-only devices, and 0 open GATT handles while idle.
> - **Zero ads, zero GPS, zero insurance/data-broker sharing:** Android 8–11 Location is OS BLE scan requirement only (`neverForLocation` on Android 12+); all UI assets/fonts/charts are bundled locally with zero external CDNs. Optional Google Sign-In (`openid email profile` PKCE only—no Gmail/Drive/Contacts) unlocks server Health Checks, Trends, and multi-device sync.
> - **Zero-install desktop tryout:** Test live reading and read-only multi-ECU scans in Chrome/Edge over Web Bluetooth (with DevTools open to inspect network calls) before installing anything on your phone.
>
> **Web Bluetooth tryout & Android Closed Beta instructions:** https://darksiliconlabs.com/obd-clinic/

---

### 9. `r/privacy`-Adjacent Comment / Discussion Blurb (**NOT `r/fossdroid`**)
- **Channel guardrail:** **NEVER post to `r/fossdroid` or F-Droid forums.** Do not make drive-by self-promo posts on `r/privacy`. Use this hardened blurb only in allowed tool-recommendation threads, privacy discussions on XDA, or when someone asks *"Is there a non-creepy OBD2 app?"*

**Comment Blurb:**
> Full disclosure: I'm the developer, and **OBD Clinic** is **closed-source** (not FOSS—our diagnostic rules and custom brand signal layouts are proprietary IP), so skip it if you strictly require open-source or F-Droid distribution.
>
> If you're looking for a **privacy-first** OBD2 tool without ad SDKs, telematics brokers, or forced accounts:
> - **Zero insurance / data-broker sharing:** We never sell, rent, or share driving data with insurance companies, LexisNexis, Verisk, or ad networks.
> - **Offline by default, no account required:** Live OBD-II readings, Mode 03/07/0A codes, I/M readiness, local drive recording, offline PDF reports, and CSV/JSONL export generate **zero outbound traffic** (verifiable with NetGuard/RethinkDNS; all UI/fonts/charts are bundled inside the APK with zero external CDNs).
> - **Zero GPS & truncated VINs:** Android 8–11 only requests Location because the OS requires it for BLE scanning (Android 12+ uses `neverForLocation`); GPS is never read or stored. Optional online lookups truncate VINs to at most 8–11 characters (never your unique 6-digit serial).
> - **Clear Google Sign-In boundary:** Only needed if you opt into server Health Checks, brand Car Files, or phone↔desktop sync. Uses standard system-browser PKCE OAuth (`openid email profile` only—no Gmail/Drive/Contacts access). Linking a phone ties its *shared* drives to your account, and full in-app deletion is built in.
> - **Zero-install inspection:** You can test it in desktop Chrome/Edge over Web Bluetooth with DevTools Network open before installing anything on your phone: https://darksiliconlabs.com/obd-clinic/

---

### 10. Make-Specific Template (`r/Hyundai`, `r/subaru`, `r/f150`, etc.)
- **Self-promo note:** Always check each make subreddit's self-promotion rule first; customize the bracketed vehicle details; keep **1 link** in body.

**Title:**
> [Beta] Looking for [Hyundai / Subaru / F-150] owners with a Bluetooth OBD2 adapter to test read-only multi-ECU diagnostics

**Body:**
> Hey r/[Subreddit] — full disclosure up front: I'm an independent developer beta-testing **OBD Clinic**, an ad-free OBD2 diagnostics app (Android 7+ Closed Beta + Chrome/Edge Web Bluetooth) that goes beyond basic engine codes to read brand-specific modules like transmission, [hybrid / AWD / climate / TPMS] sensors, and live drive trends—strictly read-only (no coding/flashing).
>
> I'm actively verifying module coverage on **[Hyundai / Subaru / Ford F-150]** models and would love a few owners with a standard Bluetooth OBD2 adapter (Vgate iCar Pro BLE, OBDLink, ELM327; no Wi-Fi) to test it and let me know what shows up in the **Reading Check** screen.
>
> What you get:
> - Plain-English explanations of trouble codes and live readings
> - Automatic hands-free drive recording + offline PDF Vehicle Health Reports
> - Official NHTSA recalls, owner complaints, and alphabetical possible causes with typical cost ranges
> - Zero ads, zero GPS tracking, zero insurance/data-broker sharing, no per-VIN paywalls, no forced subscription on local core
>
> **Overview, Chrome/Edge Web version & Android Closed Beta signup:** https://darksiliconlabs.com/obd-clinic/
>
> *Quick 3-line report in the comments if you test:* `Year/Make/Model/Engine | Adapter (Classic/BLE) | Modules shown in Reading Check`

---

## Wave 3: Used-Car Buyers, Everyday/Family Drivers & Small Shops

*(Roll out once Wave 2 confirms multi-vehicle stability and clean onboarding. Always modmail where required, never pre-type `[Mod-Approved]` in titles, keep **1 link** max, and space posts 2–4 days apart.)*

### 11. `r/Cartalk` (Everyday DIY / Family Car Angle)
- **⚠️ MODMAIL REQUIRED BEFORE POSTING:** `r/Cartalk` strictly restricts self-promotion. Message moderators for explicit permission first, ask whether the single link should stay in the body or go in a comment, and never pre-type `[Mod-Approved]` in the title.

**Title:**
> Seeking everyday drivers to beta-test a free, ad-free OBD2 app (plain-English Check Engine Light explanations, recalls & repair price ranges)

**Body:**
> Hi r/Cartalk — full disclosure up front: I'm an independent developer beta-testing an Android (and laptop Chrome/Edge) app called **OBD Clinic**, and I'm looking for non-mechanic drivers to tell me what's still confusing about Check Engine Light apps.
>
> **What it does with a standard ~$25–$35 Bluetooth OBD2 adapter (sold separately; Bluetooth only, no Wi-Fi):**
> - Translates Check Engine Light codes into plain English and lists possible causes **alphabetically** with typical repair price ranges (no "guaranteed #1 part to replace" guesswork).
> - Pulls official NHTSA safety recalls and owner complaints for your car's year/make/model.
> - Records drives automatically in the background (hands off your phone) so intermittent battery or overheating issues don't disappear at the shop.
> - Exports a printable **100% offline PDF report** for your mechanic or used-car shopping.
> - **Privacy / no-catch baseline:** Zero ads, zero GPS tracking, zero selling driving data to insurers or data brokers, no per-VIN paywalls, no forced subscription, and core scanning works offline with no account.
>
> **Beta signup & zero-install laptop Chrome/Edge version:** https://darksiliconlabs.com/obd-clinic/
>
> Even if you don't own an adapter yet, I'd love feedback on whether the UI and explanations actually make sense to everyday drivers.

---

### 12. `r/whatcarshouldibuy` (Truly App-Agnostic PPI Guide)
- **⚠️ MODMAIL REQUIRED BEFORE POSTING:** Message moderators first and offer to remove the single footer link if they prefer pure text. Never pre-type `[Mod-Approved]` in the title.
- **Angle:** Genuine 5-minute OBD2 pre-purchase checklist that works with *any* OBD2 app (Torque, Car Scanner, OBDLink, etc.), with a concise 2-sentence disclosure.

**Title:**
> Quick 5-minute OBD2 checklist to spot hidden issues on a used-car test drive (works with any $25 Bluetooth scanner)

**Body:**
> A $25–$35 Bluetooth OBD2 adapter won't replace a mechanic's lift inspection (it can't see rust, brakes, suspension wear, or leaks), but spending 5 minutes with one on the lot can save you from paying $150 for a PPI on a car with obvious red flags.
>
> Regardless of which OBD2 app you use (Torque, Car Scanner, OBDLink, etc.), check these five things:
> 1. **I/M Emissions Readiness Monitors:** If the Check Engine Light is off but multiple monitors read "Incomplete," codes may have been cleared—or the battery disconnected—right before you arrived.
> 2. **Pending (Mode 07) & Permanent (Mode 0A) Codes:** Mode 0A permanent codes stay stored even after a light is cleared until the car passes its own drive cycles; Mode 07 pending codes show faults one trip away from lighting the dash.
> 3. **Non-Engine Modules (if your app/car supports it):** Generic readers only talk to the engine computer. Transmission, hybrid battery, and climate modules can hold faults without turning on the Check Engine Light.
> 4. **NHTSA Recalls & Complaint Patterns:** Look up the year/make/model on NHTSA.gov for open safety recalls before negotiating.
> 5. **Screenshot or Export What You Saw:** Save the codes and readiness state on the lot so you can compare cars later or hand it to your mechanic during the lift inspection.
>
> *Disclosure: I'm an independent developer beta-testing a free, ad-free Android + laptop Chrome/Edge app (**OBD Clinic**) that bundles those checks with offline PDF export and alphabetical possible causes with typical repair price ranges—no account needed for offline scans, no ads, no GPS, zero insurance/data-broker sharing. If anyone wants to try the beta or the zero-install laptop version, details are at https://darksiliconlabs.com/obd-clinic/ (mods: happy to remove the link if you'd rather keep this purely text).*
>
> Happy to answer any questions about OBD2 readiness monitors, Mode 0A codes, or cheap Bluetooth adapters in the comments.

---

### 13. `r/usedcars` (Spotting Cleared Lights & Offline Buyer Reports)
- **⚠️ MANDATORY MODMAIL REQUIRED BEFORE POSTING:** `r/usedcars` restricts self-promotion—message moderators for permission before posting, put disclosure in sentence 1, and keep **1 link** in body.

**Title:**
> Built an ad-free OBD2 app (Android + Laptop Web Bluetooth) that checks I/M readiness, Mode 0A permanent codes & exports an offline PDF report for used-car checks — looking for beta testers

**Body:**
> Hey r/usedcars — full disclosure up front: I'm an independent developer beta-testing **OBD Clinic**, a privacy-first OBD2 diagnostics app (Android Closed Beta + free Chrome/Edge Web Bluetooth web app) that works with standard Bluetooth adapters (Vgate iCar Pro BLE, OBDLink MX+/CX, ELM327; no Wi-Fi).
>
> What's useful specifically for used-car shopping:
> - **Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) codes** + **I/M Emissions Readiness monitors** to help spot recently cleared lights
> - **Parked read-only multi-ECU scans** across supported engine, transmission, hybrid, climate, and TPMS modules
> - **100% offline PDF Vehicle Health Report** you can save or print right from the lot (even with zero cell signal)
> - **NHTSA recalls, owner complaints, and plain-English explanations** with alphabetical possible causes and typical repair price ranges
> - **No ads, no GPS tracking, zero insurance/data-broker sharing, no per-VIN paywalls, no forced subscription** (scan multiple cars you're comparing, then keep tracking the one you buy)
>
> *(Obligatory reminder: an OBD2 scan is a great first filter, not a substitute for putting a car on a lift with a trusted mechanic!)*
>
> **Overview, free Chrome/Edge Web version & Android Closed Beta signup:** https://darksiliconlabs.com/obd-clinic/
>
> If you test it on a car you're inspecting, I'd love to hear which make/model and adapter you used!

---

### 14. `r/MechanicAdvice` (**HIGH REMOVAL RISK — REPAIR Q&A ONLY; DO NOT RELY ON THIS SUB**)
- **⚠️ HIGH REMOVAL RISK / MODMAIL-ONLY FALLBACK:** `r/MechanicAdvice` is strictly a **car-repair Q&A subreddit** ("Get advice from mechanics"), not an app-testing or tool-feedback board; self-promo and feedback threads are routinely removed. Expect a polite "no" on modmail. **Prioritize GarageJournal, ScannerDanner / diagnostic forums, or modmail-cleared `r/AskAMechanic` / `r/Tools` instead.** Never pre-type `[Mod-Approved]` in the title.

**Title:**
> Built a no-nonsense OBD2 companion app (Android + Web Bluetooth) with offline PDF reports & read-only multi-ECU scans — looking for wrench-turner feedback

**Body:**
> Hey r/MechanicAdvice — full disclosure up front: I'm an independent developer building **OBD Clinic**, a Bluetooth OBD2 diagnostics tool for Android and Chrome/Edge Web Bluetooth, and I'd really appreciate feedback from people who actually turn wrenches.
>
> A few deliberate choices I made specifically so it doesn't annoy mechanics or mislead customers:
> - **No single-part "magic fix" gimmicks:** Explains trouble codes and live sensor behavior in plain English and lists possible causes **alphabetically** with typical repair price ranges, plus NHTSA recalls and owner complaints—never telling a customer "replace Part X, guaranteed."
> - **Works offline with no account for core scans:** Pull Stored/Pending/Permanent codes, check I/M readiness, view live data, and export a **100% offline PDF Vehicle Health Report** or **CSV/JSONL log** in a driveway or dead-zone bay without logging into anything.
> - **Read-only multi-ECU sweeps + scanner diagnostics:** Reads supported engine, transmission, hybrid/EV, climate, and TPMS modules (no coding/flashing/actuator resets), and flags slow or flaky ELM327 adapters automatically.
> - **Transparent daily limits for shops:** Local offline scanning is unlimited. Optional server-side Health Checks and brand-specific Car Files cover 3 different cars/day on a standard account, and **Shop Accounts with higher daily limits** are available on request (`support@darksiliconlabs.com`).
> - **No ads, no GPS tracking, zero insurance/data-broker sharing, no proprietary dongle required** (works with Vgate iCar Pro BLE, OBDLink MX+/CX, and standard Bluetooth ELM327 adapters; no Wi-Fi).
>
> **Try it on a laptop (Chrome/Edge Web Bluetooth) or join the Android Closed Beta:** https://darksiliconlabs.com/obd-clinic/
>
> If you try it as a quick mobile/driveway companion alongside your main scan tool, what would make the PDF report or live-data view more useful in the real world?

---

### 15. Mobile-Mechanic & Independent Shop Forums (GarageJournal, ScannerDanner / Diagnostic Forums, Mobile Mechanic Groups)
- **Angle:** Short, practical, zero-fluff pitch focused on driveway reliability, laptop Web Bluetooth, offline PDF customer handoff, and Shop Accounts. **1 link** in body.

**Title:**
> Quick Bluetooth OBD2 companion (Android + Laptop Chrome/Edge) with offline PDF customer reports & Shop Accounts — Beta Testers Wanted

**Body:**
> Full disclosure up front: I'm an independent developer beta-testing an ad-free Bluetooth OBD2 tool called **OBD Clinic** (Android + Chrome/Edge Web Bluetooth), and if you do mobile diagnostics, pre-purchase inspections, or quick bay intake checks, I'd love real-world shop feedback.
>
> **Why it's handy as a lightweight companion tool:**
> - **100% offline core with no account required:** Read Stored/Pending/Permanent codes, I/M readiness, live sensors, and generate a **printable PDF Vehicle Health Report** (or CSV/JSONL log) right in a customer's driveway—no Wi-Fi or login needed.
> - **Laptop-friendly:** Plug in a BLE adapter (Vgate iCar Pro BLE, OBDLink CX/MX+) and open the Web Bluetooth version in Chrome or Edge on Windows, macOS, Linux, or Chromebook—no install.
> - **Read-only multi-ECU parked scans:** Goes beyond generic engine codes on supported transmission, hybrid/EV, climate, and TPMS modules.
> - **Clear shop path:** Local offline scanning has no daily car cap and no forced subscription. Optional server health checks & brand-specific car files cover 3 cars/day on a standard account, and **Shop Accounts with higher daily car limits** are available on request at `support@darksiliconlabs.com`.
>
> **Overview, Chrome/Edge Web Bluetooth app & Android Closed Beta signup:** https://darksiliconlabs.com/obd-clinic/

---

### 16. Facebook Neighborhood / Parent Group & Nextdoor (Zero-Jargon Family Car Post)
- **Best for:** Local neighborhood groups, Nextdoor, parent/family groups, or friends-and-family beta invites. Kept to **1 link** so Facebook/Nextdoor doesn't throttle multi-link posts.

**Title / Opening Line:**
> Free beta app for neighbors who hate Check Engine Light panic & surprise repair bills 🚗

**Body:**
> Hi neighbors! Full disclosure: I'm an independent developer building an ad-free Android app called **OBD Clinic** to help everyday drivers understand their cars without mechanic jargon—and I'm looking for a few local testers to try it out.
>
> If you've ever had a Check Engine Light pop on and wished you knew what it meant *before* walking into a repair shop (or wanted one simple place to keep track of 2–3 family cars), that's what this is for:
> - Plug a ~$25–$35 Bluetooth adapter (like the Vgate iCar Pro BLE on Amazon; Bluetooth only, not Wi-Fi) under your steering wheel—takes 5 seconds, no tools, and won't void your warranty.
> - Get **plain-English explanations** of Check Engine Light codes plus an **alphabetical list of possible causes with typical repair price ranges**.
> - Check **official government safety recalls (NHTSA)** for your car's year, make, and model.
> - Save a **printable PDF health report** (handy for a repair shop or when buying a used car) and let it quietly record drives in the background to catch battery or overheating issues early.
> - **No ads, no GPS tracking, zero sharing with insurance companies or data brokers, no per-VIN fees, no forced monthly subscription**—everything stays privately on your phone unless you choose to turn on optional features.
>
> *(Android 7+ phones, or free on any laptop using Chrome/Edge if you have an iPhone! Tip: if the link opens inside the Facebook/Nextdoor app, tap the ⋯ menu and choose "Open in Chrome" first.)*
>
> **Full info, 2-step beta signup & laptop version:** https://darksiliconlabs.com/obd-clinic/  
> Happy to answer any questions in the comments—including how to find the plug under your steering wheel or which ~$25 adapter to pick!

---

## Comment-Reply FAQ (Copy-Paste & Adapt)

**Q: Which OBD2 adapters work best?**
> Standard Bluetooth Classic and BLE ELM327-compatible adapters work well. Our top picks are **Vgate iCar Pro BLE** (~$30–$35, great everyday choice with auto-sleep) and **OBDLink CX / MX+** (~$60–$140, fastest multi-ECU throughput). Budget ELM327 clones work too—OBD Clinic detects and recovers from common `ATCRA` filter bugs automatically and shows your adapter's speed/reliability under *Your scanners*. **Wi-Fi adapters and locked proprietary dongles (BlueDriver, Carly, Fixd) are not supported.**

**Q: Will this brick my ECU, void my warranty, or let a cheap ELM327 clone hang my CAN bus?**
> **Software side:** OBD Clinic cannot flash, code, or modify ECU firmware. It is strictly read-only (standard OBD-II + read-only UDS `0x22` queries, plus standard DTC clearing), never sends extended-session switches (`0x10 03`), never touches steering, airbag, or ADAS modules, and immediately stops optional extra brake reads on any refusal or silence. Reading OBD-II data does not void your factory warranty (though avoid clearing codes right before a dealer warranty visit so the tech can see the original freeze-frame data).
> **Hardware side:** Your adapter is still physically wired to the OBD-II port under your steering wheel. We recommend reputable auto-sleep adapters (like Vgate iCar Pro BLE or OBDLink CX/MX+) rather than leaving a $5 no-name clone permanently plugged in (which can drain a 12V battery or glitch a bus). If any cheap adapter ever causes a dash chime or glitch, unplug it immediately—the bus recovers on its own.

**Q: How is this different from a free Check Engine Light scan at AutoZone?**
> A parts-store scan checks basic engine codes for 30 seconds while parked and hands you a code slip and a parts pitch. OBD Clinic stays with you: plain-English explanations with alphabetical possible causes and typical repair price ranges, official NHTSA safety recalls, automatic whole-drive recording to catch intermittent issues, read-only scans beyond the engine (transmission, hybrid/EV, climate, TPMS), offline PDF reports, and tracking for every car in your driveway.

**Q: How do you make money? Are you selling my driving data to insurance companies (LexisNexis / Verisk) or data brokers?**
> **Never.** We do not sell, rent, or share driving data, VINs, or personal info with insurance companies, telematics brokers (like LexisNexis or Verisk), or ad networks—period. Architecturally, OBD Clinic **never collects GPS coordinates**, never uploads your unique 6-digit VIN serial number, and keeps all local drive recordings on your phone by default.
> How we fund development and server costs: core local diagnostics stay free with no ads and **no forced subscription**; optional paid upgrades (like Pro features, Ask AI usage via Google Play Billing, or high-volume commercial Shop Accounts) pay for the app and servers directly—so you're the customer, never the product.

**Q: What's the catch with the free beta — will you rug-pull with a $10/mo paywall later?**
> No rug-pull. Everything that runs locally on your phone—live OBD-II readings, Mode 03/07/0A trouble codes, I/M readiness, local drive recording, offline PDF reports, and CSV/JSONL exports—has zero ongoing server cost to us, so there is **no forced subscription** and **no per-VIN paywall** just to read your own car. Features with real per-use or ongoing server costs (like optional *Ask AI*, expanded cloud features, or high-volume Shop Accounts) may be offered as optional paid upgrades, and you can export all your local drive logs (CSV/JSONL/PDF) from drive #1 so your data is never held hostage.

**Q: Why does the Google Play URL say `com.dmitry.obd2prolink`?**
> OBD Clinic started as an independent solo project originally called *OBD2 Pro Link* before it was renamed to **OBD Clinic** under Dark Silicon Labs. Google Play permanently locks an app's package ID after the first upload—changing it would force every existing tester to uninstall and lose their history—so the original package ID stays in the URL. Same independent developer, just a cleaner product name.

**Q: Can I use this to inspect multiple used cars, or as a mobile mechanic / small shop?**
> Yes! Local/offline scanning (live data, Stored/Pending/Permanent codes, I/M readiness, offline PDF reports, CSV/JSONL exports) has **no daily vehicle cap and requires no account**. Optional server-side Health Checks and brand-specific Car Files cover up to **3 different cars/day** on a standard signed-in account. Independent shops and mobile mechanics who need higher daily limits can request a **Shop Account** anytime by emailing `support@darksiliconlabs.com`.

**Q: Can it do ECU coding, flashing, or bi-directional actuator resets?**
> **No—by design.** OBD Clinic is strictly a **read-only diagnostic tool** (plus standard OBD-II code clearing). Multi-ECU sweeps use read-only standard and UDS (`0x22`) queries and never send invasive `0x10 03` session switches or touch steering, airbag, or ADAS modules.

**Q: Is it open-source?**
> No—**OBD Clinic is privacy-first, closed-source** software (our diagnostic rules and custom brand vehicle layouts are proprietary). We are upfront about that and keep our privacy posture independently verifiable: zero ads, zero tracking SDKs, zero external CDNs in the app UI, zero GPS collection, and offline scans generate zero outbound traffic (verifiable with NetGuard/RethinkDNS or Chrome DevTools on Web Bluetooth).

**Q: Why should I trust a closed-source app with my Google Sign-In? What permissions/scopes does it ask for?**
> First: **you don't have to sign in.** Live data, Stored/Pending/Permanent codes, I/M readiness, hands-free local drive recording, permanent local storage of unsynced drives, offline PDF reports, CSV/JSONL export, and NHTSA recall lookups all work with **no account**—and offline scans generate zero outbound traffic.
> Second: if you choose to enable optional server features (Health Checks, proprietary brand Car Files, or phone↔desktop sync), Google Sign-In runs through your system browser (PKCE OAuth—never an embedded WebView) and requests **basic identity/email only (`openid email profile`)**—zero access to your Gmail, Drive, Contacts, or Calendar. We use it purely for cross-device sync and anti-abuse without storing passwords ourselves; you're welcome to use a secondary Google account. Note that once you link a phone to an account, its *shared* drives are tied to that account so they sync across devices, and you can permanently delete your account and all synced data in-app (`Settings → App → Your account → Delete account`) or via `https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account` anytime.

**Q: What about privacy? Do you track my GPS or sell my VIN?**
> Zero ads, zero cross-app tracking, zero insurance/LexisNexis/Verisk/data-broker sharing, and **zero GPS location collection** (Android 8–11 only asks for Location permission because the OS requires it for BLE scanning; Android 12+ uses `neverForLocation`). Everything stays local on your phone by default. Optional online lookups truncate VINs to at most the **first 8–11 characters** (year/make/model/plant—never the unique 6-digit serial number), and you can export or delete all shared data or your account right inside Settings.

**Q: What about iPhone, iOS, Apple CarPlay, or Android Auto head-unit projection?**
> Right now OBD Clinic is **Android (7.0+ via Play; signed Android 6.0 APK available on request) + desktop Chrome/Edge Web Bluetooth** only. There is no iPhone/iOS app and no CarPlay or Android Auto head-unit projection app (we deliberately keep OBD Clinic screen-free while driving, and we're focusing on getting Android rock-solid before promising an iOS timeline). If you use an iPhone, you can still use our free Web Bluetooth version on any Windows, Mac, Linux, or Chromebook laptop with a BLE adapter (iOS Safari and Firefox do not support Web Bluetooth).

**Q: Does it tell me the exact #1 part to replace?**
> No app can honestly guarantee a single fix from a code alone without physical inspection. OBD Clinic explains what the code and live readings mean in plain English, lists possible causes **alphabetically** with typical repair price ranges, and pulls official NHTSA recalls and owner complaints so you or your mechanic can narrow it down faster.

**Q: Will leaving it installed drain my battery or mess up my Bluetooth headphones/medical devices?**
> We specifically engineered OBD Clinic to be a good shared-Bluetooth citizen: on Android 8+ it runs **0 idle timer BLE scans**, filters strictly to adapters this phone has recorded with (≤3 filters), uses a 30-minute car-stereo wakeup window, never opens BLE connections to Classic-only devices, and holds **0 open GATT handles** when idle. If you ever notice unexpected Bluetooth activity on a specific phone model, please report it via {{FEEDBACK_URL}}!
