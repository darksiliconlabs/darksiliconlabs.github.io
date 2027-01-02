# 05 — Persona Messaging Matrix (Master Reference)

Master positioning reference for **OBD Clinic** and **Dark Silicon Labs**, synthesized from the persona and Pass 3 adversarial audits in [`./personas/`](./personas/):

- [`01-everyday-driver.md`](./personas/01-everyday-driver.md) — Everyday Non-Technical Car Owner & Family Driver
- [`02-diy-enthusiast-hybrid.md`](./personas/02-diy-enthusiast-hybrid.md) — Skeptical DIY Mechanic, Car Enthusiast & Hybrid/EV Owner
- [`03-used-car-buyer-and-shop.md`](./personas/03-used-car-buyer-and-shop.md) — Used-Car Buyer, Multi-Car Household & Independent Shop / Mobile Mechanic
- [`04-privacy-poweruser-tester.md`](./personas/04-privacy-poweruser-tester.md) — Privacy-First User, Android Power User & Play Closed-Beta Tester
- [`05-redteam-mods-and-skeptics.md`](./personas/05-redteam-mods-and-skeptics.md) — Red-Team Audit: Grumpy Subreddit Moderators & Hostile Top-Commenters
- [`06-ux-a11y-conversion-audit.md`](./personas/06-ux-a11y-conversion-audit.md) — UX, Accessibility & Conversion Audit
- [`07-legal-seo-consistency-audit.md`](./personas/07-legal-seo-consistency-audit.md) — Legal, Play Policy, SEO & Cross-Repo Consistency Audit

---

## 1. At-a-Glance Persona Matrix

| Persona | Core Pain | Primary Hook | Top Proof Points | Best Channels |
| :--- | :--- | :--- | :--- | :--- |
| **1. Everyday / Family Driver** | Check Engine Light panic before a trip, surprise repair bills, parts-store jargon (`P0420` slips), managing 2–3 family cars, telematics/insurer tracking anxiety. | *"Plain-English answers when your Check Engine Light turns on—so you walk into the shop informed."* | 5-second plug-in under the steering wheel (~$25–$35 Bluetooth adapter, no tools); alphabetical possible causes with typical repair price ranges; official NHTSA safety recalls; hands-free drive logging for intermittent issues; no ads, no GPS, zero insurance/LexisNexis/Verisk/data-broker sharing, no per-VIN fees, no forced subscription. | Google Play Store, `darksiliconlabs.com/obd-clinic/`, Facebook Neighborhood / Nextdoor, modmail-cleared `r/Cartalk` |
| **2. DIY Mechanic & Hybrid / EV Enthusiast** | Manual logging fatigue in Torque/Car Scanner, flaky ELM327 clones dropping frames, bogus community PIDs, $60–$100/yr forced subscriptions. | *"Hands-free whole-drive logging and read-only multi-ECU visibility with `ATCRA` clone recovery and signal sanity checks—no forced subscription."* | Auto start-to-ignition-off capture (up to 4 hrs/log, adaptive sampling) + local export; read-only UDS (`0x22`) sweeps (engine, trans, hybrid/EV battery, inverter, climate, cluster, TPMS) with zero `0x10 03` session switches; 12V cross-check + static-signal filtering; Reading Check card; zero insurance/data-broker sharing; Chrome/Edge Web Bluetooth review. | `r/obd2`, `r/hybrids`, XDA Developers, make subs (`r/Hyundai`, `r/subaru`, `r/f150`), modmail-cleared `r/AndroidAuto` |
| **3. Used-Car Buyer & Small Shop / Mobile Mechanic** | Sellers clearing a Check Engine Light right before a test drive; per-VIN paywalls; apps demanding Wi-Fi or forced login in a driveway or dead-zone bay; fake single-part "magic fix" gimmicks. | **Buyer:** *"Spot cleared lights and export a 100% offline PDF Vehicle Health Report before you sign."*<br>**Shop:** *"100% offline core with no login, printable customer PDFs, and Shop Accounts on request."* | Mode 03 (Stored), Mode 07 (Pending), Mode 0A (Permanent) codes + I/M emissions readiness monitors; 100% offline printable PDF Vehicle Health Report + CSV/JSONL exports; no per-VIN paywalls; unlimited local/offline scanning; 3 cars/day standard signed-in tier + higher-limit **Shop Accounts** via `support@darksiliconlabs.com`. | Modmail-cleared `r/whatcarshouldibuy` & `r/usedcars`, GarageJournal / mobile-mechanic & diagnostic forums, Play Store *(note: `r/MechanicAdvice` is repair Q&A only — high removal risk)* |
| **4. Privacy-First User, Android Power User & Beta Tester** | Ad SDKs, stealth GPS tracking, insurance/LexisNexis/Verisk telematics brokering, background BLE battery drain / earbud & medical-device interference, blurry offline vs. account boundaries, Play Closed Testing friction. | *"Privacy-first, closed-source diagnostics with zero ads, zero GPS, zero insurance/data-broker sharing, zero idle BLE scans, and a zero-install Chrome/Edge Web Bluetooth tryout."* | Zero ads/trackers/external CDNs; zero GPS (Android 8–11 Location is OS BLE requirement only); zero insurance/LexisNexis/Verisk/data-broker sharing; minimal Google OAuth PKCE scopes (`openid email profile` only—no Gmail/Drive/Contacts); shared Bluetooth footprint (0 idle scans on Android 8+, ≤3 known-adapter filters, 30-min car-stereo window, 0 idle GATT handles); unsynced local drives kept permanently (synced trim after 30 days); clear Offline vs. Optional Google Sign-In table; inspectable in DevTools / NetGuard / RethinkDNS. | `r/AndroidClosedTesting`, `r/TestersCommunity`, `r/alphaandbetausers`, XDA Developers, `r/Android` (Saturday showcase thread or Gate 4 public Play only), `r/privacy`-adjacent comment replies (**NEVER `r/fossdroid`**) |

