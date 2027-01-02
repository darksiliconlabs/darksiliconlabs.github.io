# Persona Review 01 — Everyday Non-Technical Car Owner & Family Driver

**Reviewer Persona:** Everyday Non-Technical Car Owner & Family Driver  
**Scope Audited:** `config.darksiliconlabs.json`, `build.py`, `dist/index.html`, `dist/obd-clinic/index.html`, and all `launch-kit/` docs (`README.md`, `01-brand-and-handles.md`, `02-play-store-listing.md`, `03-reddit-and-forum-posts.md`, `04-launch-sequence.md`)  
**Goal:** Identify jargon walls, trust/reassurance gaps, adapter-buying confusion, and Closed Beta funnel friction from the perspective of a driver who has never heard of an ECU, PID, ELM327, BLE, or Mode 06—and provide drop-in, patent-safe copy rewrites.

---

## 1. Persona Profile & Mental Model

- **Who they are:** A parent, commuter, or household caretaker managing **1–3 family vehicles** (a daily commuter, a family SUV/minivan, maybe a teen's or aging parent's car).
- **Moment of highest intent:** The **Check Engine Light** just came on before a school run or weekend trip. Their first three thoughts are:
  1. *"Is it safe to keep driving right now?"*
  2. *"Am I about to get hit with a $1,500 surprise bill at the repair shop?"*
  3. *"Can't I just drive to AutoZone and get it scanned for free?"*
- **Secondary moments of intent:** Reviewing a mechanic's estimate without feeling talked down to; checking a used car before buying; keeping an organized health record for 2–3 family cars without spreadsheets.
- **What they do NOT know:** `OBD-II`, `ECU`, `multi-ECU`, `PID`, `DTC`, `ELM327`, `BLE`, `Bluetooth Classic`, `ATCRA`, `UDS`, `Web Bluetooth`, `sideload APK`, `longitudinal health history`, `fuel trims`, `framing`, or `local-first architecture`.
- **What they DO worry about:**
  - *"Do I have to open the hood or use tools?"*
  - *"Will plugging a gadget into my car break the computer, void my warranty, or kill my car battery?"*
  - *"Which $25 adapter do I actually buy on Amazon so I don't buy the wrong one?"*
  - *"Why do I have to join a 'Google Group' just to download an app—is this spam?"*

---

## 2. Executive Summary — Top 6 Gaps & Quick Wins

| Priority | Gap Found | Where | Impact on Everyday Drivers | Concrete Fix |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | **No "How It Works in 3 Steps" or port explanation** | `obd-clinic/index.html` | Readers don't know they need a ~$25 plug-in adapter or that it plugs under the steering wheel in 5 seconds with no tools. Causes instant bounce or 1-star Play reviews ("didn't connect to my car!"). | Add a 3-step visual/text section above the feature grid + put "requires a ~$25 Bluetooth plug-in adapter (sold separately)" near the top of the Play Store listing. |
| **P0** | **Jargon wall in Hero, Cards, and Adapter Guide** | `index.html`, `obd-clinic/index.html`, `02-play-store-listing.md` | Phrases like `multi-ECU deep scans`, `Web Bluetooth`, `ELM327 v1.5 / v2.1 BLE`, `rock-solid multi-ECU framing`, and `longitudinal health history` signal "this app is only for mechanics/engineers." | Translate every consumer-facing headline into plain English (see Jargon Translation Table below) and keep technical terms as optional secondary detail. |
| **P0** | **Missing safety & peace-of-mind reassurance** | `obd-clinic/index.html`, `02-play-store-listing.md` | Drivers with a Check Engine Light want to know: *"Will this hurt my car or void my warranty? Can I leave it plugged in? What if the light is flashing?"* None of this is answered. | Add an everyday FAQ & reassurance callout: read-only by default, won't void warranty, safe sleep-mode adapters won't drain battery, and clear informational guidance on solid vs. flashing Check Engine Lights. |
| **P1** | **No "Why not just go to AutoZone?" comparison** | `obd-clinic/index.html`, `03-reddit-and-forum-posts.md` | Everyday drivers default to free parts-store scans and don't see why a ~$25 adapter + OBD Clinic is dramatically more useful. | Add a short comparison block: AutoZone gives a one-time parked code slip; OBD Clinic explains it in plain English, records drives to catch intermittent issues, checks beyond the engine, tracks recalls, and covers every car in your driveway. |
| **P1** | **High-friction 2-step Closed Beta flow** | `obd-clinic/index.html` (`#closed-beta`) | Non-technical users abandon at "Google Group" (fear of spam), hit "Item not found" from mismatched Gmail accounts, or get stuck inside Reddit/Facebook in-app browsers. | Add inline reassurance ("no spam"), a bold "use the same Gmail" warning, an "Open in Chrome" tip, and move the scary `Android 6 Sideload APK` callout out of the main beta box into a footnote/FAQ. |
| **P1** | **No adapter price guidance or Wi-Fi warning on the website** | `obd-clinic/index.html` (`#adapters`) | Drivers don't know whether an adapter costs $20 or $200, which one to pick, or that Wi-Fi adapters won't work (the Wi-Fi warning is only in the Play Store doc, not on the site). | Add a simple "Just tell me which one to buy" pick (~$25–$35 Vgate iCar Pro BLE) with approximate price ranges and an explicit "Bluetooth only — Wi-Fi adapters are not supported" note. |

