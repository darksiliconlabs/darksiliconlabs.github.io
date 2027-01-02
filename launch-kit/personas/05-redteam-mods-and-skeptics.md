# 05 — Red-Team Audit: Grumpy Subreddit Moderators & Hostile Top-Commenters

**Pass 3 Adversarial Audit** of `darksiliconlabs.github.io` (`dist/index.html`, `dist/obd-clinic/index.html`, `dist/privacy.html`, `dist/terms.html`) and `launch-kit/` (`01`–`05`).

This document attacks every claim, landing-page section, and community post draft from two ruthless viewpoints:
1. **Grumpy Subreddit Moderator** looking for disguised promo, AutoMod triggers, broken sub rules, and astroturf signals.
2. **Hostile Top-Commenter / Cynic** looking for hidden catches, monetization contradictions, telematics/insurance data-brokering fears, hardware/warranty risks, and closed-source trust gaps.

---

## Executive Summary — Top Real Gaps Found

| Severity | Gap | Where Found | Concrete Fix |
| :--- | :--- | :--- | :--- |
| **CRITICAL** | **Zero explicit "no insurance / LexisNexis / Verisk / data-broker sharing" statement** on the OBD Clinic landing page, Play description, or Comment FAQ — huge trigger for "hands-free whole-drive recording" skepticism. | `dist/obd-clinic/index.html`, `02-play-store-listing.md`, `03-reddit-and-forum-posts.md` | Add an explicit zero-insurer / zero-telematics-broker / zero-data-broker commitment on `obd-clinic/index.html`, Play listing, and Comment FAQ (backed by zero-GPS architecture). |
| **CRITICAL** | **"No Subscriptions" vs. `terms.html` ("renewals") & Comment FAQ ("Optional Pro / Ask AI") contradiction** — plus zero anti-rug-pull / business-model explanation. | `dist/obd-clinic/index.html`, `dist/terms.html`, `03-reddit-and-forum-posts.md` | Change `"No Subscriptions"` pills to `"No Forced Subscription"` (or `"Free Core · No Forced Sub"`). Add a clear **"How do you make money / will you rug-pull after beta?"** FAQ. |
| **HIGH** | **3–4 external links in almost every Reddit post body** (`groups.google.com` + `play.google.com/apps/testing` + `darksiliconlabs.com` + `{{FEEDBACK_URL}}`) will trip AutoMod spam filters on car & Android subs. | `03-reddit-and-forum-posts.md` (drafts #3–#14) | Collapse to **1 link** (`https://darksiliconlabs.com/obd-clinic/`) in non-tester subs (or **0 links** in post body, link in comment only if allowed/asked). Keep 2-step direct links only on `r/AndroidClosedTesting`, `r/TestersCommunity`, and XDA. |
| **HIGH** | **Subreddit rule/fit mismatches:** `r/MechanicAdvice` is strictly a repair Q&A sub (rejects app feedback/promo); `r/AndroidAuto` will likely remove a non-Android-Auto app as Off-Topic; `r/Android` nukes standalone `[Beta]` self-promo; pre-typed `[Mod-Approved]` brackets risk accidental misuse. | `03-reddit-and-forum-posts.md`, `04-launch-sequence.md` | Remove `[Mod-Approved]` from raw templates; demote `r/MechanicAdvice` & `r/AndroidAuto` to mod-cleared/comment-only or alternative subs (`r/AskAMechanic`, `r/Tools`, mechanic forums); hold `r/Android` for Saturday showcase thread (or Gate 4 public Play). |
| **HIGH** | **No answer for why the Play Store URL contains `com.dmitry.obd2prolink`** — skeptics will immediately ask if this is a bought/rebranded app or a solo dev posing as a company. | Missing from all docs & FAQs | Add a candid, zero-defensiveness entry to Comment-Reply FAQ (and optional site FAQ) explaining the original project name and Google Play's immutable package ID rule. |
| **HIGH** | **Possible inbound email bounce risk:** `dist/obd-clinic/index.html` directs beta testers to email `reports@darksiliconlabs.com`, while `01-brand-and-handles.md` says `reports@` is outbound Resend (Gate 4) and only `support@` & `legal@` have active Cloudflare inbound routing. | `dist/obd-clinic/index.html` (L460, L468) vs. `01-brand-and-handles.md` | Either configure Cloudflare inbound routing for `reports@` before Gate 1, or direct all beta feedback strictly to `support@darksiliconlabs.com` + `{{FEEDBACK_URL}}`. |
| **MEDIUM** | **Google Sign-In OAuth scopes & "why Google Sign-In at all?"** are not explained — privacy skeptics will ask if it accesses Gmail/Drive and why it's needed for Health Checks. | `dist/obd-clinic/index.html`, `03-reddit-and-forum-posts.md` | State exact minimal OAuth scope (`openid email profile` via system browser PKCE — zero Gmail/Drive/Contacts access) and explain why sign-in is only for optional server features / anti-abuse. |
| **MEDIUM** | **Overconfident "No, it will not hurt your car" FAQ** ignores defective $5 ELM327 clones hanging CAN buses and the dealer warranty freeze-frame clearing pitfall. | `dist/obd-clinic/index.html` FAQ #1, `03-reddit-and-forum-posts.md` | Separate software read-only safety from adapter hardware quality; warn against leaving ultra-cheap no-name clones plugged in permanently and against clearing codes right before a warranty shop visit. |
| **MEDIUM** | **CarPlay / Android Auto head-unit clarity & iOS expectation management:** FAQ doesn't mention CarPlay or Android Auto projection, and "Not yet" implies an imminent iOS build. | `dist/obd-clinic/index.html` FAQ #5, `03-reddit-and-forum-posts.md` | State plainly: Android + desktop Chrome/Edge first; no iOS, CarPlay, or Android Auto head-unit projection app currently (and no promised iOS date). |
| **LOW** | **Minor polish:** Footer says `© 2026` while About modal build date is `2027-01-02`; `r/usedcars` mod-approval note is softer in `03` than in `01`; Wave 1 Day-1 burst posts to 3 subs at once from a fresh account risks Reddit spam filters. | `dist/*.html`, `03`, `04` | Update footer copyright year, align `r/usedcars` as strict mod-approval required, and space Wave 1 across 24–48 hours. |

---

## Part 1: Grumpy Subreddit Moderator Audit

### 1.1 Global AutoMod & Account-Hygiene Risks (Across All Subreddits)

1. **Link Spam Trigger (4 URLs per post):**
   - Drafts #3–#14 embed `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, `https://darksiliconlabs.com/obd-clinic/`, and `{{FEEDBACK_URL}}`.
   - Many car and tech subs configure AutoMod to hold or silently remove posts containing `groups.google.com`, `play.google.com/apps/testing`, or more than 1–2 external domains.
   - **Rule:** Outside of `r/AndroidClosedTesting`, `r/TestersCommunity`, and XDA, put **at most ONE URL** (`https://darksiliconlabs.com/obd-clinic/`) in the post body. That landing page already has the 2-step beta flow, Web Bluetooth link, and feedback link. On ultra-strict subs (`r/Cartalk`, `r/whatcarshouldibuy`, `r/usedcars`), ask mods whether the single link should go in the post body or only in a comment.
2. **Branded Account + Low Karma + Rapid Cross-Posting = Shadowban / Mod Removal:**
   - Posting from a brand-new `u/darksiliconlabs` or `u/obdclinic` account to 3 subs on Day 1 (Wave 1) and 10+ subs over 3 weeks is a textbook spam signature.
   - **Rule:** Space even Wave 1 (`r/AndroidClosedTesting` Day 1, `r/TestersCommunity` Day 1–2, `r/alphaandbetausers` Day 3). Before Wave 2/3, build organic, link-free comment history answering real OBD2/adapter questions (respecting the ~9:1 participation-to-promo norm).
3. **Never Pre-Type `[Mod-Approved]` in Draft Templates:**
   - Drafts #11 (`r/Cartalk`), #12 (`r/whatcarshouldibuy`), and #14 (`r/MechanicAdvice`) hardcode `[Mod-Approved / ...]` in the title. If someone forgets to wait or posts before modmail approval, that's an instant permanent ban. Even after approval, mods apply their own flair rather than wanting user-typed brackets.
   - **Rule:** Remove `[Mod-Approved]` from all draft titles; add a bold `⚠️ MODMAIL REQUIRED BEFORE POSTING` header above the title instead.
4. **Disclosure Belongs in Sentence 1 (Not Paragraph 2):**
   - Several drafts (`r/hybrids`, `r/AndroidAuto`, `r/whatcarshouldibuy`, `r/Cartalk`) open with a relatable pain-point hook ("One of the worst feelings as a car owner...") and wait until paragraph 2+ to disclose "I'm the developer." To a grumpy mod, that reads as disguised advertorial copy.
   - **Rule:** Lead with plain, upfront disclosure ("I'm an independent dev building...") or, for true educational guides, keep the guide 90% tool-agnostic with a single-sentence footer disclosure.

---

### 1.2 Subreddit-by-Subreddit Breakdown

| Subreddit | Verdict | Mod Red Flags in Current Draft | Required Action |
| :--- | :--- | :--- | :--- |
| **`r/Cartalk`** | **HIGH RISK (Removal)** | Infomercial opener ("One of the worst feelings as a car owner..."); 4 external links; pre-typed `[Mod-Approved]` tag; reads like a consumer ad. `r/Cartalk` is famously hostile to self-promo. | Send short modmail first. Strip marketing hook, cut to 1 link (`darksiliconlabs.com/obd-clinic/`), and frame around getting everyday-driver UI feedback. (See rewrite below.) |
| **`r/MechanicAdvice`** | **REJECT / WRONG SUB** | `r/MechanicAdvice` is strictly a **car-repair Q&A subreddit** ("Get advice from mechanics"), not an app-testing or tool-feedback board. Self-promo, surveys, and market research are routinely removed even if well-intentioned. | **Do not rely on `r/MechanicAdvice`.** If you modmail them, expect a polite "no." Redirect mechanic feedback to **GarageJournal**, **ScannerDanner / iATN-adjacent diagnostic forums**, or mod-approved **`r/AskAMechanic`** / **`r/Tools`** (if allowed). |
| **`r/obd2`** | **MEDIUM RISK (Tone + Links)** | Opener ("If you already use Torque Pro or Car Scanner, you probably know the three things that still get annoying...") sounds like a SaaS competitor teardown. 4 external links in body. | Rewrite to sound like an engineer sharing a build log (`ATCRA` clone bug + mis-scaled PIDs). Collapse to 1 landing-page link. (See rewrite below.) |
| **`r/whatcarshouldibuy`** | **HIGH RISK (Trojan-Horse Guide)** | Bullet #5 ("Save a Report on the Spot: Keep a PDF...") is visibly tailored to pitch OBD Clinic, followed by a 4-link promo block. Grumpy mods spot "content marketing disguised as advice" instantly. | Modmail first. Make all 5 tips genuinely app-agnostic (mention Torque / Car Scanner / any ELM327 app too), shrink the OBD Clinic mention to 2 honest sentences with 1 link (or link only if someone asks). (See rewrite below.) |
| **`r/usedcars`** | **HIGH RISK (Mod-Rule Mismatch)** | `01-brand-and-handles.md` marks `r/usedcars` as "Mod-approval required," but `03-reddit-and-forum-posts.md` only says "(check sub rules / mod permission first)." 4 external links + pure product pitch. | Enforce mandatory modmail first. Tighten to 1 link and lead with disclosure. |
| **`r/Android`** | **HIGH RISK (Rule & Beta Friction)** | Standalone `[Beta]` self-promo posts are removed outside designated Saturday App Appreciation / dev showcase threads. Also, `r/Android` users hate Google Group Closed Beta hoops for apps they can't directly install from Play. | **Do not post as a standalone thread during Closed Beta.** Either wait for Gate 4 (public Play Production) OR post strictly inside the official Saturday thread with the **Web Bluetooth zero-install link** first and a single `darksiliconlabs.com/obd-clinic/` URL. |
| **`r/privacy`** | **MEDIUM RISK (Comment Grilling)** | Good that unsolicited posts and `r/fossdroid` are banned. However, the comment blurb omits **zero insurance / LexisNexis / data-broker sharing**, omits **Google OAuth scope details**, and doesn't preemptively address "Why no direct APK / Obtainium for Android 7+?" | Update comment blurb to lead with closed-source + zero-broker/insurer + offline-verifiable + minimal OAuth scopes. (See rewrite below.) |
| **`r/hybrids`** | **MEDIUM RISK (Late Disclosure + Links)** | Disclosure is buried in paragraph 2; 4 links in body; slightly promotional bullets. | Put dev disclosure in sentence 1, cut to 1 link, focus on real hybrid ECU validation (HV pack/inverter/12V) and ask which hybrid models people want tested. |
| **`r/AndroidAuto`** | **HIGH RISK (Off-Topic Removal)** | The draft literally admits *"This is intentionally a background companion rather than an Android Auto head-unit projection app."* Mods will nuke this under **Rule 1 (Off-Topic / Not Android Auto)**. | **Do not post unsolicited.** Either modmail to ask if a wireless-AA Bluetooth coexistence testing thread is allowed, or restrict to genuinely helpful comments when users complain about OBD2 apps breaking wireless AA. (See reframed draft below.) |
| **`r/AndroidClosedTesting` / `r/TestersCommunity`** | **LOW RISK (Good)** | Well-aligned with sub norms; 2-step links are expected here. Only risk is posting both + `r/alphaandbetausers` on the exact same day from a brand-new account. | Space out by 24–48 hours; keep existing strong bounce-prevention instructions. |

---

### 1.3 Exact Tightened Rewrites for High-Risk Posts

#### Rewrite A: `r/obd2` (Engineer-to-Engineer, 1 Link, Zero SaaS Pitch Tone)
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
> - **Local-first, closed-source:** Core reading, Mode 03/07/0A codes, I/M readiness, local logging, and PDF/CSV/JSONL export work offline with no account, no ads, no GPS, and zero data-broker/insurance sharing. Standard Bluetooth Classic/BLE adapters only (no Wi-Fi or locked dongles).
>
> **Try the Chrome/Edge Web Bluetooth version or join the Android Closed Beta (2-step Google Group + Play opt-in):**  
> https://darksiliconlabs.com/obd-clinic/
>
> If you test it, a 3-line comment here is huge: `Vehicle (Y/M/M/Engine) | Adapter (Classic/BLE) | What showed up in Reading Check & Your scanners`.

---

#### Rewrite B: `r/whatcarshouldibuy` (⚠️ MODMAIL REQUIRED — Truly App-Agnostic Guide, 1 Link)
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
> *Disclosure: I'm an independent developer beta-testing a free, ad-free Android + laptop Chrome/Edge app (**OBD Clinic**) that bundles those checks with offline PDF export and alphabetical possible causes with typical repair price ranges—no account needed for offline scans, no ads, no GPS. If anyone wants to try the beta or the zero-install laptop version, details are at https://darksiliconlabs.com/obd-clinic/ (mods: happy to remove the link if you'd rather keep this purely text).*
>
> Happy to answer any questions about OBD2 readiness monitors, Mode 0A codes, or cheap Bluetooth adapters in the comments.