---

## 2. Detailed Persona Playbooks (Objections & Rebuttals)

### Persona 1: Everyday / Family Driver
- **Voice Register:** Warm, calm, reassuring—like a knowledgeable neighbor explaining a dashboard light without talking down. Avoid raw acronyms (`ECU`, `PID`, `DTC`, `ELM327`, `BLE`, `ATCRA`, `UDS`, `sideload`) in headlines.
- **Top Objections & Rebuttals:**
  1. *"Do I need tools or to open the hood?"* → No. Every gas/hybrid car sold in the U.S. since 1996 has a standard plug under the dashboard near the steering wheel. A ~$25–$35 Bluetooth adapter snaps in in 5 seconds.
  2. *"Will it hurt my car, void my warranty, or drain my battery?"* → No. Reading is strictly read-only and won't void your warranty. Unplug when done or pick an auto-sleep adapter (Vgate iCar Pro BLE or OBDLink CX/MX+).
  3. *"Why not just get a free scan at AutoZone?"* → A parts store gives a 30-second parked code slip and a parts pitch. OBD Clinic explains codes in plain English with typical repair price ranges, checks official NHTSA safety recalls, records full drives to catch intermittent issues, checks beyond the engine, and covers every car in your driveway.
  4. *"Is it safe to drive with my Check Engine Light on?"* → A steady light usually means schedule a check soon; a **flashing** light, overheating, or loss of power means pull over safely and call a mechanic. OBD Clinic is informational—never use your phone while driving.
  5. *"Why do I have to join a Google Group to test it?"* → Google Play requires it for early-access apps. Zero spam; use the **exact same Gmail** for both steps and open in Chrome if coming from Reddit/Facebook.