---

## 3. Page-by-Page & Launch-Kit Audit

### A. `dist/index.html` (Dark Silicon Labs Homepage)
- **Hero lead:** *"Precision diagnostics and privacy-first software built for real-world hardware and everyday reliability."* — Reads like an embedded-systems contractor, not a studio making approachable tools for drivers.
- **OBD Clinic Spotlight:** Uses `desktop Web Bluetooth`, `multiple ECUs`, and `local-first storage` in one paragraph. The right-hand telemetry panel (`DIAGNOSTIC PROFILE`, `ECU Coverage: Multi-Module`, `Desktop Access: Web Bluetooth`) looks sharp to engineers, but an everyday driver has no idea what `Multi-Module` or `LOCAL-FIRST` means for them.
- **Engineering Principle 01:** *"translate raw protocol outputs into plain-English explanations"* — ironically uses jargon (`raw protocol outputs`) while promising plain English. Better: *"translate cryptic car codes into plain-English explanations."*

### B. `dist/obd-clinic/index.html` (OBD Clinic Landing Page)
- **Hero & Spec Strip:**
  - Lead packs `Bluetooth OBD-II adapter`, `multi-ECU deep scans`, and `local-first privacy` into the first two sentences.
  - Spec pill `Android 6 Sideload` is alarming to normal users ("what is sideloading? is this unsafe?"). Demote to a small FAQ note.
  - Spec pill `Chrome & Edge Web Bluetooth` should read `Works on Laptop (Chrome / Edge)` so normal people understand it immediately.
- **"What OBD Clinic Does" (6 Cards):**
  - *Plain-English Health Checks:* `possible causes (alphabetical)` is patent-safe, which is essential, but the parenthetical `(alphabetical)` reads like a legal disclaimer. Smooth it to: *"an alphabetical list of possible causes with typical repair price ranges so you can walk into a repair shop informed."*
  - *Hands-Free Drive Recording:* `"light Bluetooth footprint"` is developer-speak. Replace with *"won't drain your phone battery or interfere with your car stereo, earbuds, or medical devices."*
  - *Multi-ECU Deep Scans:* Rename heading to **"Checks Beyond the Basic Engine Light"** (and mention transmission, hybrid/EV battery, and heating/A/C).
  - *Permanent Vehicle Record:* `"longitudinal health history"` is academic jargon. Replace with **"A Complete Health Log for Every Family Car"** and spell out NHTSA as *"official US government safety recalls (NHTSA)."*
  - *Free Desktop Web App:* Replace `"over Web Bluetooth"` with *"right from Chrome or Edge on your laptop—no software download needed."*
- **Supported Adapters (`#adapters`):**
  - Currently reads like a spec sheet for firmware engineers: `BLE`, `Bluetooth Classic`, `ELM327 v1.5 / v2.1`, `High-throughput`, `multi-ECU framing`, `firmware quirks`.
  - Missing: (1) Approximate cost (`~$25–$35` vs. `~$60–$140`), (2) a clear default pick for non-tech drivers, (3) where the plug goes, (4) battery-drain reassurance, and (5) the **Wi-Fi adapters not supported** warning.
