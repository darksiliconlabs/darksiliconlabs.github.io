# 07 — Tester Onboarding, 14-Day Play Retention & Video Social Captions

Ready-to-copy-paste operator assets that close the post-click Closed Beta funnel, keep testers active across Google Play's 14-day review window, and ship all three rendered promo videos cleanly across social platforms and Google Play.

Replace `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{FEEDBACK_URL}}` before posting live.

> **Core Guardrails (Enforced Across Every Asset Below):**
> - **Inbound contact:** Always use `support@darksiliconlabs.com` and `{{FEEDBACK_URL}}` for beta feedback, Android 6.0 APK requests, and Shop Accounts. **Never** list `reports@darksiliconlabs.com` as an inbound address (it is outbound-only for automated vehicle digests at Gate 4).
> - **Software posture:** Privacy-first, **closed-source** software (never claim open-source/FOSS). Strictly **read-only** standard OBD-II + UDS (`0x22`) queries and standard DTC clearing (never claim ECU coding, flashing, or bi-directional actuator resets).
> - **Hardware posture:** Standard **Bluetooth Classic and BLE** ELM327-compatible adapters only (e.g., Vgate iCar Pro BLE, OBDLink CX/MX+, standard ELM327). Never claim Wi-Fi adapters or locked proprietary dongles.
> - **Patent guardrail:** Always describe possible causes as **alphabetical with typical repair price ranges** plus official NHTSA recalls and owner complaints — never "most likely fix," "the right fix," or ranked/mileage-predicted repairs.
> - **Privacy & identity:** Zero personal names, zero personal email addresses, zero personal handles.

---

## 1. Google Group Pinned Welcome Post

Create this as the first topic inside the Google Group (`{{GOOGLE_GROUP_URL}}`) and **Pin** it to the top so every new member sees Step 2 and the 4 bounce-trap fixes immediately after clicking **Join group**.

### Subject
> START HERE: Step 2 to Install OBD Clinic on Google Play (+ Quick Setup & Feedback)

### Body (Copy-Paste)
> Welcome to the **OBD Clinic** Closed Beta — thank you for helping us complete Google Play's 14-day testing requirement!
>
> You have already completed **Step 1** (joining this Google Group). Here is how to finish installing and testing smoothly:
>
> ### Step 2: Opt In & Install on Google Play
> 1. Open the Play Store opt-in link: **{{PLAY_OPTIN_URL}}**
> 2. Tap **Become a tester**.
> 3. Tap **Download it on Google Play** to install OBD Clinic (Android 7.0+).
>
> ### Avoid the 4 Common Google Play Bounce Traps
> - **Use the EXACT SAME Google account:** Make sure you are signed into Google Play on your phone with the same Google account that joined this group. If you have multiple Google accounts on your device, switch to the matching one in Chrome and in the Play Store.
> - **Open in Chrome (not an in-app browser):** If you arrived from Reddit, Facebook, Nextdoor, or an email app, tap the `⋯` menu and choose **Open in Chrome** before opening the opt-in link.
> - **Seeing "Item not found" or "App not available"? Wait 2 minutes:** Google Play can take 1–2 minutes to sync new Google Group memberships. Wait ~2 minutes, refresh **{{PLAY_OPTIN_URL}}** in Chrome, and confirm the top-right account icon matches the account in this group.
> - **No OBD2 adapter handy right now? You can still help!** You do not need a car adapter to participate in the 14-day test. Open the app once after installing, tap through the tabs, **Settings → Privacy**, and the **About** popup (tap the top-left app icon), and open it briefly every few days. When unpaired, OBD Clinic runs **0 idle background Bluetooth scans** and keeps **0 open GATT handles** on Android 8+ (zero idle battery drain and no interference with earbuds, car stereos, or medical BLE devices).
>
> ### Want to Try It on a Laptop Right Now? (Zero Install)
> Have a Bluetooth Low Energy OBD2 adapter (like a Vgate iCar Pro BLE or OBDLink CX/MX+) or using an iPhone? Try our free **Chrome/Edge Web Bluetooth** companion on Windows, macOS, Linux, or Chromebook at:
> **https://darksiliconlabs.com/obd-clinic/**
>
> *(Note: Standard Bluetooth Classic and BLE ELM327-compatible adapters only — Wi-Fi adapters and locked proprietary dongles are not supported. OBD Clinic is strictly read-only diagnostics + standard code clearing; it never codes or flashes ECUs.)*
>
> ### How to Report Bugs, Adapter Results, or Requests
> - **Quick 6-question feedback form:** {{FEEDBACK_URL}}
> - **Email support (bugs, Android 6.0 signed APK requests, or high-volume Shop Accounts):** `support@darksiliconlabs.com`
>
> Thank you again for testing — we read every single report!
> — Dark Silicon Labs