### Persona 2: DIY Mechanic & Hybrid / EV Enthusiast
- **Voice Register:** Direct, technical, peer-to-peer engineer tone. Lead with specific protocol/hardware problems solved and honest scope boundaries.
- **Top Objections & Rebuttals:**
  1. *"Why install this if I already own Torque Pro or Car Scanner?"* → Keep them for live windshield gauges or brand coding. Use OBD Clinic for **hands-free whole-drive logging**, longitudinal health history, read-only multi-ECU sweeps, `ATCRA` clone recovery, signal sanity checks, and desktop review over Web Bluetooth—with no $60/yr subscription.
  2. *"Can it do BMW/VAG coding, EPB retraction, or bi-directional actuator tests?"* → **No—by design.** Strictly read-only diagnostics + standard DTC clear. Never sends `0x10 03` extended session switches and stays off steering, airbag, and ADAS modules.
  3. *"Community PID CSVs always show fake or mis-scaled numbers."* → OBD Clinic cross-checks auxiliary 12V readings against standard ECU voltage, flags static/doubtful signals instead of displaying garbage, and shows exact module coverage in the **Reading Check** card.
  4. *"Does it work with my cheap ELM327 clone or Wi-Fi dongle?"* → Standard Bluetooth Classic/BLE ELM327 adapters work (with automatic `ATCRA` filter recovery and latency diagnostics), though Vgate iCar Pro BLE and OBDLink MX+/CX are fastest. **Wi-Fi adapters and locked proprietary dongles (BlueDriver, Carly, Fixd) are not supported.**

### Persona 3: Used-Car Buyer, Multi-Car Household & Small Shop / Mobile Mechanic
- **Voice Register:** Practical, candid, mechanic-respecting. Never claim an app replaces a lift inspection or guarantees a single #1 part to replace.
- **Top Objections & Rebuttals:**
  1. *"Can it catch a seller who cleared the Check Engine Light before my test drive?"* → Yes—checks **I/M Emissions Readiness monitors** alongside **Mode 03 (Stored), Mode 07 (Pending), and Mode 0A (Permanent)** trouble codes. Incomplete monitors or a Mode 0A permanent code with the dash light off are strong red flags.
  2. *"Does this replace a pre-purchase inspection?"* → No. It screens electronic health on the lot in 5 minutes and generates an **offline PDF Vehicle Health Report**, but cannot see brakes, frame rust, suspension wear, or leaks. Always put your top choice on a lift.
  3. *"Do I have to pay per VIN for 3 family cars or multiple cars I'm shopping?"* → **No per-VIN paywalls.** Local/offline scanning is unlimited, and family cars get separate histories with one-tap switching.
  4. *"I'm a mobile mechanic / small shop scanning 5+ cars a day—will I get blocked?"* → Local offline core (live readings, Mode 03/07/0A codes, I/M readiness, offline PDF reports, CSV/JSONL exports) has **no daily cap and requires no account**. Standard signed-in accounts cover up to **3 different cars/day** for server Health Checks and brand-specific Car Files; email `support@darksiliconlabs.com` for a **Shop Account** with higher daily limits.