- **Privacy Guarantees:**
  - Strong substance! One tweak: `"truncate VINs to at most the first 11 characters (year/make/model/plant)—never your unique 6-digit vehicle serial number"` is accurate, and works even better if preceded by *"We never store your car's unique serial number."*
- **FAQ (`#faq`):**
  - Only 4 questions, and half are technical (`Web Bluetooth`, `Android 8–11 Location permission`). Missing the 5 questions everyday drivers actually ask (provided in Section 5E below).

### C. `launch-kit/01-brand-and-handles.md`
- **Brand Voice:** `"Calm, technical, direct, mechanic-respecting, zero hype. Speak like an engineer..."` — Great for `r/obd2` and XDA, too cold for a stressed parent whose Check Engine Light just lit up. Add a **Consumer / Everyday Driver Register**: *"Warm, calm, reassuring—like a knowledgeable neighbor who explains what the dashboard light means without talking down to you."*
- **Short Bio:** Swap `Multi-ECU scans` for `engine, transmission & hybrid checks` (or keep `multi-ECU` only on technical channels).

### D. `launch-kit/02-play-store-listing.md`
- **App Title (`OBD Clinic: Car Health & Scan`):** Very strong—clear, friendly, zero jargon. Keep it.
- **Short Description (`Plain-English OBD2 car diagnostics, multi-ECU scans & automatic drive recording.`):** `multi-ECU` is wasted characters on everyday Play Store browsers. Rewrite provided in Section 5F.
- **Full Description:**
  - The **first 2 lines** (visible before tapping "Read more") don't mention Check Engine Light stress, repair-shop confidence, or family cars.
  - Terms like `Diagnostic Trouble Codes (DTCs)`, `cryptic hex codes`, `fuel trims`, `misfire counters`, `parked multi-ECU sweeps`, and `Reading Check` stack up quickly. Keep the technical power, but lead each bullet with the everyday benefit first.
  - `"Bluetooth OBD2 adapter (sold separately)"` is at the very bottom under `IMPORTANT NOTES`. Move a clear 1-line note higher up so non-technical downloaders don't leave 1-star reviews expecting the phone to magically connect to their car without an adapter.
- **Screenshot Storyboard:**
  - Caption #5 (`Track temperatures, fuel trims & battery`) uses `fuel trims`—change to **`Spot overheating & battery trouble early`**.
  - Consider adding a visual badge on Screen #1 showing **"Works with any ~$25 Bluetooth OBD2 plug"** or showing a **2-car family garage** selector so multi-car households immediately see themselves.

### E. `launch-kit/03-reddit-and-forum-posts.md`
- Wave 1 is well-targeted to developer testing subs.
- Wave 2 is almost entirely enthusiast/technical (`r/obd2`, `r/hybrids`, `r/AndroidAuto`, `XDA`, make subs). Even the `r/Cartalk` draft opens with *"If you keep a $20–$40 Bluetooth OBD2 adapter in your glovebox"*, which excludes drivers who don't own one yet.
- **Missing:** An approachable everyday-driver post for `r/Cartalk` / `r/MechanicAdvice` (noting strict mod rules) and a warm **Facebook Neighborhood / Parent Group & Nextdoor** post (both written in Section 5G).
- **Comment-Reply FAQ:** Add answers for *"Where do I plug it in?"* and *"Will it void my warranty or drain my car battery?"*

### F. `launch-kit/04-launch-sequence.md`
- Gate 1 exit criteria says *"End-to-end join flow tested from a fresh browser/device"*. Add a specific check: **Test the join flow from inside the Reddit/Facebook mobile in-app browser and on a phone with two Gmail accounts signed in**, because that is where non-technical testers fail most often.

### G. Jargon Translation Table

