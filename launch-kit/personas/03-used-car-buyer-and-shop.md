# Persona Review 03 — Used-Car Buyer, Multi-Car Household & Independent Shop / Mobile Mechanic

**Reviewer Role:** Commercial & Practical Use-Case Audit (`persona-buyer`)  
**Target Repo:** `darksiliconlabs/darksiliconlabs.github.io` (branch `gemini/obd-clinic-launch-site`)  
**Files Audited:** `config.darksiliconlabs.json`, `build.py`, `dist/index.html`, `dist/obd-clinic/index.html`, and `launch-kit/README.md`, `01-brand-and-handles.md`, `02-play-store-listing.md`, `03-reddit-and-forum-posts.md`, `04-launch-sequence.md`.

---

## 1. Executive Audit: High-Value Hooks Currently Missing

The current site and launch kit position OBD Clinic well for a single daily-driver owner, but **three high-intent, commercially valuable audiences are almost completely invisible**—even though OBD Clinic already has the underlying features they actively search for.

| Segment | Current Coverage Across Site & Launch Kit | Concrete Gap / Missed Opportunity |
| :--- | :--- | :--- |
| **Used-Car Buyer / Pre-Purchase Inspection (PPI)** | **0% mentioned** on `darksiliconlabs.com/obd-clinic/`, Play Store listing, or Reddit drafts. | OBD Clinic already reads **Mode 03 (Stored), Mode 07 (Pending), and Mode 0A (Permanent) codes**, **I/M Emissions Readiness monitors**, **Mode 06 misfire data**, **multi-ECU modules**, and generates a **100% offline, printable/exportable PDF Vehicle Health Report**. Buyers on a dealer lot or private sale desperately want to catch a seller who cleared the Check Engine Light 10 minutes before the test drive—and want a clean PDF to negotiate or hand to a mechanic. |
| **Multi-Car Household (2–4 Vehicles)** | **Barely hinted** (*"for every vehicle you track"* in one card on `dist/obd-clinic/index.html`). | Many competing OBD2 apps lock extra vehicles behind **per-VIN or per-brand paywalls**. Families with 2–4 cars want one ad-free app with **no per-VIN paywall**, one-tap vehicle switching, a permanent per-car health + NHTSA recall history, multi-device sync across family phones/laptops, and optional monthly email digests across household cars (activating at public launch / Gate 4). |
| **Independent Small Shop / Mobile Mechanic** | **0% mentioned** on `darksiliconlabs.com/obd-clinic/`, Play Store listing, or Reddit drafts (only a brief mention in Play Data Safety notes). | Mobile mechanics and small shops need to know three things immediately: (1) **core scanning, live data, and codes work 100% offline with no account** (vital in parking garages and customer driveways), (2) **standard signed-in accounts cover up to 3 different cars/day** for server health checks and brand-specific car files, and (3) **shop accounts with higher daily car limits** are available on request via `support@darksiliconlabs.com`. Also completely unmentioned: **offline PDF reports** and **CSV/JSONL log exports** for customer handoff or deeper review on a shop laptop via Web Bluetooth. |
| **Launch Kit & Community Channels** | Wave 2 targets `r/obd2`, `r/Cartalk`, `r/AndroidAuto`, `r/hybrids`, make subs, and XDA. | Missing some of the highest-intent automotive communities on Reddit and the web: `r/whatcarshouldibuy`, `r/usedcars`, `r/MechanicAdvice` (mod-approved), and mobile-mechanic / independent-shop forums. |

---

## 2. Segment 1: Used-Car Buyer / Pre-Purchase Inspection (PPI)

### Buyer Psychology & Job-to-Be-Done
- **Core fear:** Buying a used car whose seller cleared a Check Engine Light right before the meeting, or missing a hidden transmission/hybrid/climate fault that doesn't illuminate the dash light.
- **Environment:** Standing in a private seller's driveway or a dealer lot, often with poor cell reception and 5–10 minutes during a test drive.
- **What wins them over:** Clear, honest proof—checking I/M readiness monitors and Mode 0A permanent codes, scanning beyond generic engine codes, and saving an **offline PDF Vehicle Health Report** right on the spot before signing anything.
- **Honesty rule:** Explicitly state that an OBD2 scan **complements—and never replaces—a physical lift inspection** for brakes, frame rust, suspension, and leaks. Buyers and mechanics both respect that candor.

### Ready-to-Use Website Copy Block (`dist/obd-clinic/index.html`)

