# 02 — Google Play Store Listing (OBD Clinic)

Ready-to-paste copy for Google Play Console (`com.dmitry.obd2prolink`). All copy adheres strictly to the patent guardrail and matches `privacy.html`.

---

## 1. App Title (29 / 30 characters)

```text
OBD Clinic: Car Health & Scan
```

*(Alternative, 26 / 30 chars: `OBD Clinic: OBD2 Car Scan`)*

---

## 2. Short Description (80 / 80 characters)

```text
Plain-English OBD2 car diagnostics, multi-ECU scans & automatic drive recording.
```

*(Alternative, 77 / 80 chars: `Plain-English OBD2 car health checks, multi-ECU scans & auto drive recording.`)*

---

## 3. Full Description (~2,650 / 4,000 characters)

```text
OBD Clinic connects to your Bluetooth OBD2 adapter and explains what your car's computers are seeing—in plain English.

Whether you have a Check Engine light on, want to keep a permanent health record of your daily driver, or want to check battery, transmission, and hybrid temperatures beyond basic generic codes, OBD Clinic turns raw OBD-II data into clear, actionable information.

PLAIN-ENGLISH DIAGNOSTICS & POSSIBLE CAUSES
• Read and clear standard Diagnostic Trouble Codes (DTCs) with clear descriptions—no cryptic hex codes.
• Review alphabetical lists of possible causes with typical repair price ranges so you can walk into a shop informed.
• Check NHTSA recalls and owner complaints for your vehicle's year, make, and model.

AUTOMATIC, HANDS-FREE DRIVE RECORDING
• Plug in a compatible Bluetooth OBD2 adapter and drive—OBD Clinic captures whole drives automatically and pauses cleanly when the car shuts off.
• Track engine coolant, oil and transmission temperatures, fuel trims, 12V battery behavior, misfire counters, and hybrid battery metrics over time.
• Designed to share your phone's Bluetooth politely without constant background scanning.

MULTI-ECU DEEP SCANS & LIVE READINGS
• Run parked multi-ECU sweeps to discover supported engine, transmission, hybrid, climate, and instrument modules on your vehicle.
• Built-in Reading Check shows which basic, standard, and brand-specific signals your car reports.
• Scanner speed & reliability diagnostics help you spot slow or flaky adapters.

COMPANION WEB VERSION FOR YOUR COMPUTER
• Prefer a bigger screen? Connect your Bluetooth OBD2 adapter directly from Chrome or Edge on your laptop with our companion Web Bluetooth version and sync drives with an optional account.

PRIVACY-FIRST BY DESIGN
• Zero ads and zero third-party ad or analytics trackers.
• No GPS location collection—Android 8–11 only asks for Location permission because the OS requires it for Bluetooth scanning.
• Local-first storage: reading your car, viewing codes, and recording drives require no account.
• Cloud health checks, anonymous car data sharing, Ask AI, and automated email health reports are strictly opt-in (off by default), and you can export or delete your data anytime.

COMPATIBLE HARDWARE
Works with standard Bluetooth Classic and Bluetooth Low Energy (BLE) ELM327-compatible OBD2 adapters, including Vgate iCar Pro BLE, OBDLink MX+/CX, and similar adapters. (Wi-Fi adapters are not supported.)

IMPORTANT NOTES
• Requires Android 7.0+ via Google Play and a Bluetooth OBD2 adapter (sold separately).
• Diagnostic information is for informational purposes only. Never operate your phone while driving, and consult a qualified mechanic for safety-critical repairs.
```

---

## 4. Data Safety Form — Talking Points (Aligned with `privacy.html`)

Use these exact facts when filling out or updating the Play Console **Data Safety** declaration:

- **Ads & Tracking:** No ads. No third-party advertising SDKs or cross-app tracking.
- **Location:** **Not collected.** (If Play reviewers flag the `ACCESS_FINE_LOCATION` permission on Android 8–11, note it is strictly required by older Android OS versions for BLE scanning and no GPS coordinates are ever read, stored, or transmitted.)
- **Local-only default:** Reading live data, trouble codes, and recording drives locally require no account and upload nothing.
- **Optional Account (Google Sign-In):** Collects Name and Email address solely for account functionality (syncing linked phones/computers, server health checks, and shop accounts). Users can delete their account and all linked data directly in-app (`Settings -> App -> Your account -> Delete account`), on the web version, or by email.
- **Opt-In Anonymous Car Data Sharing (Off by default):** When enabled, uploads drive summaries, compressed sensor logs, scanner performance stats (model name, reply timing—never Bluetooth MAC address), and the **first 11 characters of the VIN** (year/make/model/plant only; never the unique 6-digit vehicle serial number). No GPS, name, or email is included. Deletable in-app (`Settings -> App -> Delete my shared data`).
- **Health Checks & Car Files:** Sends drive min/max/avg metrics, vehicle year/make/model/engine, trouble codes, and a scrambled car code (or first 8 VIN chars for model signal lookup). Numbers are processed on the server to return findings and are not stored permanently; short-lived anti-abuse rate-limit hashes are kept up to 2 days (7 days for drive fingerprints).
- **Optional Ask AI:** Sends the user's question + anonymized current readings snapshot over HTTPS to the Gemini API; question text is not stored on our servers (only usage/token counters per install).
- **Optional Email Health Reports (Off by default):** Double opt-in email address stored only when confirmed, delivered via Resend, with one-tap unsubscribe.
- **In-App Purchases:** Handled by Google Play Billing; purchase tokens verified server-side; payment card details are never seen or stored.
- **Encryption in transit:** Yes (HTTPS/TLS for all network calls).
- **Data deletion mechanism:** Yes, both in-app and via web URL (`https://darksiliconlabs.com/privacy.html` / app privacy policy `#delete-account`).

---

## 5. What's New Release Notes Template (≤ 500 chars)

```text
What's new in v{{VERSION}}:
• Improved Bluetooth coexistence so phones paired with car stereos stay quiet between drives.
• Faster, more reliable multi-ECU scanning across supported adapters.
• Updated Reading Check card showing basic, standard, and brand-specific signals.
• Security and stability improvements across Android and Web Bluetooth.

Questions or adapter feedback? Reach us at support@darksiliconlabs.com.
```

*(Character count with `v5.10.11`: ~424 / 500 characters.)*

---

## 6. 8-Screenshot Storyboard & Captions

Target resolution: **1080 × 1920 px** (9:16 portrait) for phone screenshots, dark theme, high-contrast callout header above device frame, no real VINs, plates, or personal names (use synthetic demo vehicle data).

| # | Screen to Capture | Top Caption (Short, Scannable) | Visual Highlights |
| :--- | :--- | :--- | :--- |
| **1** | Home / Vehicle Health Overview | **Understand your car in plain English** | Clean health summary card, active vehicle badge (e.g., *2021 Compact Hybrid*), clear status pills, zero clutter. |
| **2** | Trouble Code & Possible Causes | **Clear code explanations & typical costs** | Sample DTC card (e.g., `P0420` or `P0171`), plain-English summary, alphabetical **Possible Causes** list with cost ranges. |
| **3** | Automatic Drive Recording | **Hands-free drive recording** | Completed drive summary showing duration, distance, coolant/battery/fuel trim ranges, and automatic capture status. |
| **4** | Multi-ECU Deep Scan & Reading Check | **Go beyond generic engine codes** | Scan screen showing Engine, Transmission, Hybrid, and Climate modules + the 3-group **Reading Check** card (Basic / Standard / Brand). |
| **5** | Live Telemetry & Trends | **Track temperatures, fuel trims & battery** | Clean Chart.js multi-signal drive graph (coolant temp, 12V voltage, short/long fuel trims) with readable axes. |
| **6** | Recalls & Owner Complaints | **NHTSA recalls & owner complaints** | My Cars screen showing official NHTSA recall lookup + model-level owner complaint categories. |
| **7** | Scanner Speed & Compatibility | **Know how well your adapter performs** | "Your scanners" view showing adapter model name (e.g., *Vgate iCar Pro*), reply speed, and connection health—no MAC addresses. |
| **8** | Privacy Controls & Web Companion | **Privacy-first. Android + Web Bluetooth.** | Settings screen highlighting *No ads, no GPS, opt-in sharing, Delete my data* alongside a clean callout for the Chrome/Edge Web version. |

### Feature Graphic (1024 × 500 px)
- **Background:** Dark Slate / Obsidian (`#080c15` to `#0f172a` subtle gradient) matching `darksiliconlabs.com`.
- **Left:** **OBD Clinic** wordmark + Dark Silicon Labs badge + tagline *"Plain-English Car Diagnostics"*.
- **Right:** Tilted phone mockup showing the Health Overview screen with subtle cyan (`#38bdf8`) signal waveform accent.
- **Keep safe margins:** Leave 80px padding on all sides so Google Play's rounded corners and overlay play button never clip text.