| Current Phrase | What a Non-Technical Driver Hears | Plain-English Replacement |
| :--- | :--- | :--- |
| `Multi-ECU deep scans` | "Some mechanic acronym I don't understand." | **Checks beyond the basic engine light** (transmission, hybrid battery, heating & A/C, and more) |
| `Bluetooth OBD-II adapter (BLE / Classic ELM327)` | "Do I need a degree to buy the right cable?" | **A ~$25 Bluetooth plug-in adapter** (plugs under your steering wheel in 5 seconds, no tools) |
| `Rock-solid multi-ECU framing` | Complete noise. | **Fast, reliable connection across all your car's systems** |
| `Longitudinal health history` | "Sounds like a medical study." | **A complete health log for every car in your driveway** |
| `Light Bluetooth footprint` | "What is a Bluetooth footprint?" | **Won't drain your battery or mess with your car stereo, earbuds, or medical devices** |
| `Diagnostic Trouble Codes (DTCs) / hex codes` | Intimidating tech speak. | **Check Engine Light codes (like P0420) explained in plain English** |
| `Over Web Bluetooth` | "Is that a special kind of Bluetooth?" | **Right in Chrome or Edge on your laptop—no download needed** |
| `Android 6 Sideload APK` | "Wait, is this a sketchy/unofficial app?" | *(Move to quiet FAQ note)* "Have a very old Android 6 phone? Email us for a compatible installer." |
| `Local-first architecture` | Software engineering buzzword. | **Your car's data stays on your phone by default** |

---

## 4. Closed Beta 2-Step Funnel Friction Audit

Google Play requires a Google Group + Opt-In link for Closed Testing. For everyday Android users, this flow has **6 predictable drop-off points**:

1. **"Why am I joining a Google Group? Will I get spammed?"**
   - *Fix:* Put a 1-line reassurance directly under the `#closed-beta` heading: *"Google Play requires a quick group join to unlock early-access apps. We never spam the group, and you can mute group emails immediately."*
2. **The Two-Gmail-Account Trap (Highest Failure Rate):**
   - Users join the Google Group in Chrome under one Gmail account, then tap Step 2 and Google Play opens under a *different* Gmail account → **"Item not found."**
   - *Fix:* Add a highlighted tip between Step 1 and Step 2: *"Important: Use the exact same Gmail account in both steps (the one you use in the Google Play Store). If Step 2 says 'Item not found,' tap your profile picture in the top-right corner and switch to that same Gmail."*
3. **Reddit / Facebook / Nextdoor In-App Browsers:**
   - Opening the beta page inside a social app's built-in browser means the user isn't logged into Google, triggering a password prompt they abandon.
   - *Fix:* Add a short mobile tip: *"Opening this from Reddit, Facebook, or Nextdoor? Tap the menu (⋯) and choose **Open in Chrome** so you're already signed in."*
4. **Post-"Become a tester" Confusion:**
   - After tapping **Become a tester**, Play shows a small text link (*"download it on Google Play"*) that users miss, or Play takes 1–2 minutes to authorize the account.
   - *Fix:* Update Step 2 copy: *"Tap **Become a tester**, then tap **Download it on Google Play**. (If it says unavailable for a moment, wait 1–2 minutes and refresh.)"*
5. **Scary `Android 6.0 Sideload APK` Callout Inside the Beta Box:**
   - Putting `sideload APK` right under the main Sign-Up buttons triggers scam anxiety for non-technical users on modern phones (Android 10–15).
   - *Fix:* Remove it from `.beta-box` and place it in a calm FAQ item (*"What Android phones are supported?"*).
6. **"Wait—do I need to buy the adapter before I install?"**
   - *Fix:* Add a 1-line note under the buttons: *"Don't have a Bluetooth adapter yet? You can still install OBD Clinic today to explore the app and look up your car."*

---

## 5. Ready-to-Use Copy Rewrites

All rewrites below strictly follow the **patent guardrail** (alphabetical possible causes with typical price ranges; never ranked/scored/predicted by mileage or learned from repairs), contain **zero personal data**, and make **only honest claims**.

### A. Hero Subtitle Options (for `obd-clinic/index.html`)

- **Option 1 — Check Engine Light Relief (Best for Everyday Drivers):**
  > When your Check Engine Light turns on, get plain-English answers instead of panic. Plug a ~$25 Bluetooth adapter under your steering wheel to read codes, check your car's health automatically while you drive, see typical repair price ranges, and walk into the shop informed—with zero ads, no GPS tracking, and no forced subscriptions.

- **Option 2 — Family Garage / Multi-Car Angle:**
  > Know what's really going on with every car in your driveway. OBD Clinic connects to a simple Bluetooth plug-in adapter to explain Check Engine Lights in plain English, record drives automatically, check official safety recalls, and keep a permanent health log for your family's vehicles—privately on your phone, with no subscriptions required.