---

#### Rewrite C: `r/Cartalk` (⚠️ MODMAIL REQUIRED — No Infomercial Hook, 1 Link)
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
> - **Privacy / no-catch baseline:** Zero ads, zero GPS tracking, zero selling driving data to insurers or data brokers, no per-VIN paywalls, and core scanning works offline with no account.
>
> **Beta signup & zero-install laptop Chrome/Edge version:** https://darksiliconlabs.com/obd-clinic/
>
> Even if you don't own an adapter yet, I'd love feedback on whether the UI and explanations actually make sense to everyday drivers.

---

#### Rewrite D: `r/AndroidAuto` (⚠️ MODMAIL REQUIRED — Reframed Around Wireless-AA Bluetooth Coexistence, Not Head-Unit Projection)
*(Note: If mods say "off-topic because it doesn't project to the head unit," respect that and do not post — only mention it in relevant comment threads where users ask about OBD2 apps conflicting with wireless Android Auto.)*

**Title:**
> Looking for wireless Android Auto users (Samsung/Pixel/Motorola) to test Bluetooth coexistence on a background OBD2 drive recorder

**Body:**
> Hi r/AndroidAuto — I'm an independent dev testing **OBD Clinic**, a background Android OBD2 drive recorder (note upfront: **not** an Android Auto head-unit projection app—it's intentionally screen-free while driving).
>
> I'm asking here specifically because many OBD2 apps clash with wireless Android Auto, earbuds, or car stereos by running constant background BLE scans. I built a stricter Bluetooth footprint to avoid that:
> - Uses your paired car stereo connection as a 30-minute trigger window to connect to your OBD2 adapter, then backs off cleanly when the car turns off.
> - **0 idle timer BLE scans** on Android 8+, ≤3 known-adapter filters, never opens BLE GATT to Classic-only devices, and **0 open GATT handles** when idle.
> - Zero ads, zero GPS, local-first storage (standard Bluetooth ELM327 / Vgate / OBDLink adapters; no Wi-Fi).
>
> If you run wireless Android Auto on a **Samsung, Pixel, or Motorola** phone and have a Bluetooth OBD2 adapter, I'd really appreciate real-world coexistence reports (any audio hiccups, AA drops, or unexpected battery drain).
>
> **Beta instructions & Chrome/Edge Web Bluetooth version:** https://darksiliconlabs.com/obd-clinic/