---

## 2. 6-Question Beta Feedback Form Template

Ready to paste directly into **Google Forms** or a **GitHub Discussions / Issue template** wired to `{{FEEDBACK_URL}}`.

### Form Title
> OBD Clinic Beta Feedback & Adapter Report

### Form Description
> Thanks for testing **OBD Clinic** (by Dark Silicon Labs). This 60-second form helps us verify real-world vehicles, Bluetooth adapters, and screen layouts before our public Google Play release.
>
> **Privacy note:** Do not enter your full 17-character VIN or personal address. Only share an email in Question 6 if you want a direct follow-up from `support@darksiliconlabs.com`.

### Questions

| # | Question Text | Field Type | Required? | Options / Helper Text |
|---|---|---|---|---|
| **1** | **Vehicle Year, Make, and Model** | Short answer | Optional | *Helper:* Example: `2021 Toyota Camry Hybrid` or `2018 Subaru Outback 2.5`. Leave blank if you tested the UI without a car adapter. |
| **2** | **OBD2 Adapter Model (Bluetooth only)** | Multiple choice (with *Other*) | Required | • `Vgate iCar Pro BLE`<br>• `OBDLink CX / MX+ / LX`<br>• `Generic ELM327 Bluetooth (Classic or BLE)`<br>• `No adapter yet (UI / 14-day retention test only)`<br>• `Other Bluetooth adapter (specify)`<br>*Helper:* Standard Bluetooth Classic/BLE adapters only — Wi-Fi adapters and locked proprietary dongles (e.g., BlueDriver, Carly) are not supported. |
| **3** | **Android Version & Phone Model** | Short answer | Required | *Helper:* Example: `Pixel 8 — Android 15`, `Galaxy S21 — Android 14`, or `Desktop Chrome/Edge Web Bluetooth`. |
| **4** | **Did OBD Clinic connect & read codes/sensors cleanly?** | Multiple choice | Required | • `Yes — connected and read codes/sensors cleanly`<br>• `Connected, but missed some modules or readings`<br>• `Could not pair or connect to my Bluetooth adapter`<br>• `App crashed or froze`<br>• `Tested UI only (no adapter)` |
| **5** | **What confused you, didn't work, or could be better?** | Paragraph | Required | *Helper:* Mention which modules appeared in **Reading Check**, any confusing wording, layout/contrast issues, or your app version (tap the top-left app icon → **About**). |
| **6** | **Optional follow-up email** | Short answer | Optional | *Helper:* Leave blank to stay anonymous. Only provide an email if you want a reply from `support@darksiliconlabs.com` when your issue is fixed. |

### Post-Submission Confirmation Message
> Thank you for your report! We review every submission and fold adapter and UI fixes directly into the next Closed Beta build. If you left an email or need help directly, you can always reach us at `support@darksiliconlabs.com`.

### Compact Copy-Paste Markdown Version (for GitHub Discussions / Issues)
```markdown
**1. Vehicle Year / Make / Model (optional if no adapter):** 
**2. OBD2 Adapter Model (Bluetooth Classic/BLE only, or "No adapter"):** 
**3. Phone Model & Android Version (or Chrome/Edge Web Bluetooth):** 
**4. Did it connect & read codes/sensors cleanly?** [Yes / Partial / Could not connect / Crash / UI-only]
**5. What confused you or didn't work?** (Include app version from top-left About icon if reporting a bug)
**6. Optional follow-up email:** (Or email `support@darksiliconlabs.com` directly)
```

