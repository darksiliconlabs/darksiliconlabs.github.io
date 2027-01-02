# 02 — Google Play Store Listing (OBD Clinic)

Ready-to-paste copy for Google Play Console (`com.dmitry.obd2prolink`). All copy adheres strictly to the patent guardrail, matches `privacy.html`, and addresses all four user personas (Everyday/Family Driver, DIY/Hybrid Enthusiast, Used-Car Buyer & Small Shop, Privacy/Power User).

---

## 1. App Title (29 / 30 characters)

```text
OBD Clinic: Car Health & Scan
```

*(Alternative, 25 / 30 chars: `OBD Clinic: OBD2 Car Scan`)*

---

## 2. Short Description (76 / 80 characters)

```text
Plain-English Check Engine Light help, multi-ECU scan & auto drive recorder.
```

*(Alternative, 77 / 80 chars: `Plain-English OBD2 car health checks, multi-ECU scans & auto drive recording.`)*

---

## 3. Full Description (3,969 / 4,000 characters)

```text
Check Engine Light just turn on? OBD Clinic connects to a standard Bluetooth OBD2 adapter (sold separately; Wi-Fi adapters not supported) and explains what your car's computers are seeing—in plain English, so you can walk into the shop informed.

Plug into the port under your steering wheel in 5 seconds—no tools, no opening the hood. Check a sudden dashboard light, inspect a used car before you buy, track a family garage, or log drives hands-free—with zero ads, zero GPS tracking, zero insurance or data-broker sharing, and no forced subscription.

PLAIN-ENGLISH DIAGNOSTICS & POSSIBLE CAUSES
• Read and clear standard trouble codes with plain-English explanations—no cryptic hex codes.
• Review an alphabetical list of possible causes with typical repair price ranges before approving a repair estimate.
• Check official NHTSA safety recalls and owner complaints for your vehicle's year, make, and model.

USED-CAR PRE-PURCHASE CHECKS & OFFLINE PDF REPORTS
• Buying a used car? Check Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) codes plus emissions (I/M) readiness monitors to help spot recently cleared lights.
• Export a printable, 100% offline PDF Vehicle Health Report—or CSV/JSONL drive logs from drive #1—even with zero cell signal on a lot.

AUTOMATIC DRIVE RECORDING & SHARED BLUETOOTH FOOTPRINT
• Records whole drives automatically (up to 4 hours/log with smart row thinning) and backs off cleanly when the car shuts off.
• Tracks coolant, oil, transmission, hybrid/EV battery & inverter temps, fuel trims, 12V battery, misfires, and TPMS where supported.
• Respects your phone's shared Bluetooth: zero idle timer BLE scans on Android 8+, car-stereo wakeup window, and zero idle GATT handles—won't disrupt earbuds, smartwatches, or medical BLE devices.

READ-ONLY MULTI-ECU SCANS & ADAPTER DIAGNOSTICS
• Parked multi-ECU sweeps across supported engine, transmission, hybrid/EV, climate, cluster, and TPMS modules using read-only standard and UDS (0x22) queries.
• Built-in Reading Check shows basic, standard, and brand signals your car reports, with signal sanity checks to flag doubtful readings.
• Scanner diagnostics measure reply latency and recover from common ELM327 clone ATCRA quirks.
• Read-only (+ standard code clearing)—no ECU coding, flashing, or bi-directional actuator resets.

MULTI-CAR HOUSEHOLDS, WEB COMPANION & SHOP USE
• Track multiple family cars with no per-VIN paywalls and one-tap switching.
• Companion Chrome/Edge Web Bluetooth web app on desktop (Windows, macOS, Linux, Chromebook; BLE adapters).
• Core local diagnostics are free with no forced subscription, account, or internet; optional Pro and Ask AI upgrades are available via Google Play. Standard signed-in accounts cover up to 3 different cars/day for server health checks and brand car files; higher-limit Shop Accounts are available on request at support@darksiliconlabs.com.

PRIVACY-FIRST BY DESIGN (CLOSED-SOURCE)
• Zero ads, zero tracking SDKs, zero GPS collection, and zero sharing of driving data with insurers, telematics brokers (LexisNexis/Verisk), or data brokers (Android 8–11 requests Location solely for OS BLE scanning).
• Unsynced local drives stay on your phone permanently (already-synced drives trim locally after 30 days).
• Optional Google Sign-In unlocks server Health Checks, Trends, multi-device sync, and opt-in email reports (linking a phone ties its shared drives to your account). Export or delete your data or account anytime in Settings.

COMPATIBLE HARDWARE & IMPORTANT NOTES
• Supports Bluetooth Classic & BLE ELM327-compatible adapters (Vgate iCar Pro BLE, OBDLink MX+/CX, ELM327). Wi-Fi adapters and locked proprietary dongles are not supported.
• Requires Android 7.0+ via Google Play and a Bluetooth OBD2 adapter (sold separately).
• Informational only—does not replace a mechanic's lift inspection. Never use your phone while driving; if your Check Engine Light is flashing, pull over safely and call a mechanic.
```