---

#### Rewrite E: `r/privacy`-Adjacent Comment Blurb (Hardened for Privacy Purists)
> Full disclosure: I'm the developer, and **OBD Clinic** is **closed-source** (not FOSS—our diagnostic rules and custom brand signal layouts are proprietary IP), so skip it if you strictly require open-source or F-Droid distribution.
>
> If you're looking for a **privacy-first** OBD2 tool without ad SDKs, telematics brokers, or forced accounts:
> - **Zero insurance / data-broker sharing:** We never sell, rent, or share driving data with insurance companies, LexisNexis, Verisk, or ad networks.
> - **Offline by default, no account required:** Live OBD-II readings, Mode 03/07/0A codes, I/M readiness, local drive recording, offline PDF reports, and CSV/JSONL export generate **zero outbound traffic** (verifiable with NetGuard/RethinkDNS; all UI/fonts/charts are bundled inside the APK with zero external CDNs).
> - **Zero GPS & truncated VINs:** Android 8–11 only requests Location because the OS requires it for BLE scanning (Android 12+ uses `neverForLocation`); GPS is never read or stored. Optional online lookups truncate VINs to at most 8–11 characters (never your unique 6-digit serial).
> - **Clear Google Sign-In boundary:** Only needed if you opt into server Health Checks, brand Car Files, or phone↔desktop sync. Uses standard system-browser PKCE OAuth (`openid email profile` only—no Gmail/Drive/Contacts access). Linking a phone ties its *shared* drives to your account, and full in-app deletion is built in.
> - **Zero-install inspection:** You can test it in desktop Chrome/Edge over Web Bluetooth with DevTools Network open before installing anything on your phone: https://darksiliconlabs.com/obd-clinic/