### Persona 4: Privacy-First User, Android Power User & Closed-Beta Tester
- **Voice Register:** Radically transparent, verifiable, zero marketing fluff. State trade-offs upfront before anyone has to ask.
- **Top Objections & Rebuttals:**
  1. *"Where's the source code? Why link to GitHub?"* → OBD Clinic is **privacy-first, closed-source** software (our diagnostic rules and brand signal layouts are proprietary IP). What you *can* verify: zero ad/analytics SDKs, zero external CDNs in the app UI, zero outbound traffic during offline scans (test with NetGuard/RethinkDNS), and browser-sandboxed Web Bluetooth inspectable in Chrome DevTools.
  2. *"Is 'no account required' a bait-and-switch?"* → No. Live readings, standard DTC read/clear, hands-free whole-drive recording, permanent local storage of unsynced drives, and data export work **100% offline with no account**. Optional Google Sign-In unlocks server Health Checks/Trends, brand Car Files, phone↔desktop sync, and opt-in email digests—and we state plainly that linking a phone ties its *shared* drives to your account (no longer anonymous).
  3. *"Will this drain my battery or break my earbuds / smartwatch / medical BLE device?"* → No. On Android 8+, OBD Clinic runs **0 idle timer scans**, filters strictly to adapters this phone has recorded with (≤3 filters), limits car-stereo wakeups to 30 minutes, never opens BLE GATT to Classic-only devices, and holds **0 open GATT handles** when idle.
  4. *"Are you selling my driving data to insurance companies (LexisNexis / Verisk) or planning a $10/mo rug-pull after beta?"* → **Never.** Zero insurance, telematics-broker, or data-broker sharing (and zero GPS collection). Core local diagnostics stay free and offline with **no forced subscription** (export CSV/JSONL/PDF from drive #1); optional Pro / Ask AI Play Billing upgrades and commercial Shop Accounts fund ongoing server costs directly.
  5. *"I don't have an OBD2 adapter—can I still help with the 14-day Play test?"* → Yes. Install, open once to check UI/Settings/About, and open briefly every few days for 14 days. Without a paired adapter, it runs **0 background scans** and uses ~0% background battery.

---

## 3. Consumer vs. Technical Jargon Translation Quick-Reference

| Technical Term (OK on `r/obd2`, XDA, `r/hybrids`) | Plain-English Equivalent (Use on Play Store Top, Everyday Posts, Nextdoor) |
| :--- | :--- |
| Multi-ECU deep scans (UDS `0x22`) | Checks beyond the basic engine light (transmission, hybrid/EV battery, climate, TPMS) |
| Bluetooth Classic / BLE ELM327 adapter | Standard ~$25–$35 Bluetooth plug-in adapter (plugs under your steering wheel in 5 seconds, no tools) |
| Longitudinal health history | Complete health log for every car in your driveway |
| Shared Bluetooth footprint / 0 idle GATT handles | Won't drain your battery or interfere with your car stereo, earbuds, or medical devices |
| Diagnostic Trouble Codes (DTCs) | Check Engine Light codes (like `P0420`) explained in plain English |
| Web Bluetooth companion | Free laptop companion in Chrome or Edge—no download needed |
| Android 6.0 signed sideload APK | *(Footnote / FAQ only)* Have an older Android 6 phone? Email us for a compatible installer |

---

## 4. Hard Do-Not-Say & Compliance Guardrails (All Channels)

1. **Patent Guardrail (Strict — Zero Exceptions):**
   - **NEVER** claim OBD Clinic ranks "most likely fixes," scores or counts repairs, predicts failures by mileage, or learns fixes from what owners/users repaired.
   - **ALWAYS** say: *plain-English explanations*, *alphabetical possible causes with typical repair price ranges*, *official NHTSA recalls and owner complaints*.
2. **Closed-Source Transparency (Never Claim Open-Source):**
   - **NEVER** claim or imply OBD Clinic is open-source / FOSS. Always state **privacy-first, closed-source** when discussing architecture or privacy.
   - **NEVER** post to `r/fossdroid` or F-Droid forums.
3. **Read-Only Diagnostic Boundary:**
   - **NEVER** claim ECU coding, flashing, module programming, or bi-directional actuator resets (e.g., EPB retraction, injector coding). Always state **read-only diagnostics + standard DTC clearing**.
4. **Hardware & Platform Honesty:**
   - **NEVER** claim support for Wi-Fi OBD2 adapters, locked proprietary dongles (BlueDriver, Carly, Fixd), iOS native app, or Web Bluetooth on iOS Safari / Firefox.
   - Always note that a Bluetooth OBD2 adapter is **sold separately**, Android 7.0+ is via Google Play (Android 6.0 via separate signed APK on request), and Web Bluetooth requires **BLE adapters** in desktop Chrome/Edge.
5. **Privacy, Account, Monetization & Email Hygiene:**
   - Always state **No Forced Subscription** (never unqualified `"No Subscriptions"`): core local diagnostics are free and offline, while optional future Pro / Ask AI Play Billing upgrades and Shop Accounts fund server-cost features (never a rug-pull on local core).
   - Explicitly state **zero insurance / LexisNexis / Verisk / data-broker sharing** whenever discussing automatic drive recording or monetization.
   - Use `support@darksiliconlabs.com` for all inbound support, beta feedback, and Shop Account requests (`reports@darksiliconlabs.com` is outbound-only via Resend for Gate 4 email digests — never advertise it as an inbound feedback address).
   - Never claim "100% offline" without clarifying that server Health Checks, NHTSA lookups, Ask AI, and email reports use the internet.
   - Always clarify that linking a phone to a Google account ties its *shared* drives to that account (no longer anonymous), and that email reports activate at public Play launch (Gate 4).
   - Never include real personal names, family members, real VINs, private emails, personal `github.io` URLs, proprietary vault rules/thresholds, or `"LLC"` in public copy.