---

## 3. 14-Day Closed-Testing Retention Cadence (3 Short Google Group Posts)

> **Operator Note:** Google Play evaluates real tester engagement during the 14-day Closed Testing window — not just initial opt-in count. Post **at most 3 short, respectful updates** (Days 1, 5, and 11) so testers reopen the app naturally without feeling spammed or uninstalling.
>
> **Play Console Reminder:** Before uploading any bugfix build during Days 1–14, check **Play Console → Publishing overview** first so you do not cancel an in-progress review.

### Post 1 — Day 1: Welcome & Quick Check-In
- **When to post:** Day 1 (once the first wave of testers has joined the group).
- **Subject:** `Day 1 Check-In: Welcome to the OBD Clinic Beta!`

**Body:**
> Hi everyone — huge thank you to everyone who joined the **OBD Clinic** Closed Beta today!
>
> If you haven't finished installing yet, the pinned **START HERE** post at the top of the group has the 2-step link (**{{PLAY_OPTIN_URL}}**) and a quick fix if Google Play shows "Item not found" (make sure you're on the same Google account in Chrome and wait ~2 minutes after joining).
>
> **60-Second Day 1 Check:**
> 1. Open OBD Clinic once after installing.
> 2. Tap the top-left app icon to check the **About** popup and browse **Settings → Privacy**.
> 3. If you have a Bluetooth OBD2 adapter handy, run a quick parked scan and check the **Reading Check** screen.
>
> Reminder: if you don't pair an adapter, OBD Clinic runs **0 idle background Bluetooth scans** and has zero ads, so keeping it installed for the 14-day window won't touch your battery.
>
> Spot anything confusing or broken? Drop a quick note here: **{{FEEDBACK_URL}}** (or email `support@darksiliconlabs.com`).
>
> Thanks again!
> — Dark Silicon Labs

---

### Post 2 — Day 5: Quick 60-Second Check + What Changed
- **When to post:** Day 5–6 (mid-window engagement touch; customize the bracketed changelog bullets before sending).
- **Subject:** `Day 5 Update: Quick 60-Second Check + What We Fixed This Week`

**Body:**
> Hi beta testers — quick mid-week check-in (we're almost halfway through Google Play's 14-day window!).
>
> **What we learned & improved since Day 1:**
> - `[Replace with 1–2 real fixes or improvements shipped, e.g., tightened layout spacing on smaller screens / updated Reading Check module labels / improved ELM327 adapter reconnect handling]`
> - `[Optional: note any newly verified vehicle models or adapter reports]`
>
> **Quick 60-Second Ask:**
> If you have a minute today, please check Google Play for any pending OBD Clinic update, open the app briefly, and make sure everything looks clean on your screen. *(Opening the app once or twice during week 1 and week 2 helps Google Play confirm active testing.)*
>
> Have a quick bug report, adapter result, or UI suggestion?
> - 6-question form: **{{FEEDBACK_URL}}**
> - Direct support: `support@darksiliconlabs.com`
>
> Appreciate you sticking with us — next update will be on Day 11 for the final stretch!
> — Dark Silicon Labs

---

### Post 3 — Day 11: Final Stretch to Production + Thank-You
- **When to post:** Day 11–12 (keeps week-2 engagement strong and prevents premature Day 13–14 uninstalls).
- **Subject:** `Day 11: Final Stretch to Google Play Production — Thank You!`

**Body:**
> Hi everyone — we are in the final stretch of Google Play's 14-day Closed Testing window!
>
> Thank you sincerely for installing **OBD Clinic**, keeping it on your phone, and sharing real-world feedback on vehicles, Bluetooth adapters, and UI clarity.
>
> **Two tiny favors to get us cleanly across the finish line:**
> 1. **Open OBD Clinic once more** for 30–60 seconds sometime over the next couple of days (and install the latest update from Google Play if prompted).
> 2. **Keep it installed through Day 15+** so Google Play's 14-day counter clears with a safe buffer while we submit our Production access application.
>
> If you have any last feedback before we apply for Production, we'd love to hear it here: **{{FEEDBACK_URL}}** or `support@darksiliconlabs.com`.
>
> Once OBD Clinic graduates to public Google Play, you're welcome to stay in this group for optional early-access builds or leave anytime. Thank you again for helping an independent studio ship!
> — Dark Silicon Labs