---

## Part 2: Hostile Top-Commenter / Cynic Stress-Test

Below are the 6 hardest comments strangers will throw in Reddit/XDA threads, audited against what `dist/obd-clinic/index.html`, `dist/privacy.html`, `dist/terms.html`, `02-play-store-listing.md`, and `03-reddit-and-forum-posts.md` **actually say today**, plus exact copy to add.

---

### Attack 1: *"How do you make money if there's no subscription? Are you selling driving data to insurance companies / LexisNexis / Verisk?"*

- **Current Audit Status: FAIL (Critical Gap)**
  - `dist/obd-clinic/index.html` **never mentions** data brokers, insurance companies, LexisNexis, Verisk, or how Dark Silicon Labs makes money.
  - `dist/privacy.html` says *"We do not sell, rent, or trade personal information to third parties or data brokers"* — good, but buried on a separate legal page and never mentions **insurers or telematics brokers**.
  - Worse, `dist/obd-clinic/index.html` promotes **"Hands-Free Whole-Drive Recording"** alongside **"No Subscriptions"**, while `dist/terms.html` Section 3 mentions *"paid plans... renewals"* and `03-reddit-and-forum-posts.md` mentions *"Optional Pro / Ask AI features"*. A hostile commenter will immediately connect those dots and accuse you of hidden telematics brokering or lying about subscriptions.