#### "Who This Is For" Card — Used-Car Buyers
> ### Buying a Used Car? Check Before You Sign.
> Plug a pocket Bluetooth OBD2 adapter into the car on the lot or during a test drive. OBD Clinic checks **Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) trouble codes**, inspects **emissions (I/M) readiness monitors** to help spot recently cleared lights, scans supported non-engine modules (transmission, hybrid, climate), and pulls **NHTSA recalls and owner complaints**. Generate a **100% offline, printable PDF Vehicle Health Report** right from your phone or laptop before you make an offer.

#### Optional PPI Quick-Check Callout (for `obd-clinic/index.html`)
> **5-Minute Used-Car Scan Checklist**
> 1. **Check Emissions (I/M) Readiness:** Multiple incomplete monitors can indicate the trouble codes were recently cleared or the battery was disconnected.
> 2. **Look for Pending & Permanent Codes:** Mode 07 (pending) and Mode 0A (permanent) codes can reveal issues even when the Check Engine Light is currently off.
> 3. **Run a Parked Multi-ECU Sweep:** Check supported transmission, hybrid/EV battery, and climate modules—not just generic engine codes.
> 4. **Save an Offline PDF Report:** Export a clean Vehicle Health Report to review later, compare cars, or share with your mechanic alongside a physical pre-purchase inspection.

### Ready-to-Use FAQs (Used-Car Buyer)

**Q: Can OBD Clinic tell if a seller recently cleared the Check Engine Light?**
> OBD Clinic checks **emissions (I/M) readiness monitors** alongside **Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) trouble codes**. If multiple readiness monitors show incomplete—or a permanent code is still present while the dash light is off—that is a strong clue the codes were cleared recently and the car hasn't finished its self-tests yet.

**Q: Can I export a report to show a seller or my mechanic—even with no cell signal on a lot?**
> Yes. OBD Clinic builds a **multi-page PDF Vehicle Health Report 100% offline** directly on your phone or in the Chrome/Edge Web Bluetooth app, plus raw **CSV and JSONL** drive-log exports. You can save, print, or share the PDF right from the lot.

**Q: Does an OBD Clinic scan replace a mechanic's pre-purchase inspection?**
> No. An OBD2 scan shows what the vehicle's computers report—codes, readiness monitors, temperatures, fuel trims, and supported module data—but it cannot see worn brakes, frame rust, suspension play, or fluid leaks. Use OBD Clinic to screen cars quickly on the lot, then have a qualified mechanic put your top choice on a lift.

---

## 3. Segment 2: Multi-Car Household (2–4 Vehicles)

### Household Psychology & Job-to-Be-Done
- **Core frustration:** Many diagnostic apps charge per vehicle (VIN lock) or per manufacturer add-on. A household with a commuter sedan, a family SUV/hybrid, and a teenager's older car shouldn't pay three separate subscriptions just to keep an eye on basic health.
- **What wins them over:** One calm, ad-free app that remembers every family car separately, lets you switch cars in one tap, keeps a permanent per-vehicle record of drives, codes, and NHTSA recalls, syncs across family phones/laptops if you opt in to an account, and sends an optional monthly summary email once email reports are live.

### Ready-to-Use Website Copy Block (`dist/obd-clinic/index.html`)

#### "Who This Is For" Card — Multi-Car Households
> ### One App for the Whole Driveway
> Track 2, 3, or 4 family vehicles in one place with **no per-VIN paywalls**. Switch between vehicles in one tap, keep a separate **permanent health record** (drives, trouble codes, NHTSA recalls, and owner complaints) for each car, and link multiple phones or a home laptop with an optional Google account. Want a hands-off summary? Opt in to **automated monthly email health digests** *(launching with public release)* to stay ahead of issues across every household car.

### Ready-to-Use FAQs (Multi-Car Household)

**Q: Can I track multiple family cars without paying per VIN?**
> Yes. OBD Clinic has **no per-VIN paywalls**. You can switch between vehicles in one tap, and each car keeps its own permanent history of drives, trouble codes, NHTSA recalls, and owner-complaint summaries. Standard signed-in accounts cover up to 3 different cars per day for server health checks and brand-specific car files—plenty for a typical household.

**Q: Can two people in the same household view our family cars across different phones or a laptop?**
> Yes. Core scanning works locally with no account, and if you want shared visibility, you can optionally sign in with Google to link multiple Android phones and the Chrome/Edge Web Bluetooth companion so your family's vehicles and synced drives stay in one place.