- **Option 3 — Balanced Everyday + Depth (Best Overall Default):**
  > Plain-English car health checks from a standard Bluetooth plug-in adapter. Understand Check Engine Lights, see alphabetical possible causes with typical repair price ranges, record drives hands-free, and check beyond the engine (transmission, hybrid battery, and climate)—privacy-first, ad-free, and no subscriptions required.

---

### B. Plain-English "How It Works in 3 Steps" (New Section for `obd-clinic/index.html`)

> **How OBD Clinic Works in 3 Simple Steps**  
> *No tools, no opening the hood, and no mechanic jargon.*
>
> **1. Plug In Under Your Steering Wheel (5 Seconds)**  
> Every gas or hybrid car sold in the U.S. since 1996 has a standard diagnostic port tucked under the dashboard near your knees. Plug in a ~$25 Bluetooth OBD-II adapter (sold separately)—it snaps right in like a USB plug and is read-only, so it won't hurt your car or void your warranty.
>
> **2. Connect to Your Phone or Laptop**  
> Open OBD Clinic on your Android phone (or in Chrome/Edge on your laptop) and tap Connect. No account is required, and OBD Clinic won't mess with your car stereo or earbuds.
>
> **3. Get Plain-English Answers & Keep a Health Log**  
> See what any Check Engine Light code actually means, browse an alphabetical list of possible causes with typical repair price ranges, check official NHTSA safety recalls, and let OBD Clinic quietly record your drives so intermittent problems don't disappear before you reach the mechanic.

---

### C. "Who This Is For" — Everyday Driver Card & AutoZone Comparison

#### Everyday Driver & Family Car Card
> **Everyday Drivers & Family Garages**  
> *For anyone who hates Check Engine Light anxiety and surprise repair bills.*
> - **Walk into the shop prepared:** See plain-English explanations and an alphabetical list of possible causes with typical repair cost ranges before you approve an estimate.
> - **Catch issues that vanish at the shop:** Hands-free drive recording logs temperatures, battery health, and sensor behavior automatically while you drive—hands off your phone.
> - **One app for every car in the driveway:** Keep a permanent history of drives, codes, official NHTSA recalls, and owner complaints for your commuter, family SUV, or teen's car.
> - **Zero subscriptions, zero ads:** Keep it on your phone without monthly fees, pop-up ads, or GPS tracking.

#### "Why Not Just Get a Free Scan at AutoZone?" Callout Block
> **How is OBD Clinic different from a free parts-store scan?**  
> Parts stores do a quick, parked scan that hands you a cryptic code (like `P0420`) and a printout of parts they want to sell you. OBD Clinic stays with you:
> - **Explains what's happening in plain English** with typical repair price ranges and official NHTSA safety recalls—with no sales pitch.
> - **Catches intermittent problems** by recording full drives automatically, not just a 30-second snapshot in a parking lot.
> - **Looks beyond the basic engine light** to check supported transmission, hybrid battery, and climate systems.
> - **Tracks all of your family's cars over time** in one private health record on your phone.

---

### D. Plain-English Adapter Guide Rewrite (for `obd-clinic/index.html#adapters`)

> **Which Plug-In Adapter Should I Buy?**  
> You don't need an expensive proprietary dongle. OBD Clinic works with standard Bluetooth OBD-II adapters sold on Amazon and auto-parts sites (usually **$25–$35** for everyday use). **Important:** Choose a **Bluetooth** adapter—**Wi-Fi adapters are not supported.**
>
> - **Best for Most Everyday Drivers (~$30–$35): Vgate iCar Pro BLE**  
>   Our #1 pick for family cars. Plugs in easily, works with both Android phones and Chrome/Edge on laptops, and automatically goes to sleep when your car turns off so it won't drain your car battery.
> - **Best for Heavy / Daily Drive Recording (~$60–$140): OBDLink CX or OBDLink MX+**  
>   Faster connection with built-in battery-saver sleep mode—great if you leave it plugged in full-time or want deeper readings on supported vehicles.
> - **Already Own a Bluetooth ELM327 Adapter?**  
>   OBD Clinic works with most standard Bluetooth ELM327 adapters and automatically works around common cheap-adapter quirks.

---

### E. 5 Everyday-Driver FAQs (Ready to Add to `#faq`)