- **Exact Fix (Add to `dist/obd-clinic/index.html` Trust/FAQ + `02-play-store-listing.md` + `03-reddit-and-forum-posts.md` Comment FAQ):**
  > **Q: How do you make money? Are you selling my driving data to insurance companies (LexisNexis / Verisk) or data brokers?**  
  > **Never.** We do not sell, rent, or share driving data, VINs, or personal info with insurance companies, telematics brokers (like LexisNexis or Verisk), or ad networks—period. Architecturally, OBD Clinic **never collects GPS coordinates**, never uploads your unique 6-digit VIN serial number, and keeps all local drive recordings on your phone by default.  
  > How we fund development and server costs: core local diagnostics stay free with no ads and no forced subscription; optional paid upgrades (like Pro features, Ask AI usage, or high-volume commercial Shop Accounts) pay for the app and servers directly—so you're the customer, never the product.

---

### Attack 2: *"What's the catch with free beta — are you going to rug-pull with a $10/mo paywall later?"*

- **Current Audit Status: FAIL (Major Gap)**
  - Neither `dist/obd-clinic/index.html` nor `03-reddit-and-forum-posts.md` explains what happens after Closed Beta or what stays free vs. paid.
  - Calling the hero pill `"No Subscriptions"` while `terms.html` mentions `"paid plans... renewals"` creates a credibility trap.