**Q: How do monthly email summaries work for multiple vehicles?**
> Optional automated email reports (monthly digests, 5,000-mile reports, and post-drive fault alerts from `reports@darksiliconlabs.com`) are strictly double opt-in and off by default, with one-tap unsubscribe. *(Note: Email report delivery activates at public Google Play release.)*

---

## 4. Segment 3: Independent Small Shop & Mobile Mechanic

### Shop & Mobile Mechanic Psychology & Job-to-Be-Done
- **Core need:** A fast, no-nonsense secondary/mobile tool that boots instantly in a customer's driveway or shop bay with **no forced login and no internet required** for basic code pulls and live data, runs nicely on a shop laptop via Web Bluetooth, produces a clean **offline PDF report** to hand a customer, and is upfront about daily vehicle limits so a mechanic never gets blindsided mid-day.
- **What wins them over:** Respect for their trade. Never claiming "an app replaces a mechanic," never pushing gimmick "single #1 fix" rankings (which mechanics hate because they mislead customers), and offering a transparent **Shop Account** path via email instead of a bloated enterprise sales funnel.

### Ready-to-Use Website Copy Block (`dist/obd-clinic/index.html`)

#### "Who This Is For" Card — Independent Shops & Mobile Mechanics
> ### Built to Respect the Bay & the Driveway
> Need a quick, reliable Bluetooth scanner on a mobile call or in a service bay? **Core OBD2 scanning, live readings, trouble codes, and offline PDF report generation work with no account and no internet.** Signed-in standard accounts include server health checks and brand-specific car files for up to **3 different cars per day**—and **Shop Accounts with higher daily car limits** are available on request by emailing `support@darksiliconlabs.com`.

#### Clear Account & Daily-Limit Breakdown Table (for `obd-clinic/index.html`)

| Usage Tier | Account Needed? | What's Included | Daily Vehicle Limit |
| :--- | :--- | :--- | :--- |
| **Offline / Local Core** | None | Live OBD2 readings, Stored/Pending/Permanent codes, I/M readiness, local drive recording, offline PDF health reports, CSV/JSONL export, public OBDb signals. | **Unlimited** (local on-device) |
| **Standard Account** | Optional Google Sign-In | Everything above + server-side plain-English Health Checks, brand-specific Car Files (cached encrypted for offline reuse), and multi-device phone/Web sync. | **Up to 3 different cars / day** |
| **Shop Account** | Request via `support@darksiliconlabs.com` | Same privacy-first workflow with **higher daily vehicle limits** for independent shops and mobile mechanics. | **Higher daily limits** (on request) |

### Ready-to-Use FAQs (Independent Shop / Mobile Mechanic)

**Q: Can I use OBD Clinic offline in a customer's driveway or a shop bay with no Wi-Fi?**
> Yes. Reading live OBD2 sensors, pulling and clearing standard trouble codes, checking I/M readiness, recording drives, and generating **PDF Vehicle Health Reports** or **CSV/JSONL exports** all work locally with **no account and no internet connection**. Once a signed-in device fetches a vehicle's brand-specific car file, it stays cached encrypted on the device for offline reuse.

**Q: I scan more than 3 customer cars a day—is there a Shop Account?**
> Yes. Local/offline code and sensor scanning has no daily car cap. Server-side Health Checks and brand-specific Car Files cover up to **3 different cars per day** on a standard account. Independent shops and mobile mechanics who need higher daily limits can request a **Shop Account** anytime by emailing `support@darksiliconlabs.com` with their shop name.

**Q: Does OBD Clinic tell customers which exact part to buy?**
> No—and that's intentional. No scan tool can guarantee a single fix from a code alone without hands-on diagnosis. OBD Clinic explains codes and sensor behavior in plain English and lists possible causes **alphabetically** with typical repair price ranges, alongside NHTSA recalls and owner complaints, so customers arrive informed without being misled by fake "99% likely fix" rankings.

---

## 5. Play Store Listing & Screenshot Storyboard Upgrades (`02-play-store-listing.md`)

### Recommended Insertion into Play Store Full Description
Add these two concise blocks into Section 3 of `launch-kit/02-play-store-listing.md` (fits cleanly within the 4,000-character limit; current draft is ~2,650 chars, leaving ~1,350 chars of headroom):