1. **Will plugging an adapter into my car hurt it, void my warranty, or drain my car battery?**  
   > No. Reading your car's health is read-only—it simply listens to the same diagnostic port your mechanic and state inspection station use, and it will not void your factory warranty. To avoid draining your car battery when parked for days, either unplug the adapter when you're done or choose an adapter with automatic sleep mode (like the Vgate iCar Pro BLE or OBDLink CX/MX+).

2. **My Check Engine Light is on—can OBD Clinic tell me if it's safe to drive?**  
   > OBD Clinic translates the code into plain English and shows your live engine temperature and battery readings so you understand what triggered the light. As a general safety rule: a **steady** Check Engine Light usually means you should schedule a check soon, while a **flashing** Check Engine Light, overheating warning, or loss of power means pull over safely and call a mechanic right away. OBD Clinic is an informational tool—never look at your phone while driving, and always consult a qualified mechanic for safety-critical issues.

3. **How is this better than a free Check Engine Light scan at AutoZone or O'Reilly?**  
   > A parts-store scan only checks basic engine codes for 30 seconds while parked and hands you a code slip. OBD Clinic explains codes in plain English with typical repair price ranges, checks official NHTSA safety recalls, records full drives automatically to catch issues that only happen on the road, checks supported transmission/hybrid/climate systems, and keeps a permanent health log for all of your family's cars.

4. **Will this work on my car, and can I track 2 or 3 family cars?**  
   > Yes! Every gas and hybrid passenger vehicle sold in the U.S. since **1996** has the standard OBD-II port under the dashboard near the steering wheel. You can track multiple family vehicles in OBD Clinic—each car gets its own separate health history, drives, codes, and recall lookups.

5. **I have an iPhone—can I still use OBD Clinic?**  
   > There is no iPhone app yet (OBD Clinic is currently on Android 7.0+ via Google Play). However, if you have a Windows, Mac, Linux, or Chromebook laptop with Bluetooth, you can use our **free companion Web version** right in Google Chrome or Microsoft Edge—no download required. (iPhone Safari does not support Web Bluetooth.)

---

### F. Google Play Store Opening Hook & Short Description

- **Short Description Options (≤ 80 characters):**
  - Option 1 (79 chars): `Plain-English Check Engine Light help, car health checks & auto drive logging.`
  - Option 2 (78 chars): `Understand your Check Engine Light in plain English—car health & drive logger.`

- **Full Description — New Opening Hook (First 3 paragraphs, designed for Play's collapsed preview):**
  ```text
  Check Engine Light just turn on? OBD Clinic translates what your car is trying to tell you into plain English—so you can stop guessing and walk into the repair shop informed.

  Plug a standard ~$25 Bluetooth OBD2 adapter (sold separately) into the port under your steering wheel—no tools, no opening the hood. OBD Clinic reads your car's health, explains trouble codes clearly, lists possible causes alphabetically with typical repair price ranges, and checks official NHTSA safety recalls for every car in your driveway.

  No ads. No GPS tracking. No forced subscriptions.
  ```
  *(Follow immediately with the existing feature sections, moving `"Requires an Android 7.0+ phone and a standard Bluetooth OBD2 adapter (sold separately; Wi-Fi adapters not supported)"` right below the opening or into the first bullet block so zero users miss it.)*

---

### G. 2 Approachable Community Posts

#### Post 1: `r/Cartalk` (Everyday DIY / Family Car Angle — *Mod-Approval Required First*)
> **Subreddit rule note:** `r/Cartalk` and `r/MechanicAdvice` strictly restrict self-promotion (`r/MechanicAdvice` generally prohibits app promotion altogether; always message `r/Cartalk` mods first before posting, or share only in an approved project thread).

**Title:**
> [Mod-Approved / Free Beta] I built an ad-free app that translates Check Engine Lights into plain English (with typical repair cost ranges & recalls) — looking for everyday drivers to test it

**Body:**
> Hi r/Cartalk,
>
> One of the worst feelings as a car owner is having the Check Engine Light pop on right before a trip, driving to AutoZone, and getting handed a slip of paper that just says `P0171` or `P0420` with zero context on what it means or what a fair repair range looks like.
>
> I'm an independent developer beta-testing **OBD Clinic** (Android + free Chrome/Edge laptop web version) to make car diagnostics feel approachable for everyday drivers—not just mechanics.
>
> **How it works:**
> - Plug any standard ~$25–$35 Bluetooth OBD2 adapter (like a Vgate iCar Pro BLE or OBDLink; no Wi-Fi adapters) into the port under your steering wheel—no tools, read-only.
> - **Plain-English explanations** of Check Engine Light codes plus an **alphabetical list of possible causes with typical repair price ranges** so you have realistic context before heading to a shop.
> - **Official NHTSA safety recalls & owner complaints** for your car's year/make/model.
> - **Hands-free drive recording** so intermittent issues (overheating, 12V battery dips, rough shifts) get logged automatically while you drive—hands off your phone.
> - **Checks beyond the basic engine light** on supported cars (transmission, hybrid battery, climate).
> - **Zero ads, zero GPS tracking, no forced subscription**—your data stays on your phone by default.
>
> It's currently in Google Play Closed Beta (Google requires a quick 2-step join using the **same Gmail address** in both steps; if you're on mobile Reddit, tap ⋯ → *Open in Chrome* first):
> 1. Join the beta Google Group (no spam): {{GOOGLE_GROUP_URL}}
> 2. Opt in & install on Google Play: {{PLAY_OPTIN_URL}}
>
> Overview & laptop Chrome/Edge version: https://darksiliconlabs.com/obd-clinic/  
> Feedback / questions: {{FEEDBACK_URL}}
>
> Even if you don't have a Bluetooth adapter yet, you can still install it and browse the app. Would love to hear what confuses you most when a dashboard light comes on, and what you wish car apps explained better!