---

## 4. Copy-Paste Video Captions, Hashtags & Pinned Comments

All three rendered videos live in `launch-kit/video/out/` (see [video/README.md](./video/README.md) to regenerate):
1. **Flagship v2 (`9:16` Vertical):** `out/obd-clinic-promo-v2-vertical-9x16.mp4` (`1080×1920`, `31.5s`)
2. **Flagship v2 (`16:9` Landscape):** `out/obd-clinic-promo-v2-landscape-16x9.mp4` (`1920×1080`, `31.5s`)
3. **Used-Car PPI (`9:16` Vertical):** `out/obd-clinic-used-car-ppi-vertical-9x16.mp4` (`1080×1920`, `20.5s`)

> **Universal Comment-Reply Macro ("Which adapter should I buy?"):**
> > Standard Bluetooth Classic or BLE ELM327-compatible adapters work great — everyday pick is **Vgate iCar Pro BLE** (~$30–$35 with auto-sleep), or **OBDLink CX / MX+** for fastest multi-ECU scans. Bluetooth only (Wi-Fi adapters and locked proprietary dongles aren't supported). Full details & free Chrome/Edge Web Bluetooth app: https://darksiliconlabs.com/obd-clinic/

---

### A. Video 1 — Flagship v2 (`9:16` Vertical — `obd-clinic-promo-v2-vertical-9x16.mp4`)

#### YouTube Shorts (`@darksiliconlabs` / `@obdclinic`)
- **Title (≤100 chars):** `Your Check Engine Light Only Tells You AFTER Something Breaks | OBD Clinic`
- **Description:**
  > Plug in a ~$25 Bluetooth OBD2 adapter once and let OBD Clinic record every drive automatically — plain-English code explanations, alphabetical possible causes with typical repair price ranges, NHTSA recalls, multi-ECU read-only scans, and 100% offline PDF Vehicle Health Reports.
  >
  > • No forced subscription on local core diagnostics
  > • No per-VIN fees — monitor every car in your driveway
  > • Zero ads, zero GPS tracking, never shared with insurance or data brokers
  > • Android 7+ Closed Beta + free zero-install Chrome/Edge Web Bluetooth app
  > • Standard Bluetooth Classic/BLE adapters only (no Wi-Fi; read-only diagnostics, no ECU coding)
  >
  > Try the free Web Bluetooth app or join the Android Beta:
  > https://darksiliconlabs.com/obd-clinic/
  >
  > #obd2 #checkenginelight #carrepair #diymechanic #androidapps #shorts
- **Pinned Comment:**
  > Try the free zero-install Chrome/Edge Web Bluetooth app or join the Android Closed Beta here: https://darksiliconlabs.com/obd-clinic/
  > Works with standard Bluetooth OBD2 adapters (like Vgate iCar Pro BLE or OBDLink CX/MX+; Bluetooth only, no Wi-Fi). Questions about your car or adapter? Drop them below!

#### TikTok (`@obdclinic` / `@darksiliconlabs`)
- **Caption:**
  > Your Check Engine Light only warns you AFTER something breaks. Plug in a ~$25 Bluetooth OBD2 adapter and let OBD Clinic record every drive automatically — plain-English explanations, alphabetical possible causes with typical repair ranges, NHTSA recalls, and offline PDF reports for every car in your driveway. Zero ads, zero GPS, no per-VIN fees, no forced subscription. Link in bio for the free Chrome/Edge Web app & Android Beta!
  >
  > #obd2 #checkenginelight #carmaintenance #diymechanic #cartok #androidapps
- **Pinned Comment:**
  > Link in bio → darksiliconlabs.com/obd-clinic (Android Beta + free Chrome/Edge Web Bluetooth app for laptops). Works with standard Bluetooth adapters like Vgate iCar Pro BLE or OBDLink — Bluetooth only, no Wi-Fi. Ask me which adapter fits your budget!

#### Instagram Reels (`@obdclinic` / `@darksiliconlabs`)
- **Caption:**
  > Your car is talking — are you listening?
  >
  > OBD Clinic connects to a standard ~$25–$35 Bluetooth OBD2 adapter to record drives automatically, run read-only multi-ECU scans (engine, transmission, hybrid/EV, climate, TPMS where supported), and translate trouble codes into plain English with alphabetical possible causes, typical repair price ranges, NHTSA recalls, and 100% offline PDF reports.
  >
  > • Every car in your driveway — no per-VIN fees
  > • No forced subscription on local core diagnostics
  > • Zero ads, zero GPS tracking, zero insurance or data-broker sharing
  > • Android Beta + free desktop Chrome/Edge Web Bluetooth app
  >
  > Link in bio → darksiliconlabs.com/obd-clinic
  >
  > #obd2 #checkenginelight #carmaintenance #carrepair #diymechanic #hybrids #android #darksiliconlabs
- **Pinned Comment:**
  > Try the free laptop Web Bluetooth version (Chrome/Edge) or join the Android Closed Beta via the link in bio (darksiliconlabs.com/obd-clinic). Bluetooth Classic/BLE adapters only (no Wi-Fi). Read-only diagnostics — never flashes or codes ECUs.

#### X (`@darksiliconlabs` / `@obdclinic`) — Pin as Studio Launch Post
- **Main Post (attach `obd-clinic-promo-v2-landscape-16x9.mp4` or `9x16`):**
  > Your Check Engine Light only tells you *after* something breaks.
  >
  > Meet **OBD Clinic** by Dark Silicon Labs:
  > • Automatic hands-free drive recording
  > • Read-only multi-ECU scans + offline PDF reports
  > • Plain-English causes & typical repair ranges + NHTSA recalls
  > • No per-VIN fees, no forced subscription, zero ads, zero GPS
  >
  > Android Beta + free Chrome/Edge Web Bluetooth app: https://darksiliconlabs.com/obd-clinic/
  >
  > #OBD2 #CarMaintenance #Android
- **Self-Reply Under Post:**
  > Quick specs for the technical crowd:
  > • Privacy-first, closed-source software (zero ad SDKs, zero external CDNs, zero insurance/data-broker sharing)
  > • Standard Bluetooth Classic/BLE adapters (Vgate iCar Pro BLE, OBDLink CX/MX+, ELM327 — no Wi-Fi)
  > • Strictly read-only standard OBD-II + UDS (`0x22`) queries + standard DTC clear (no ECU coding/flashing)
  > • Support & Shop Accounts: `support@darksiliconlabs.com`

---

### B. Video 2 — Flagship v2 (`16:9` Landscape — `obd-clinic-promo-v2-landscape-16x9.mp4`)

#### YouTube Standard Upload & Google Play Store Promo Video

> **Google Play Console Promo Video Settings (Check Every Box Before Linking):**
> 1. **Visibility:** `Public` or `Unlisted` (never `Private`).
> 2. **Monetization / Ads:** **OFF** (Play Store policy forbids monetized promo videos).
> 3. **Audience:** `No, it's not made for kids`.
> 4. **Age Restriction:** **None** (do not restrict to 18+).
> 5. **Allow Embedding:** **ON** (enabled).
> 6. **URL Format for Play Console:** Paste the standard watch URL (`https://www.youtube.com/watch?v=VIDEO_ID`) — never a `/shorts/` link or playlist URL.
> 7. **No Competitor Names/Logos:** Verified clean in `obd-clinic-promo-v2-landscape-16x9.mp4`.

- **Title:** `OBD Clinic — Plain-English OBD2 Car Diagnostics & Drive Recorder (Android + Web Bluetooth)`
- **Description:**
  > Understand your Check Engine Light in plain English with **OBD Clinic** by Dark Silicon Labs.
  >
  > Connect a standard Bluetooth Classic or BLE OBD2 adapter (such as Vgate iCar Pro BLE, OBDLink CX/MX+, or ELM327 — Bluetooth only, no Wi-Fi) to get:
  > • Automatic hands-free whole-drive recording with zero idle background Bluetooth scans on Android 8+
  > • Read-only multi-ECU scans across supported engine, transmission, hybrid/EV, climate, and TPMS modules (no ECU coding or flashing)
  > • Plain-English trouble code explanations, alphabetical possible causes with typical repair price ranges, and official NHTSA safety recalls & owner complaints
  > • 100% offline PDF Vehicle Health Reports and CSV/JSONL exports
  > • Multi-car tracking with no per-VIN fees and no forced subscription on local core diagnostics
  > • Privacy-first, closed-source design: zero ads, zero GPS tracking, zero insurance or data-broker sharing
  >
  > Try the free Chrome/Edge Web Bluetooth app or join the Android Closed Beta:
  > https://darksiliconlabs.com/obd-clinic/
  >
  > Support, Android 6.0 APK requests & Shop Accounts: support@darksiliconlabs.com
  > Privacy Policy: https://darksiliconlabs.com/obd-clinic/privacy.html
  >
  > #OBD2 #OBDClinic #CarDiagnostics #CheckEngineLight #DIYMechanic #AndroidApp #DarkSiliconLabs
- **YouTube Tags:** `obd2, obd2 scanner app, check engine light, car diagnostics android, web bluetooth obd2, elm327 android, vgate icar pro, obdlink, used car inspection, vehicle health report, dark silicon labs, obd clinic`
- **Pinned Comment:**
  > Try the free zero-install Chrome/Edge Web Bluetooth companion or join the Android 7+ Closed Beta here: https://darksiliconlabs.com/obd-clinic/
  > Have a question about Bluetooth adapter compatibility or module coverage on your vehicle? Leave a comment or email `support@darksiliconlabs.com`.

---

### C. Video 3 — Used-Car Pre-Purchase Check (`9:16` Vertical — `obd-clinic-used-car-ppi-vertical-9x16.mp4`)

#### YouTube Shorts (`@darksiliconlabs` / `@obdclinic`)
- **Title (≤100 chars):** `Before Buying a Used Car, Check If They Just Cleared the Codes`
- **Description:**
  > A clean dashboard doesn't always mean a clean car. Before you buy a used car, spend 5 minutes with a ~$25 Bluetooth OBD2 adapter to check:
  > 1. I/M Emissions Readiness monitors (spotting recently cleared lights)
  > 2. Pending (Mode 07) & Permanent (Mode 0A) trouble codes
  > 3. Non-engine modules (transmission, hybrid battery, climate, TPMS where supported — strictly read-only)
  > 4. Official NHTSA safety recalls & owner complaints
  > 5. Export a 100% offline PDF Vehicle Health Report right from the lot
  >
  > *(Always pair an OBD2 check with a physical mechanic lift inspection for brakes, rust, leaks, and suspension!)*
  >
  > No per-VIN fees, no forced subscription, zero ads, zero GPS. Works with standard Bluetooth OBD2 adapters (no Wi-Fi).
  > Free Chrome/Edge Web Bluetooth app & Android Beta: https://darksiliconlabs.com/obd-clinic/
  >
  > #usedcars #carbuyingtips #obd2 #prepurchaseinspection #carrepair #shorts
- **Pinned Comment:**
  > Free Chrome/Edge Web Bluetooth app (works on any laptop right on the lot) + Android Beta: https://darksiliconlabs.com/obd-clinic/
  > Reminder: an OBD2 scan catches cleared lights and hidden module codes, not rust or worn brakes — always get a mechanic lift inspection before finalizing a purchase!

#### TikTok (`@obdclinic` / `@darksiliconlabs`)
- **Caption:**
  > Before you buy a used car, check if the seller just cleared the Check Engine Light. A ~$25 Bluetooth OBD2 adapter + OBD Clinic checks I/M readiness monitors, Mode 0A permanent codes, non-engine modules, and NHTSA recalls — then exports a 100% offline PDF report right on the lot. No per-VIN fees, no ads, no forced subscription. Link in bio for the free laptop Web Bluetooth app & Android Beta! (Still get a mechanic lift inspection for rust/brakes/leaks.)
  >
  > #usedcars #carbuyingtips #usedcarbuying #obd2 #cartok #diymechanic
- **Pinned Comment:**
  > Link in bio → darksiliconlabs.com/obd-clinic (free Chrome/Edge Web app + Android Beta). Works with standard Bluetooth adapters like Vgate iCar Pro BLE (~$30) — Bluetooth only, no Wi-Fi. No per-VIN paywalls so you can inspect as many cars as you're comparing!

#### Instagram Reels (`@obdclinic` / `@darksiliconlabs`)
- **Caption:**
  > A dark dashboard doesn't prove a used car is problem-free.
  >
  > In 5 minutes on the lot with a standard ~$25–$35 Bluetooth OBD2 adapter, **OBD Clinic** checks:
  > • I/M Emissions Readiness monitors (helps spot recently cleared codes)
  > • Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) codes
  > • Supported non-engine modules (transmission, hybrid/EV, climate, TPMS — read-only)
  > • Official NHTSA safety recalls + alphabetical possible causes & typical repair price ranges
  > • 100% offline PDF Vehicle Health Report you can hand straight to your mechanic
  >
  > No per-VIN fees. Zero ads. Zero GPS. No forced subscription.
  > *(Always combine an OBD2 scan with a physical lift inspection!)*
  >
  > Link in bio → darksiliconlabs.com/obd-clinic
  >
  > #usedcars #usedcarbuying #carbuyingtips #obd2 #prepurchaseinspection #carmaintenance #darksiliconlabs