```text
PRE-PURCHASE CHECKS & OFFLINE PDF REPORTS
• Buying a used car? Check Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) trouble codes plus emissions (I/M) readiness monitors to help spot recently cleared lights.
• Generate a printable, 100% offline PDF Vehicle Health Report—or export CSV/JSONL drive logs—right from your phone or laptop.

MULTI-CAR HOUSEHOLDS & SHOP USE
• Track multiple family vehicles in one app with no per-VIN paywalls and one-tap vehicle switching.
• Core scanning, trouble codes, and offline PDF reports require no account. Standard signed-in accounts cover up to 3 different cars/day for server health checks and brand-specific car files; higher-limit Shop Accounts for independent shops and mobile mechanics are available on request at support@darksiliconlabs.com.
```

### Recommended Play Store Screenshot Storyboard Upgrades
In `02-play-store-listing.md` Section 6 (8-screenshot storyboard), upgrade two slots to capture these high-converting commercial use cases without adding extra screenshots:
- **Upgrade Slot #2 (Trouble Code & Possible Causes)** or **Slot #4 (Multi-ECU Deep Scan)**: Add a visible callout for **Stored / Pending / Permanent codes + I/M Readiness** (*"Check codes, readiness & hidden modules"*).
- **Upgrade Slot #6 (Recalls & Owner Complaints)** to show the **Multi-Car Garage switcher** at the top (*"Track all your family cars—no per-VIN paywalls"*).
- **Upgrade Slot #5 or add an alternate Slot #7/8 visual inset** showing a clean **Offline PDF Vehicle Health Report** preview (*"Export printable PDF health reports offline"*).

---

## 6. Targeted Community Post Drafts (Wave 2 / Wave 3 Expansion)

> **Posting Hygiene:** Always check each subreddit's self-promotion rules first (`r/whatcarshouldibuy`, `r/usedcars`, and `r/MechanicAdvice` have strict moderation—message mods before posting links or lead with genuinely useful educational content). Replace `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{FEEDBACK_URL}}` before posting.

### 1. `r/whatcarshouldibuy` (Value-First PPI Guide + Transparent Beta Mention)
- **Flair:** `Advice` / `Meta` (or check current sub flair; **ask mods before posting**)
- **Angle:** Practical 5-minute OBD2 pre-purchase checklist that helps buyers regardless of which app they use, with transparent disclosure that you built OBD Clinic.

**Title:**
> [Mod-Approved / Guide] 5 things to check with a $25 Bluetooth OBD2 scanner before buying a used car (plus a free Android/Web beta tool I built for it)

**Body:**
> If you're shopping for a used car on a lot or via private sale, a $25–$40 Bluetooth OBD2 adapter in your pocket won't replace a mechanic's lift inspection—but it *can* save you from wasting $150 on a PPI for a car with hidden red flags.
>
> Here are 5 quick things to check on any test drive:
> 1. **Emissions (I/M) Readiness Monitors:** If the Check Engine Light is off, check whether multiple readiness monitors say "Incomplete." That often means codes were cleared (or the battery was disconnected) right before you arrived.
> 2. **Pending (Mode 07) & Permanent (Mode 0A) Codes:** Even after a seller clears a light, Mode 0A permanent codes stay stored until the car completes its own passing drive cycles, and Mode 07 pending codes show faults that are one trip away from lighting the dash.
> 3. **Non-Engine Modules (Multi-ECU):** Basic code readers only check the engine computer. Transmission, hybrid battery, and climate modules can hold faults without turning on the Check Engine Light.
> 4. **NHTSA Recalls & Owner Complaints:** Cross-check the year/make/model for open recalls and common complaint areas before negotiating.
> 5. **Save a Report on the Spot:** Keep a PDF or screenshot of what you found so you can compare cars or hand it to your mechanic.
>
> **Full disclosure:** I'm an independent developer building **OBD Clinic** (Android Closed Beta + free Chrome/Edge Web Bluetooth app) specifically to make this workflow clean and plain-English—including Stored/Pending/Permanent codes, I/M readiness, parked multi-ECU scans, NHTSA recalls, alphabetical possible causes with typical repair price ranges, and a **100% offline PDF Vehicle Health Report**. No ads, no GPS tracking, no per-VIN paywalls, and core scanning works offline with no account.
>
> If you're shopping right now and want to test it on a car you're looking at:
> - **Web Bluetooth (Chrome/Edge on a laptop, no install):** https://darksiliconlabs.com/obd-clinic/
> - **Android Closed Beta (2 steps per Play rules):** Join Google Group ({{GOOGLE_GROUP_URL}}) -> Opt in on Play ({{PLAY_OPTIN_URL}})
> - **Feedback / bugs:** {{FEEDBACK_URL}}
>
> Happy to answer any questions about OBD2 pre-purchase checks or adapters in the comments!