---

## 4. Data Safety Form — Talking Points (Aligned with `privacy.html`)

Use these exact facts when filling out or updating the Play Console **Data Safety** declaration:

- **Architecture:** Privacy-first, closed-source software. Zero ads, zero third-party advertising or analytics SDKs, zero cross-app tracking, zero insurance/LexisNexis/Verisk/data-broker sharing, and zero external CDN dependencies inside the app UI.
- **Location:** **Not collected.** (`BLUETOOTH_SCAN` uses `neverForLocation` on Android 12+. If Play reviewers flag `ACCESS_FINE_LOCATION` on Android 8–11, note it is strictly required by older Android OS versions for BLE scanning and no GPS coordinates are ever read, stored, or transmitted.)
- **Offline / Local-Only Default:** Reading live data, Mode 03/07/0A trouble codes, I/M readiness, recording whole drives locally, generating offline PDF Vehicle Health Reports, and exporting CSV/JSONL logs require **no account and upload nothing**. Unsynced local drives remain on-device permanently; only already-synced drives trim locally after 30 days.
- **Optional Account (Google Sign-In):** Collects Name, Email address, and optional **Shop Name** (if requesting a Shop Account) solely for account functionality (syncing linked phones/computers, server Health Checks & Trends, brand-specific Car Files, and Shop Accounts). **Transparency note:** once a user links a phone to an account, its *shared* drives are tied to that account so they sync across devices (they are no longer anonymous). Users can delete their account and all linked data directly in-app (`Settings -> App -> Your account -> Delete account`), on the web version, or by email.
- **Opt-In Anonymous Car Data Sharing (Off by default):** When enabled without a linked account, uploads drive summaries, compressed sensor logs, scanner performance stats (model name, reply timing—never Bluetooth MAC address), and at most the **first 11 characters of the VIN** (year/make/model/plant only; never the unique 6-digit vehicle serial number). No GPS, name, or email is included. Deletable in-app (`Settings -> App -> Delete my shared data`).
- **Opt-In Reading Check & Shared Platform Discovery (requires anonymous car data sharing):** Reading Check compares recorded readings against expected signals using the first 11 VIN characters so missing signals can be retried; Shared Platform Discovery shares which read-only diagnostic requests your car's modules answered, learned signal labels, and module part/software numbers (never serial numbers or full VIN), keyed by random install ID + first 8 VIN characters + model year.
- **Health Checks & Car Files:** Sends drive min/max/avg metrics, vehicle year/make/model/engine, trouble codes, and a scrambled car code (or first 8 VIN chars for model signal lookup). Numbers are processed on the server to return findings and are not stored permanently; short-lived anti-abuse rate-limit hashes are kept up to 2 days (7 days for drive fingerprints).
- **Optional Ask AI:** Sends the user's question + anonymized current readings snapshot over HTTPS to the Gemini API; question text is not stored on our servers (only usage/token counters per install).
- **Optional Email Health Reports (Off by default; activates at public release / Gate 4):** Double opt-in email address stored only when confirmed, delivered via Resend (`reports@darksiliconlabs.com` — outbound-only), with one-tap unsubscribe.
- **In-App Purchases:** Optional Pro and Ask AI upgrades handled by Google Play Billing; purchase tokens verified server-side; payment card details are never seen or stored.
- **Encryption in transit:** Yes (HTTPS/TLS for all network calls).
- **Privacy Policy URL:** `https://darksiliconlabs.com/obd-clinic/privacy.html`
- **Data & Account deletion mechanism:** Yes, both in-app (`Settings -> App -> Your account -> Delete account` and `Settings -> App -> Delete my shared data`) and via web URL: `https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account` (or `legal@darksiliconlabs.com`). Note: per the privacy policy, de-identified `scanner_history` metrics, records keyed only by random install ID without name/email (Google Play purchase entitlements, Ask AI usage counts, and opt-in shared platform discovery capabilities), and short-lived anti-abuse counters / pause notes are retained (install-ID-keyed records can also be removed on request via `legal@darksiliconlabs.com`).