- **Exact Fix (Update hero pill/table to `"No Forced Subscription"` + add to `dist/obd-clinic/index.html` FAQ & Comment FAQ):**
  > **Q: What's the catch with the free beta — will you lock my data behind a $10/mo subscription later?**  
  > No rug-pull. Everything that runs locally on your phone—live OBD-II readings, Stored/Pending/Permanent codes, I/M readiness, local drive recording, offline PDF reports, and CSV/JSONL exports—has zero ongoing server cost to us, so there is no forced subscription just to read your own car. Features with real per-use or ongoing server costs (like optional *Ask AI*, expanded cloud features, or high-volume Shop Accounts) may be offered as optional paid upgrades, and you can export all your local drive logs (CSV/JSONL/PDF) from drive #1 so your data is never held hostage.

---

### Attack 3: *"Why does the Play Store URL say `com.dmitry.obd2prolink`?"*

- **Current Audit Status: FAIL (Total Blind Spot)**
  - Zero mention anywhere in the site or launch kit. The moment `{{PLAY_OPTIN_URL}}` goes live, tech-savvy Redditors and XDA users will inspect the package ID and ask whether Dark Silicon Labs bought an abandoned app or is a solo dev pretending to be a big studio.

- **Exact Fix (Add to `03-reddit-and-forum-posts.md` Comment-Reply FAQ, and optionally `dist/obd-clinic/index.html` Beta FAQ):**
  > **Q: Why does the Google Play URL say `com.dmitry.obd2prolink`?**  
  > OBD Clinic started as an independent solo project originally called *OBD2 Pro Link* before it was renamed to **OBD Clinic** under Dark Silicon Labs. Google Play permanently locks an app's package ID after the first upload—changing it would force every existing tester to uninstall and lose their history—so the original package ID stays in the URL. Same independent developer, just a cleaner product name.