---

### 2. `r/usedcars` (Spotting Cleared Lights & Keeping a Buyer Record)
- **Flair:** `Advice` / `Tools` (check sub rules / mod permission first)
- **Angle:** Direct, practical focus on private-party and dealer-lot checks.

**Title:**
> Built an ad-free OBD2 app (Android + Laptop Web Bluetooth) that checks I/M readiness, Mode 0A permanent codes & exports an offline PDF report for used-car checks — looking for beta testers

**Body:**
> Hey r/usedcars,
>
> One of the most common questions here is how to tell if a seller cleared a Check Engine Light right before a test drive. I've been building **OBD Clinic**, a privacy-first OBD2 diagnostics app (Android Closed Beta + free Chrome/Edge Web Bluetooth web app) that works with standard Bluetooth adapters (Vgate iCar Pro BLE, OBDLink MX+/CX, ELM327).
>
> What's useful specifically for used-car shopping:
> - **Stored (Mode 03), Pending (Mode 07), and Permanent (Mode 0A) codes** + **I/M Emissions Readiness monitors** to help spot recently cleared lights
> - **Parked multi-ECU scans** across supported engine, transmission, hybrid, and climate modules
> - **100% offline PDF Vehicle Health Report** you can save or print right from the lot (even with zero cell signal)
> - **NHTSA recalls, owner complaints, and plain-English explanations** with alphabetical possible causes and typical repair price ranges
> - **No ads, no GPS tracking, no per-VIN paywalls** (so you can scan multiple cars you're comparing, and keep tracking the one you buy)
>
> *(Obligatory reminder: an OBD2 scan is a great first filter, not a substitute for putting a car on a lift with a trusted mechanic!)*
>
> **Try it:**
> - **Overview & free Chrome/Edge Web version:** https://darksiliconlabs.com/obd-clinic/
> - **Android Closed Beta:** 1) Google Group ({{GOOGLE_GROUP_URL}}) -> 2) Play opt-in ({{PLAY_OPTIN_URL}})
> - **Feedback:** {{FEEDBACK_URL}}
>
> If you test it on a car you're inspecting, I'd love to hear which make/model and adapter you used!

---

### 3. `r/MechanicAdvice` (Mod-Approved Tool Feedback — Mechanic-Respecting Framing)
- **Flair:** Check sub rules carefully—`r/MechanicAdvice` strictly restricts self-promotion. **Message the moderators for explicit approval before posting.**
- **Angle:** Lead with what mechanics actually respect: zero fake "ranked #1 fix" promises, offline code pulls with no forced login, printable customer PDFs, CSV/JSONL exports, and transparent Shop Accounts.

**Title:**
> [Mod-Approved / Beta] Built a no-nonsense OBD2 app (Android + Web Bluetooth) with offline PDF reports, multi-ECU scans & zero "ranked fix" gimmicks — looking for mechanic feedback

**Body:**
> Hey r/MechanicAdvice,
>
> I'm an independent developer building **OBD Clinic**, a Bluetooth OBD2 diagnostics tool for Android and Chrome/Edge Web Bluetooth, and I'd really appreciate feedback from people who actually turn wrenches.
>
> A few deliberate choices I made specifically so it doesn't annoy mechanics or mislead customers:
> - **No fake "99% likely fix" rankings:** It explains trouble codes and live sensor behavior in plain English and lists possible causes **alphabetically** with typical repair price ranges, plus NHTSA recalls and owner complaints—never telling a customer "replace Part X, guaranteed."
> - **Works offline with no account for core scans:** Pull Stored/Pending/Permanent codes, check I/M readiness, view live data, and export a **100% offline PDF Vehicle Health Report** or **CSV/JSONL log** in a driveway or dead-zone bay without logging into anything.
> - **Multi-ECU parked sweeps + scanner diagnostics:** Reads supported engine, transmission, hybrid, and climate modules, and flags slow/flaky ELM327 adapters automatically.
> - **Transparent daily limits for shops:** Local offline scanning is unlimited. Optional server-side Health Checks and brand-specific Car Files cover 3 different cars/day on a standard account, and **Shop Accounts with higher daily limits** are available on request (`support@darksiliconlabs.com`).
> - **No ads, no GPS tracking, no proprietary dongle required** (works with Vgate iCar Pro, OBDLink MX+/CX, and standard Bluetooth ELM327 adapters).
>
> **Try it on a laptop (Chrome/Edge Web Bluetooth) or Android Closed Beta:**
> - **Details & Web version:** https://darksiliconlabs.com/obd-clinic/
> - **Android Beta:** 1) Google Group ({{GOOGLE_GROUP_URL}}) -> 2) Play opt-in ({{PLAY_OPTIN_URL}})
> - **Feedback:** {{FEEDBACK_URL}}
>
> If you try it as a quick mobile/driveway companion alongside your main scan tool, what would make the PDF report or live-data view more useful in the real world?