- **Pinned Comment:**
  > Try it free on a laptop (Chrome/Edge Web Bluetooth) or join the Android Closed Beta via the link in bio (darksiliconlabs.com/obd-clinic). Standard Bluetooth Classic/BLE adapters only — no Wi-Fi adapters.

#### X (`@darksiliconlabs` / `@obdclinic`)
- **Post (attach `obd-clinic-used-car-ppi-vertical-9x16.mp4`):**
  > Buying a used car? Check if the seller just cleared the Check Engine Light before you hand over cash.
  >
  > In 5 minutes with a ~$25 Bluetooth OBD2 adapter, **OBD Clinic** checks I/M readiness, Mode 0A permanent codes, non-engine modules & NHTSA recalls — and exports an offline PDF report with zero per-VIN fees.
  >
  > Free Chrome/Edge Web app & Android Beta: https://darksiliconlabs.com/obd-clinic/
  >
  > #UsedCars #OBD2 #CarBuyingTips
- **Self-Reply Under Post:**
  > Quick reminder: an OBD2 scan is a great 5-minute filter on the lot, not a replacement for putting the car on a mechanic's lift for rust, brakes, leaks, and suspension. Standard Bluetooth Classic/BLE adapters only (no Wi-Fi); strictly read-only diagnostics (no ECU coding).

