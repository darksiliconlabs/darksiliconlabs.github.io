# Persona 04 Audit — Privacy-First User, Android Power User & Closed-Beta Tester

**Target:** `darksiliconlabs.com` (`build.py`, `dist/index.html`, `dist/obd-clinic/index.html`, `dist/privacy.html`, `dist/terms.html`) & `launch-kit/` (`README.md`, `01`–`04`)  
**Perspective:** Skeptical privacy-minded user (`r/privacy`, Exodus Privacy / NetGuard / RethinkDNS crowd), Android power user (XDA Developers, `r/Android`, GrapheneOS/CalixOS-adjacent), and Play Closed Testing participant (`r/AndroidClosedTesting`, `r/TestersCommunity`).  
**Compliance:** Patent-guardrail clean, zero personal identifiers/family references/real VINs, and explicitly honest that OBD Clinic is **privacy-first closed-source** (never open-source).

---

## 1. Executive Summary — Top Findings

The current site and launch kit have unusually strong bones for a privacy-conscious audience: a zero-CDN static site with a strict `default-src 'self'` CSP, `referrer: no-referrer`, zero cookies, zero ad SDKs, and 11-character VIN truncation. **However, skeptical power users will immediately hit six credibility and conversion gaps:**

1. **The "Local-First" vs. "Account Required" Boundary Is Blurry:** `dist/obd-clinic/index.html` promises *"local-first privacy"* and *"reading your car, viewing trouble codes, and recording drives require no account,"* but never tells users what **does** require Google sign-in (server Health Checks, Trends, proprietary brand car files, multi-device sync, email reports) or that **linking a phone to an account makes its shared drives non-anonymous**. Power users hate discovering a Google Sign-In wall *after* installing.
2. **Privacy Policy Handoff Dead-End:** Clicking *"Read the full Privacy Policy →"* from `dist/obd-clinic/index.html` lands on `dist/privacy.html`—a short studio-wide boilerplate that says *"each app has its own privacy notice."* OBD Clinic's actual data breakdown (permissions, 11-char VIN truncation, subprocessors, in-app deletion) is missing from the website itself. *(Internal pre-launch hygiene note: before Gate 1, ensure the app's own `privacy.html` uses studio support/legal addresses and `darksiliconlabs.com` URLs rather than any personal contact or personal hosting URLs.)*
3. **Under-Explained Bluetooth Coexistence ("Shared Bluetooth Footprint"):** The site says *"keeping a light Bluetooth footprint around your other devices"*—far too vague for Android power users who have been burned by OBD2 apps draining battery or disrupting earbuds, smartwatches, and medical BLE devices (blood pressure monitors, CGMs). The real engineering facts (zero idle background scans on Android 8+, max 3 hardware filters for known adapters only, 30-minute car-stereo cue window, zero open GATT handles when idle) are a killer differentiator and are currently invisible.
4. **Drive Retention & Storage Behavior Is Unexplained:** Calling it a *"Permanent Vehicle Record"* without explaining storage rules triggers two opposite fears: *"Will it fill up my phone?"* and *"Will my offline drives get purged after 30 days?"* State the exact rule: **unsynced local recordings stay on your phone permanently; synced drives only trim locally after 30 days** (with smart row thinning on long drives and local export from drive #1).
5. **Web Bluetooth Is Under-Sold as a Zero-Install Trust Wedge:** Burying Chrome/Edge Web Bluetooth as a secondary button misses the best conversion tool for skeptics. Anyone with a laptop and a BLE adapter can test OBD Clinic in 60 seconds inside Chrome/Edge's native browser sandbox—with DevTools Network tab open—before touching a Google Group or installing an Android beta.
6. **Play Closed Testing Funnel Has 4 Predictable Bounce Traps:** Account mismatch between browser and Play Store, forgetting to click **Join group** before opening the Play link, zero guidance on what *adapter-less* testers should tap inside the app to register meaningful 14-day engagement, and unaddressed battery/Bluetooth anxiety that causes early uninstalls.
7. **Closed-Source vs. Open-Source Ambiguity:** Linking to `https://github.com/darksiliconlabs` next to "Privacy-First" can make `r/privacy` / XDA users assume OBD Clinic is FOSS. State explicitly that **OBD Clinic is privacy-first, closed-source software** (and explain what users *can* independently verify). Never post to `r/fossdroid`.

---

## 2. Detailed Audit by Area

### A. Trust, Transparency & Permissions Audit

| Topic | Current State (`dist/obd-clinic/index.html` & `dist/privacy.html`) | What Skeptical Users Ask | Concrete Fix |
| :--- | :--- | :--- | :--- |
| **Offline vs. Account** | Says core reading/recording needs no account; never lists what *does* need Google sign-in. | *"Is this bait-and-switch where health checks force a Google login?"* | Add the **Offline vs. Internet vs. Optional Account** breakdown table directly on `/obd-clinic/` and in the XDA/Reddit posts. |
| **Account Anonymity Trade-Off** | Not mentioned on the site. | *"If I sign in with Google, are my drives still anonymous?"* | Explicitly state: anonymous sharing uses a random install UUID only; once you sign in with Google and link a device, synced drives are tied to your account so they appear across your devices. |
| **Permissions** | Only explains Android 8–11 Location in one FAQ. Doesn't mention `BLUETOOTH_SCAN` / `BLUETOOTH_CONNECT`, `POST_NOTIFICATIONS`, or `neverForLocation`. | *"Why does a car scanner need Location and Notifications? Does it track me in the background?"* | Add the **Trust & Permissions at a Glance** table covering every permission, Android version scope, exact purpose, and what is never accessed. |
| **Shared Bluetooth Footprint** | One vague phrase: *"light Bluetooth footprint."* | *"Will this hijack my earbuds, smartwatch, or medical BLE monitor—or burn 10% battery overnight?"* | Publish concrete behavior: zero idle timer scans on Android 8+, scans only for previously recorded adapters (≤ 3 filters), 30-minute car-stereo trigger window, never opens BLE GATT to Classic-only devices, 0 open GATT handles when idle. |
| **Drive Retention & Storage** | Says *"Permanent Vehicle Record"* and *"local by default."* | *"Does it auto-delete my local drives? Will a 4-hour trip eat gigabytes?"* | State plainly: unsynced local recordings stay on your phone **permanently**; only already-synced drives trim locally after **30 days**. Long drives use smart row thinning (full detail for 30 min + around changes, 15s intervals while steady). Full data export works from drive #1. |
| **Verifiable Privacy Claims** | Good CSP on site (`default-src 'self'`), but never highlighted as verifiable. | *"Every app says 'privacy-first.' Prove it."* | Invite verification: zero external CDNs/fonts inside the app UI, zero ad SDKs (check via Exodus Privacy / App Manager), zero outbound traffic during offline scans (verify with NetGuard/RethinkDNS or Chrome DevTools on Web Bluetooth). |
| **Closed-Source Honesty** | Not stated; GitHub org link could imply FOSS. | *"Where's the source code? Why is there a GitHub link?"* | Add a crisp **Closed-Source Transparency** callout: OBD Clinic is proprietary/closed-source (diagnostic rules and custom vehicle layouts are studio IP), with zero ads, zero trackers, and verifiable network/permission hygiene. |
| **Privacy Policy Depth** | `/obd-clinic/` links to generic `/privacy.html`. | *"Where is OBD Clinic's actual subprocessor list and data deletion flow?"* | Either add an OBD Clinic summary section + direct link to OBD Clinic's app-specific privacy notice on `/obd-clinic/`, or host the full OBD Clinic privacy notice at `/obd-clinic/privacy.html` (with studio contact emails, zero personal identifiers). |

### B. Web Bluetooth Desktop Angle Audit

**Current gap:** On `dist/obd-clinic/index.html`, Web Bluetooth is treated as a minor bonus (*"Connect directly from Chrome or Edge..."*). In `03-reddit-and-forum-posts.md`, Wave 1 posts don't mention it at all, and Wave 2 mentions it in passing.

**Why power users & skeptics care:**
- **Zero-install evaluation:** Try OBD Clinic in 60 seconds on Windows, macOS, Linux, or Chromebook before joining any Google Group or installing a closed-beta APK.
- **Browser-sandboxed & inspectable:** Runs in Chrome/Edge's Web Bluetooth permission picker (you explicitly choose one BLE device per session—the browser never grants ambient background scanning). Power users can open DevTools → Network to inspect every single request.
- **Honest scope (prevents disappointment):**
  - Requires a **BLE** OBD-II adapter (e.g., Vgate iCar Pro BLE, OBDLink CX); Bluetooth Classic-only dongles are not supported by browser Web Bluetooth.
  - Requires **Chrome or Edge** on desktop/Chromebook (Firefox and iOS Safari do not implement Web Bluetooth).
  - Supports live gauges, trouble codes, parked multi-ECU Fast Sweep, and browser-local drive storage. Hands-free background drive recording is Android-only.

### C. Play Closed Testing Funnel Audit (`r/AndroidClosedTesting`, `r/TestersCommunity`, XDA)

**Why testers bounce before opting in or uninstall before Day 14:**

| Friction Point | What Happens Today | Concrete Fix |
| :--- | :--- | :--- |
| **1. Google Account Mismatch** | Tester joins Google Group in Chrome (Account A), taps Play link which opens Play Store signed into Account B → *"App not available"* → immediate bounce. | Add a bold **1-line account-match callout** above Step 1 & Step 2 on `/obd-clinic/` and in every Wave 1 post. |
| **2. "Opened Group, Didn't Click Join"** | User views the Google Group page without tapping **Join group**, then clicks Step 2 and gets a 404/unavailable error. | Spell out: *"Tap **Join group** (wait ~10 seconds), then open Step 2 using the **same** Google account."* |
| **3. Adapter-Less Tester Confusion** | Wave 1 posts say *"open it occasionally"* but give no 60-second test script. Testers open it for 2 seconds and close it—risking Google Play's engagement review. | Give a concrete **60-Second No-Adapter Test Checklist** (open app, check UI/dark mode on your screen size, open Settings → Privacy & About, check no unexpected Bluetooth/battery activity, open once every few days during the 14-day window). |
| **4. 14-Day Uninstall Anxiety** | Testers uninstall car/Bluetooth apps early because they fear background battery drain or Bluetooth interference. | Explicitly reassure Wave 1 testers: **when not paired to an OBD2 adapter, OBD Clinic runs 0 background BLE scans and uses ~0% background battery.** |
| **5. Unstructured Feedback** | Site asks loosely for *"vehicle year/make/model and adapter."* Testers don't know what details help reproduce bugs. | Provide a copy-paste **5-line Bug / Adapter Report template** (Phone + Android version, App version from top-left About icon, Adapter model, Vehicle Y/M/M, Expected vs. Actual). |
| **6. Dual Opt-In Links (Web vs. Android)** | On Reddit mobile, Play web opt-in links sometimes open in an in-app WebView signed out of Google. | Remind testers: *"If the Play link opens inside Reddit's built-in browser, tap the 3-dot menu → **Open in Chrome** (or use the Android Play Store link) so you're signed into your Play account."* |

---

## 3. Ready-to-Use Copy Upgrades

### Upgrade 1: "Trust & Permissions at a Glance" Table (For `darksiliconlabs.com/obd-clinic/` & XDA)

```markdown
### Trust & Permissions at a Glance

OBD Clinic is **privacy-first, closed-source** software. We keep our diagnostic rules and brand signal layouts proprietary, while keeping our permissions, network calls, and data handling strictly minimal and verifiable.

| Permission / Surface | Where Used | Why It's Needed | What We Never Do |
| :--- | :--- | :--- | :--- |
| **Bluetooth / Nearby Devices** (`BLUETOOTH_SCAN`, `BLUETOOTH_CONNECT`) | Android 12+ | Discover and talk to your paired Bluetooth OBD-II adapter (`neverForLocation` flag set). | Never runs idle timer scans; never hijacks earbuds, smartwatches, or medical BLE devices; keeps **0 open GATT handles** and **0 active scans** when idle. |
| **Location** (`ACCESS_FINE_LOCATION`) | Android 8–11 only | Required by older Android OS versions solely to scan for BLE devices. | **Zero GPS collection.** Coordinates are never read, stored, or transmitted. |
| **Notifications** (`POST_NOTIFICATIONS`) | Android 13+ (optional) | Show active drive-recording status, critical fault alerts, and end-of-drive summaries. | Never sends marketing, promo, or re-engagement spam. |
| **Internet** | Only when you use online features | Optional NHTSA recall/complaint lookup, car signal file download, opt-in Health Checks, Ask AI, or account sync. | Zero ad SDKs, zero analytics trackers, zero external CDN/font requests inside the app UI. |
| **Local Storage** | On-device | Saves your drives, trouble codes, and cached car signal files locally. | **Unsynced drives stay on your phone permanently** (never auto-deleted). Only already-synced drives trim locally after 30 days. Export your data from drive #1. |
```

---

### Upgrade 2: "Offline vs. Internet vs. Optional Account" Breakdown (For `darksiliconlabs.com/obd-clinic/`)

```markdown
### What Works 100% Offline vs. Optional Online Features

You do **not** need an account, a subscription, or an internet connection to scan your car or record drives.

| Mode | Account Needed? | What Works | Data Leaving Your Device |
| :--- | :--- | :--- | :--- |
| **100% Offline (Default)** | **No** | Live OBD-II readings, read & clear standard trouble codes, hands-free whole-drive recording, permanent local drive history, data export, and critical on-device safety warnings (overheating, voltage, insulation, tire alerts). Cached car files continue working offline after first fetch. | **Nothing.** Zero outbound traffic. |
| **Online Lookups (No Account)** | **No** | Official NHTSA recalls & owner complaints, NHTSA VIN spec decode, public OBDb signal set fetch, and optional *Ask AI* (only when you tap it). | Year/make/model + at most the **first 8–11 characters of the VIN** (never the unique 6-digit serial number). Ask AI sends only your typed question + anonymized current readings; question text is not stored. |
| **Optional Google Sign-In** | **Yes (Google)** | Server-computed plain-English **Health Checks** & **Trends** (up to 3 cars/day; shop accounts available on request), proprietary multi-ECU brand layouts (cached encrypted on-device, wiped on sign-out), phone ↔ desktop Web Bluetooth sync, and optional double opt-in email health reports. | Name & email from Google only. **Important:** Once you link a phone to your account, its *shared* drives are linked to your account so they sync across your devices (they are no longer anonymous). You can delete your shared data or your entire account in one flow inside Settings. |
```

---

### Upgrade 3: "Shared Bluetooth Footprint & Drive Retention" Callout (For `darksiliconlabs.com/obd-clinic/`)

```markdown
### Built to Be a Good Bluetooth & Storage Citizen

- **Shared Bluetooth footprint:** Your phone's Bluetooth is shared with earbuds, smartwatches, car stereos, and sometimes medical BLE devices. On Android 8+, OBD Clinic never runs continuous timer-based background scans. It filters strictly to adapters this phone has actually recorded with (up to 3 filters), limits car-stereo-triggered wakeups to 30 minutes, never opens BLE connections to Classic-only devices, and holds **0 open GATT connections and 0 active scans** while idle.
- **Permanent local retention:** Every unsynced drive recording stays on your phone permanently—we never purge your local history behind your back. If you opt into cloud sync, already-synced local copies trim after 30 days to keep storage lean. Long drives use smart row thinning (full detail for the first 30 minutes and around changes, 15-second intervals while steady), and you can download/export your data from your very first drive.
- **Verify it yourself:** `darksiliconlabs.com` serves zero cookies, zero analytics, and a strict `default-src 'self'` CSP. Inside the app, all styles, fonts, and charts are bundled locally with zero third-party ad or tracking SDKs—feel free to inspect offline behavior with NetGuard, RethinkDNS, or Chrome DevTools (on the Web Bluetooth companion).
```

---

### Upgrade 4: Upgraded Web Bluetooth Hero / Section Block (For `darksiliconlabs.com/obd-clinic/`)

```markdown
### Try It in 60 Seconds — Zero Install (Desktop Web Bluetooth)

Want to see OBD Clinic in action before joining the Android Closed Beta? Open the free **Web Bluetooth** companion in **Google Chrome or Microsoft Edge** on Windows, macOS, Linux, or Chromebook.

- **Zero install, zero account required** for live readings, trouble codes, and parked multi-ECU Fast Sweeps.
- **Browser-sandboxed:** Chrome/Edge's native Bluetooth picker only grants access to the single BLE adapter you choose for that session—and you can watch every network call in DevTools.
- **What you need:** A Bluetooth Low Energy (**BLE**) OBD-II adapter (such as Vgate iCar Pro BLE or OBDLink CX) and Chrome or Edge on a computer. *(Bluetooth Classic-only dongles, Firefox, and iOS Safari are not supported by browser Web Bluetooth; hands-free background drive recording is Android-only.)*
```

---

### Upgrade 5: Improved Closed Beta Onboarding & Feedback Block (For `darksiliconlabs.com/obd-clinic/#closed-beta`)

```markdown
### Join the Android Closed Beta (2 Quick Steps)

> **Before you tap:** Make sure you use the **exact same Google account** for both Step 1 and Step 2. If you're opening this from the Reddit app's built-in browser, tap the menu → **Open in Chrome** first so Google Play recognizes your account.

1. **Step 1 — Join the Tester Google Group:** Open `{{GOOGLE_GROUP_URL}}`, confirm you're signed into your Play Store Google account, and tap **Join group** (wait ~10 seconds for access to sync).
2. **Step 2 — Opt In on Google Play:** Open `{{PLAY_OPTIN_URL}}` with that same account, tap **Become a tester**, and install OBD Clinic (Android 7.0+).  
   *On Android 6.0?* Email `support@darksiliconlabs.com` for the signed standalone APK.

#### Testing Without an OBD-II Adapter? (60-Second Checklist)
Even without a car adapter, you can help us pass Google Play's 14-day review:
1. Open OBD Clinic once after installing and browse the tabs, Settings, and the **About** popup (tap the top-left app icon).
2. Check that layouts, text, and dark/light readability look clean on your screen size.
3. Keep it installed for **14 days** and open it once every few days—when not paired to an adapter, OBD Clinic runs **0 background Bluetooth scans** and uses virtually zero battery.

#### How to Send Actionable Feedback (`{{FEEDBACK_URL}}`)
Copy and fill in whatever applies (no full VINs or personal info needed):
- **Phone & Android version:** e.g., Pixel 7 / Android 15
- **App version:** (tap top-left icon → About, e.g., `v5.10.11`)
- **OBD-II adapter (if used):** e.g., Vgate iCar Pro BLE / None
- **Vehicle (if used):** Year / Make / Model / Engine
- **What happened vs. what you expected:**
```

---

### Upgrade 6: Stronger Wave 1 & Power-User / Privacy-Adjacent Community Posts

#### A. Upgraded `r/AndroidClosedTesting` Post (Higher Opt-In + 14-Day Retention)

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
> - **No car adapter required to help:** Just install, open it once to browse the UI/Settings/About screen, and open it briefly every few days over the 14-day window. (If you *do* have an ELM327 / Vgate / OBDLink adapter, real car feedback is hugely appreciated!)
>
> **How to join (important: use the SAME Google account for both links; if you're in Reddit's in-app browser, open in Chrome first):**
> 1. Join the Google Group (make sure to tap **Join group**): {{GOOGLE_GROUP_URL}}
> 2. Opt in & install on Google Play: {{PLAY_OPTIN_URL}}
>
> **Feedback / bugs:** {{FEEDBACK_URL}}  
> **App overview & Web Bluetooth version:** https://darksiliconlabs.com/obd-clinic/
>
> **Test-for-test:** Reply with your Google Group + Play opt-in links (and a quick note/screenshot that you joined), and I'll install yours, open it regularly, and keep it for the full 14+ days too. Thanks!

---

#### B. New Post: `r/Android` (Weekend / App Showcase / Self-Promo Thread) — Power-User Angle

*Note: Check `r/Android`'s current self-promotion / Saturday App Appreciation rules before posting.*

**Title:**
> [Beta] OBD Clinic — Privacy-first, zero-ad OBD2 car diagnostics for Android (and Chrome/Edge Web Bluetooth) built to respect shared Bluetooth

**Body:**
> Hey r/Android,
>
> I've been building **OBD Clinic** as an independent project because most OBD2 apps either ship ad SDKs, demand a $60/yr subscription, or run aggressive background BLE scans that drain battery and clash with earbuds, car stereos, and medical BLE devices.
>
> **Full transparency up front:** OBD Clinic is **privacy-first closed-source** (not FOSS—our diagnostic rules and custom brand signal layouts are proprietary), with zero ads, zero third-party tracking SDKs, zero external CDN/font requests inside the app UI, and zero GPS collection.
>
> **What makes it different technically:**
> - **100% offline core (no account needed):** Live OBD-II readings, read/clear standard codes, hands-free whole-drive recording, permanent local storage for unsynced drives (synced drives only trim locally after 30 days), and local export from drive #1.
> - **Polite shared Bluetooth footprint:** Zero timer-based idle scanning on Android 8+, scans filtered strictly to adapters this phone has recorded with (≤ 3 filters), 30-min car-stereo cue window, never opens BLE GATT to Classic-only devices, and 0 open GATT handles while idle.
> - **Multi-ECU parked sweeps + scanner diagnostics:** Reads supported engine, transmission, hybrid, and climate modules (read-only), measures adapter latency/missed frames, and automatically works around common ELM327 clone `ATCRA` bugs.
> - **Plain-English health checks (opt-in):** Optional Google Sign-In unlocks server-computed plain-English health findings, trends, NHTSA recalls/owner complaints, and alphabetical possible causes with typical repair price ranges.
> - **Zero-install desktop tryout:** Before installing anything on your phone, you can test live reading and multi-ECU scans in Chrome/Edge over Web Bluetooth (with DevTools open if you want to inspect network calls).
>
> **Permissions (transparent):**
> - `BLUETOOTH_SCAN` / `BLUETOOTH_CONNECT` (Android 12+, `neverForLocation`)
> - `ACCESS_FINE_LOCATION` (Android 8–11 only, OS requirement for BLE scan—zero GPS read/stored)
> - `POST_NOTIFICATIONS` (drive-recording status & fault alerts)
>
> **Try Web Bluetooth (no install) or join the Android 7+ Closed Beta:**  
> https://darksiliconlabs.com/obd-clinic/  
> *(Direct beta: 1. Join Google Group {{GOOGLE_GROUP_URL}} → 2. Play opt-in {{PLAY_OPTIN_URL}} using the same Google account. Signed Android 6.0 APK also available on request.)*
>
> Feedback / adapter reports: {{FEEDBACK_URL}} — happy to answer any technical or privacy questions!

---

#### C. Privacy-Community Positioning (`r/privacy` / `r/degoogle`-Adjacent — **NOT `r/fossdroid`**)

**Channel Guardrail (CRITICAL):**
- **DO NOT post to `r/fossdroid`** or F-Droid forums. Those communities strictly require OSI-approved open-source licenses; posting a closed-source app there will be removed and will trigger deserved backlash.
- **Where this positioning fits:** `r/privacy` (only in allowed discussion/tool-recommendation threads or if mod-approved—never drive-by promo), `r/privacytoolsIO`-adjacent discussions, privacy-focused threads on XDA, Hacker News *"Show HN"* (when ready for public launch), and comment replies whenever someone asks *"Is there a non-creepy OBD2 app?"*

**Ready-to-Use Comment / Positioning Blurb (Honest Closed-Source, Privacy-First):**
> Full disclosure: I'm the developer, and **OBD Clinic** is **closed-source** (not FOSS—our vehicle diagnostic rules and custom brand layouts are proprietary), so skip it if you strictly require open-source.
>
> If you're looking for a **privacy-first** OBD2 app without ad SDKs, GPS tracking, or forced accounts:
> - **Offline by default, zero account:** Live readings, trouble codes, hands-free drive recording, and permanent local storage of unsynced drives work with zero internet (verifiable with NetGuard/RethinkDNS—all UI assets/fonts/charts are bundled inside the APK with zero external CDNs).
> - **Zero GPS, minimal VIN handling:** Android 8–11 only asks for Location because the OS requires it for BLE scanning; GPS is never accessed. Optional online lookups (NHTSA recalls, car signal files) truncate VINs to at most the first 8–11 characters—never the unique 6-digit vehicle serial number.
> - **Clear opt-in boundary:** Server health checks, multi-device sync, and email reports require an optional Google Sign-In (and we state plainly that once a phone is linked to an account, its shared drives are tied to that account rather than anonymous). Full in-app data/account deletion is built in.
> - **Zero-install test:** You can also test it on a laptop in Chrome/Edge over Web Bluetooth before installing anything on your phone: https://darksiliconlabs.com/obd-clinic/

---

## 4. Quick Pre-Launch Checklist (Privacy & Power-User Lens)

- [ ] Add **Trust & Permissions at a Glance** + **Offline vs. Optional Account** tables to `build.py` (`build_obd_clinic`) so `/obd-clinic/` answers skeptical questions without bouncing users to generic `/privacy.html`.
- [ ] Add an explicit **"Privacy-first, closed-source"** note on `/obd-clinic/` near the GitHub link so nobody mistakes the studio GitHub org for a FOSS app repo.
- [ ] Host or mirror OBD Clinic's full, studio-branded privacy notice on `darksiliconlabs.com` (zero personal emails or personal `github.io` URLs) and point `/obd-clinic/`'s "Read the full Privacy Policy" link directly to it.
- [ ] Add the **same-Google-account + Open in Chrome** warning and **60-second no-adapter tester checklist** to `/obd-clinic/#closed-beta` and Wave 1 Reddit drafts.
- [ ] Elevate **Web Bluetooth (Chrome/Edge, zero install)** in both the `/obd-clinic/` page and Wave 1/Wave 2 posts as the fastest way for skeptics to evaluate the app.