---

### 4. Mobile-Mechanic & Independent Shop Forums (e.g., GarageJournal, Mobile Mechanic Facebook Groups, iATN-style communities)
- **Angle:** Short, practical, zero-fluff pitch focused on driveway reliability, laptop Web Bluetooth, offline PDF customer handoff, and Shop Accounts.

**Title:**
> Quick Bluetooth OBD2 companion (Android + Laptop Chrome/Edge) with offline PDF customer reports & Shop Accounts — Beta Testers Wanted

**Body:**
> If you do mobile diagnostics, pre-purchase inspections, or quick bay intake checks, I'm beta-testing an ad-free Bluetooth OBD2 tool called **OBD Clinic** (Android + Chrome/Edge Web Bluetooth) and would love real-world shop feedback.
>
> **Why it's handy as a lightweight companion tool:**
> - **100% offline core with no account required:** Read Stored/Pending/Permanent codes, I/M readiness, live sensors, and generate a **printable PDF Vehicle Health Report** (or CSV/JSONL log) right in a customer's driveway—no Wi-Fi or login needed.
> - **Laptop-friendly:** Plug in a BLE adapter (Vgate iCar Pro BLE, OBDLink CX/MX+) and open the Web Bluetooth version in Chrome or Edge on Windows, macOS, Linux, or Chromebook—no install.
> - **Multi-ECU parked scans:** Goes beyond generic engine codes on supported transmission, hybrid, and climate modules.
> - **Clear shop path:** Local offline scanning has no daily car cap. Optional server health checks & brand-specific car files cover 3 cars/day on a standard account, and **Shop Accounts with higher daily car limits** are available on request at `support@darksiliconlabs.com`.
>
> **Links:**
> - Overview & Web Bluetooth app: https://darksiliconlabs.com/obd-clinic/
> - Android Closed Beta: 1) Join Google Group ({{GOOGLE_GROUP_URL}}) -> 2) Opt in on Play ({{PLAY_OPTIN_URL}})
> - Bug reports / vehicle requests: {{FEEDBACK_URL}}

---

### Comment-Reply FAQ Additions (Append to `03-reddit-and-forum-posts.md`)

**Q: Can I use this to inspect multiple used cars I'm shopping for, or track all 3 of my family's cars?**
> Yes—there are **no per-VIN paywalls**. You can scan as many cars as you want locally/offline, switch between your family's vehicles in one tap, and export an offline PDF Vehicle Health Report for any car you inspect. Standard signed-in accounts cover up to 3 different cars/day for server health checks and brand-specific car files.

**Q: I'm a mobile mechanic / small shop—will I hit a daily limit?**
> Local offline scanning (live data, Stored/Pending/Permanent codes, I/M readiness, PDF reports, CSV/JSONL exports) has **no daily limit and requires no account**. The 3 cars/day limit only applies to server-side Health Checks and brand-specific Car Files on standard accounts—email `support@darksiliconlabs.com` with your shop name to request a **Shop Account** with higher daily limits.

---

## 7. Compliance & Accuracy Verification

- **Patent Guardrail:** Verified clean—zero mentions of repair ranking, fix scoring/counting, learning from owner repairs, or mileage-based failure prediction. Possible causes are explicitly described as **alphabetical with typical repair price ranges**.
- **Privacy & Identity Hygiene:** Verified clean—zero personal names, real VINs, private emails, personal `github.io` URLs, or "LLC" claims.
- **No Proprietary Internals Exposed:** Zero vault rules, numeric thresholds, or internal schemas disclosed.
- **Feature Honesty:** Every capability cited (Mode 03/07/0A codes, I/M readiness, Mode 06 misfires, multi-ECU scans, 100% offline PDF Vehicle Health Report, CSV/JSONL export, offline core with no account, 3 cars/day standard limit, Shop Accounts via `support@darksiliconlabs.com`, and Gate 4 activation for Resend monthly email digests) matches the verified app codebase and privacy policy.