---

## 5. Pre-Publish Guardrail Verification Checklist

Run this quick check before pasting any asset above into Google Groups, Google Forms, YouTube, TikTok, Instagram, or X:

- [ ] Replaced all `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{FEEDBACK_URL}}` placeholders with live URLs.
- [ ] Confirmed `support@darksiliconlabs.com` is the only email shown for beta feedback, Android 6.0 APK requests, and Shop Accounts (`reports@darksiliconlabs.com` is never listed as inbound).
- [ ] Confirmed zero personal names, zero personal email addresses, and zero personal GitHub handles appear anywhere in pasted copy.
- [ ] Confirmed patent-safe phrasing only (alphabetical possible causes + typical repair price ranges; zero "most likely fix" or "right fix" claims).
- [ ] Confirmed accurate product boundaries: privacy-first closed-source (never open-source), read-only + standard DTC clear (never ECU coding/flashing), Bluetooth Classic/BLE only (never Wi-Fi), and no forced subscription on local core diagnostics.
- [ ] Confirmed Google Play promo video (`obd-clinic-promo-v2-landscape-16x9.mp4`) is uploaded to YouTube as `Public` or `Unlisted` with **Ads OFF**, **Not made for kids**, **No age restriction**, and linked via `https://www.youtube.com/watch?v=...`.