---

### Attack 4: *"Will this brick my ECU or void my warranty? What if a cheap clone hangs my CAN bus?"*

- **Current Audit Status: PARTIAL (Good on Read-Only/UDS; Too Flat on Cheap Clones & Dealer Freeze-Frame)**
  - `dist/obd-clinic/index.html` FAQ #1 says flatly *"No. OBD Clinic is read-only... it will not hurt your car or void your warranty."*
  - Experienced DIYers and mechanics know that **ultra-cheap $5 unshielded ELM327 clones** can occasionally glitch a CAN bus or drain a 12V battery when left plugged in, and **clearing codes** right before a dealer warranty visit wipes freeze-frame data the tech needs.

- **Exact Fix (Tighten `dist/obd-clinic/index.html` FAQ #1 + Comment FAQ):**
  > **Q: Will this brick my ECU, void my warranty, or let a cheap clone hang my CAN bus?**  
  > **Software side:** OBD Clinic cannot flash, code, or modify ECU firmware. It is strictly read-only (standard OBD-II + read-only UDS `0x22` queries, plus standard DTC clearing), never sends extended-session switches (`0x10 03`), never touches steering, airbag, or ADAS modules, and immediately stops optional extra brake reads on any refusal or silence. Reading OBD-II data does not void your factory warranty (though avoid clearing codes right before a dealer visit so the tech can see the original freeze-frame data).  
  > **Hardware side:** Your adapter is still physically wired to the OBD-II port. We recommend reputable auto-sleep adapters (like Vgate iCar Pro BLE or OBDLink CX/MX+) rather than leaving a $5 no-name clone permanently plugged in. If any cheap adapter ever causes a dash chime or glitch, unplug it immediately—the bus recovers on its own.

---

### Attack 5: *"What about iOS / CarPlay / iPhone?"*

- **Current Audit Status: PARTIAL (Good on iPhone + Web Bluetooth; Missing CarPlay/AA Clarity & Timeline Honesty)**
  - `dist/obd-clinic/index.html` FAQ #5 says *"There is no iPhone app yet"* and explains desktop Chrome/Edge Web Bluetooth (and iPhone Safari's lack of Web Bluetooth).
  - Does not mention **CarPlay** or **Android Auto head-unit projection**, and *"not yet"* can be read as an implied promise of an imminent iOS release.

- **Exact Fix (Tighten `dist/obd-clinic/index.html` FAQ #5 + Comment FAQ):**
  > **Q: What about iPhone, iOS, or Apple CarPlay (and Android Auto)?**  
  > Right now OBD Clinic is **Android (7.0+) + desktop Chrome/Edge Web Bluetooth** only. There is no iPhone/iOS app and no CarPlay or Android Auto head-unit projection app (we deliberately keep OBD Clinic screen-free while driving, and we're focusing on getting Android rock-solid before promising an iOS timeline). If you use an iPhone, you can still use our free Web Bluetooth version on any Windows, Mac, Linux, or Chromebook laptop with a BLE adapter (iPhone Safari does not support Web Bluetooth).

---

### Attack 6: *"Why should I trust a closed-source app with my Google sign-in?"*

- **Current Audit Status: PARTIAL (Good on Offline Default & Verifiability; Missing OAuth Scopes & "Why Google Sign-In?")**
  - Currently explains closed-source + PKCE system-browser OAuth + offline default, but does **not** state which Google OAuth scopes are requested or why Google Sign-In is used instead of anonymous access for server Health Checks.

- **Exact Fix (Add to `dist/obd-clinic/index.html` Trust/FAQ + Comment FAQ):**
  > **Q: Why should I trust a closed-source app with my Google Sign-In?**  
  > First: **you don't have to sign in.** Live data, Stored/Pending/Permanent codes, I/M readiness, hands-free local drive recording, offline PDF reports, CSV/JSONL export, and NHTSA recall lookups all work with **no account**—and offline scans generate zero outbound traffic (verifiable with NetGuard, RethinkDNS, or Chrome DevTools on the Web Bluetooth version; zero ad/analytics SDKs inside the APK).  
  > Second: if you choose to enable optional server features (Health Checks, proprietary brand Car Files, or phone↔desktop sync), Google Sign-In runs through your system browser (PKCE OAuth) and requests **basic identity/email only (`openid email profile`)**—zero access to your Gmail, Drive, Contacts, or Calendar. We use it purely for cross-device sync and anti-abuse without storing passwords ourselves; you're welcome to use a secondary Google account, and you can permanently delete your account and all synced data in-app anytime.

---

## Part 3: Additional Site & Launch-Kit Consistency Bugs Caught

1. **`reports@darksiliconlabs.com` Inbound Email Risk (`dist/obd-clinic/index.html` L460, L468 vs. `01-brand-and-handles.md`):**
   - `dist/obd-clinic/index.html` tells testers to email `reports@darksiliconlabs.com` for bug reports/feedback.
   - `01-brand-and-handles.md` notes only `support@` and `legal@` have active Cloudflare inbound routing, while `reports@` is configured for outbound Resend delivery at Gate 4.
   - **Fix:** Either add Cloudflare inbound routing for `reports@` before Gate 1, or change `dist/obd-clinic/index.html` beta feedback links to `support@darksiliconlabs.com` + `{{FEEDBACK_URL}}`.
2. **Offline vs. Opt-In Boundary Clarity in Hero (`dist/obd-clinic/index.html`):**
   - The hero lead lists *"plain-English car health checks... and check beyond the engine"* alongside *"No account is required"* in Step 2, whereas the Tier table reveals that **server-computed Health Checks & proprietary brand Car Files** require optional Google Sign-In (while local scanning, Mode 03/07/0A codes, public OBDb signals, recording, and offline PDFs need zero account).
   - **Fix:** Add one short parenthetical in Step 2 or Step 3: *(Core scanning, recording, and offline PDFs need no account; optional Google Sign-In unlocks server Health Checks and extended brand Car Files.)*
3. **Footer Copyright Year (`dist/*.html`):**
   - Footer says `&copy; 2026 Dark Silicon Labs` while the About modal shows `Build Date: 2027-01-02`. Update footer to `2026–2027` or `2027` on the next build.
4. **Placeholder Guard Before Gate 1 Merge (`dist/obd-clinic/index.html`):**
   - `{{WEB_APP_URL}}`, `{{GOOGLE_GROUP_URL}}`, and `{{PLAY_OPTIN_URL}}` are currently literal placeholders in `dist/obd-clinic/index.html`. Confirm `test_build.py` fails the build if any `{{...}}` placeholder remains when deploying to production.
5. **Patent Guardrail & Privacy Hygiene Check:**
   - **PASS:** Zero occurrences of ranked/scored fixes, crowdsourced fix counts, or mileage-based failure predictions across all audited files.
   - **PASS:** Zero personal names, family references, or real VINs across `dist/*.html` and `launch-kit/*` (only the immutable public Play package ID `com.dmitry.obd2prolink` appears in internal launch docs `01` and `02`).