---

#### Post 2: Facebook Neighborhood / Parent Group & Nextdoor (Zero-Jargon Family Car Post)
> **Best for:** Local neighborhood groups, Nextdoor, parent/family groups, or friends-and-family beta invites.

**Title / Opening Line:**
> Free beta app for neighbors who hate Check Engine Light panic & surprise repair bills 🚗

**Body:**
> Hi neighbors! I've been building a free, ad-free Android app called **OBD Clinic** to help everyday drivers understand their cars without mechanic jargon—and I'm looking for a few local testers to try it out.
>
> If you've ever had a Check Engine Light pop on and wished you knew what it meant *before* walking into a repair shop (or wanted one simple place to keep track of 2–3 family cars), that's what this is for:
> - Plug a ~$25–$35 Bluetooth adapter (like the Vgate iCar Pro BLE on Amazon) under your steering wheel—takes 5 seconds, no tools, and won't void your warranty.
> - Get **plain-English explanations** of Check Engine Light codes plus an **alphabetical list of possible causes with typical repair price ranges**.
> - Check **official government safety recalls (NHTSA)** for your car's year, make, and model.
> - Let it quietly record drives in the background so you can catch battery or overheating issues early.
> - **No ads, no GPS tracking, no monthly subscription**—everything stays privately on your phone unless you choose to turn on optional features.
>
> *(Android 7+ phones, or free on any laptop using Chrome/Edge if you have an iPhone!)*
>
> Because it's in Google Play's early-access beta, joining takes two quick steps using the **same Gmail account** you use on Google Play (no spam emails, promise!):
> 1. Join the Google tester group: {{GOOGLE_GROUP_URL}}
> 2. Tap "Become a tester" on Google Play: {{PLAY_OPTIN_URL}}
>
> *(Tip: If this link opens inside the Facebook/Nextdoor app, tap the ⋯ menu and choose "Open in Chrome" first.)*
>
> Full info & laptop version: https://darksiliconlabs.com/obd-clinic/  
> Happy to answer any questions in the comments—including how to find the plug under your steering wheel or which ~$25 adapter to pick!

---

## 6. Compliance & Guardrail Self-Check

- **Patent guardrail:** Checked. Every mention of causes uses *alphabetical possible causes with typical repair price ranges*. Zero claims of ranking "most likely fixes," predicting repairs by mileage, or learning from repairs.
- **Privacy & identity hygiene:** Checked. Zero personal names, family member names, real VINs, private emails, or `"LLC"` references.
- **Honest claims:** Checked. Explicitly notes adapter is sold separately (~$25–$35), Bluetooth only (no Wi-Fi), Android 7.0+ via Play (companion Web app in Chrome/Edge on laptops; no iPhone Safari support), read-only informational disclaimer, and safety reminder not to use the phone while driving.