---

## 5. What's New Release Notes Template (≤ 500 chars)

```text
What's new in v{{VERSION}}:
• Improved shared Bluetooth coexistence (zero idle BLE scans on Android 8+) so car stereos, earbuds, and medical devices stay undisturbed.
• Faster, more reliable read-only multi-ECU sweeps and adapter ATCRA recovery.
• Updated Reading Check card (Basic / Standard / Brand) and offline PDF Vehicle Health Reports.
• Security and stability improvements across Android and Chrome/Edge Web Bluetooth.

Feedback or Shop Account requests: support@darksiliconlabs.com.
```

*(Character count with `v5.10.11`: ~486 / 500 characters.)*

---

## 6. 8-Screenshot Storyboard & Captions (Persona-Aligned)

Target resolution: **1080 × 1920 px** (9:16 portrait) for phone screenshots, dark theme, high-contrast callout header above device frame, zero real VINs, plates, or personal names (use synthetic demo vehicle data).

| # | Target Persona | Screen to Capture | Top Caption (Short, Scannable) | Visual Highlights |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Everyday Driver | Home / Vehicle Health Overview | **Understand your car in plain English** | Clean health summary card, active vehicle badge (e.g., *2021 Compact Hybrid*), clear status pills, subtle *"Works with standard Bluetooth OBD2 adapters"* cue, zero clutter. |
| **2** | Everyday + Used-Car Buyer | Trouble Codes, I/M Readiness & Possible Causes | **Check codes, readiness & typical costs** | Sample DTC card (e.g., `P0420` or `P0171`), Stored/Pending/Permanent + I/M Readiness badge, plain-English summary, alphabetical **Possible Causes** list with repair cost ranges. |
| **3** | Everyday + Android Auto | Automatic Drive Recording | **Hands-free drive recording** | Completed drive summary showing duration, distance, coolant/battery/fuel trim ranges, automatic capture status, and polite Bluetooth note. |
| **4** | DIY / Hybrid Enthusiast | Multi-ECU Deep Scan & Reading Check | **Go beyond generic engine codes** | Read-only Scan screen showing Engine, Transmission, Hybrid/EV, Climate, and TPMS modules + the 3-group **Reading Check** card (Basic / Standard / Brand). |
| **5** | Enthusiast + Used-Car / Shop | Live Telemetry Trends & Offline PDF Report | **Spot overheating & export offline PDFs** | Clean Chart.js multi-signal trace (coolant + transmission/inverter temp + 12V voltage) paired with a crisp **Offline PDF Vehicle Health Report** inset. |
| **6** | Multi-Car Household + Buyer | Multi-Car Garage, Recalls & Complaints | **Track all your family cars—no per-VIN fees** | Top multi-vehicle switcher (*2021 Hybrid*, *2019 Family SUV*, *2016 Commuter*) + official NHTSA safety recalls and model-level owner complaints. |
| **7** | DIY Enthusiast | Scanner Speed & Compatibility | **Know how well your adapter performs** | "Your scanners" view showing adapter model name (e.g., *Vgate iCar Pro BLE*), reply speed, and connection health—no Bluetooth MAC addresses. |
| **8** | Privacy / Power User | Privacy Controls & Web Companion | **Privacy-first. Android + Web Bluetooth.** | Settings screen highlighting *No ads, no GPS, offline default, Delete my data* alongside a clean callout for the zero-install Chrome/Edge laptop Web version. |

### Feature Graphic (1024 × 500 px)
- **Background:** Dark Slate / Obsidian (`#080c15` to `#0f172a` subtle gradient) matching `darksiliconlabs.com`.
- **Left:** **OBD Clinic** wordmark + Dark Silicon Labs badge + tagline *"Plain-English Car Diagnostics"* + subtle sub-line *"No Ads · No GPS · Android & Web Bluetooth"*.
- **Right:** Tilted phone mockup showing the Health Overview screen with subtle cyan (`#38bdf8`) signal waveform accent.
- **Keep safe margins:** Leave 80px padding on all sides so Google Play's rounded corners and overlay play button never clip text.
