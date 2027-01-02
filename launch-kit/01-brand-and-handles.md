# 01 — Brand Voice, Bios & Social Handle Setup Checklist

## 1. Brand Architecture

- **Studio Brand:** **Dark Silicon Labs** (`https://darksiliconlabs.com`)
  - Role: Independent software studio building privacy-first diagnostic, automotive, finance, and utility tools.
  - Contact emails:
    - Support, Beta Feedback & Shop Account Requests: `support@darksiliconlabs.com` (active inbound via Cloudflare Email Routing — use this for all user/beta feedback)
    - Legal & Privacy: `legal@darksiliconlabs.com` (active inbound via Cloudflare Email Routing)
    - Automated Vehicle Reports (**Outbound-Only**): `reports@darksiliconlabs.com` (configured for Resend outbound delivery only; activates at public Play release / Gate 4 — **never list as an inbound beta-feedback address**)
- **Flagship Product:** **OBD Clinic** (`com.dmitry.obd2prolink`, currently `v5.10.10` in Google Play Closed Testing)
  - Role: Privacy-first, closed-source Android + Web Bluetooth OBD2 car diagnostics app that turns raw sensor data and trouble codes into plain-English vehicle health checks, hands-free drive records, and offline PDF reports.

---

## 2. Brand Voice & Messaging Pillars

**Two Tone Registers (match the channel; see [05-persona-messaging-matrix.md](./05-persona-messaging-matrix.md)):**
- **Technical / Enthusiast Register** (`r/obd2`, `r/hybrids`, XDA, `r/Android`, mechanic forums): Calm, technical, direct, mechanic-respecting, zero hype. Speak like an engineer who actually drives with an OBD2 adapter plugged in.
- **Everyday / Family Driver Register** (Play Store opening hook, consumer landing copy, Facebook/Nextdoor, `r/Cartalk`): Warm, calm, reassuring—like a knowledgeable neighbor explaining what a Check Engine Light means without talking down or burying readers in acronyms.

| Pillar | What We Say | What We Never Say |
| :--- | :--- | :--- |
| **Clarity over jargon** | "Plain-English explanations of Check Engine Light codes and live sensor behavior." | "AI magic that diagnoses your car with 99% accuracy." |
| **Patent-safe guidance** | "Possible causes listed alphabetically with typical repair price ranges, plus official NHTSA recalls and owner complaints." | "Ranked most likely fixes," "mileage-based failure predictions," or "crowdsourced fix rankings." |
| **Privacy-first, closed-source** | "Privacy-first, closed-source software: our diagnostic rules and brand layouts are proprietary, while our zero-ad-SDK, zero-GPS, zero-CDN posture is verifiable." | "Open-source," "FOSS," or implying the studio GitHub org hosts OBD Clinic's source code. |
| **Read-only safety (no ECU coding)** | "Read-only standard OBD-II and UDS (`0x22`) queries plus standard DTC clearing. Never flashes or codes ECUs, never runs bi-directional actuator resets, and never sends invasive `0x10 03` session switches to safety-critical systems." | "Does BMW/VAG coding," "bi-directional actuator tests," or "works on every module of every car ever made." |
| **Verified signals over raw dumps** | "Cross-checks auxiliary 12V readings against standard ECU voltage, flags static or doubtful signals instead of showing bogus numbers, and shows exact module coverage in Reading Check." | "100% guaranteed PID accuracy on every vehicle." |
| **Hands-free depth & shared Bluetooth** | "Automatic whole-drive recording with a polite shared Bluetooth footprint (zero idle timer scans on Android 8+, zero open GATT handles when idle—won't interfere with car stereos, earbuds, or medical BLE devices)." | "Always-on background scanning" or "replaces a physical mechanic inspection." |
| **Zero insurance / data-broker sharing** | "We never sell, rent, or share driving data, VINs, or personal info with insurance companies, telematics brokers (like LexisNexis or Verisk), or ad networks. Architecturally, OBD Clinic never collects GPS coordinates and never uploads your unique 6-digit VIN serial." | "Monetizing driving behavior," "insurer partnerships," or leaving free drive logging open to telematics-brokering assumptions. |
| **No forced subscription (honest business model)** | "Core local diagnostics (live readings, Mode 03/07/0A codes, I/M readiness, local drive recording, offline PDF reports, CSV/JSONL exports) are free and offline with **no forced subscription** and no rug-pull. Optional future Pro / Ask AI upgrades (via Google Play Billing) and high-volume Shop Accounts fund ongoing server costs directly—so you're the customer, never the product." | Unqualified `"No Subscriptions"` or `"100% free forever for everything"` (contradicts optional Pro / Ask AI Play Billing upgrades and `terms.html`). |
| **Local-first & transparent accounts** | "No ads, no GPS tracking, no insurance or data-broker sharing. Core scanning, codes, local drive logging, and offline PDF reports work with no account; optional Google Sign-In (`openid email profile` PKCE via system browser—no Gmail/Drive/Contacts access) unlocks server Health Checks, multi-device sync, and email reports (linking a phone ties its shared drives to your account)." | "100% offline" (be accurate: basic reading, recording, and PDF reports work offline; server health checks, NHTSA lookups, Ask AI, and email reports require internet). |
| **No per-VIN fees & Shop Accounts** | "Track multiple family vehicles with no per-VIN paywalls. Local offline scanning is unlimited; standard signed-in accounts cover up to 3 different cars/day for server health checks and brand-specific car files, and **Shop Accounts** with higher daily limits are available on request at `support@darksiliconlabs.com`." | "Unlimited free cloud server checks for commercial fleets" or hiding the 3 cars/day standard limit. |
| **Respect for hardware** | "Works with standard Bluetooth Classic and BLE ELM327-compatible adapters (Vgate iCar Pro BLE, OBDLink MX+/CX, ELM327—usually ~$25–$35 for everyday use). Bluetooth only; Wi-Fi adapters and locked proprietary dongles are not supported." | "Requires our proprietary $99 dongle" or claiming Wi-Fi / BlueDriver / Carly dongle support. |

---

## 3. Taglines

**Dark Silicon Labs**
- Primary: *Independent, privacy-first diagnostic and utility software.*
- Short: *Privacy-first diagnostics and engineering tools.*
- Technical: *Local-first software with zero ad trackers.*

**OBD Clinic**
- Primary: *Plain-English car diagnostics from your Bluetooth OBD2 adapter.*
- Everyday / Consumer: *Understand your Check Engine Light in plain English—walk into the shop informed.*
- Feature-led: *Read-only multi-ECU OBD2 scans, automatic drive recording, offline PDF reports, and plain-English health checks.*
- Anti-subscription / Multi-car angle: *Deep OBD2 diagnostics for every car in your driveway—no ads, no per-VIN fees, no forced subscriptions.*

---

## 4. Ready-to-Use Bios

### Dark Silicon Labs — Short Bio (~150 chars)
> Independent software studio building privacy-first diagnostic, automotive, and utility tools. Makers of OBD Clinic. Zero ad trackers. https://darksiliconlabs.com

### Dark Silicon Labs — Long Bio
> Dark Silicon Labs is an independent software studio focused on practical, privacy-first tools for automotive diagnostics, personal finance, and everyday engineering. Our flagship product, OBD Clinic, connects to standard Bluetooth OBD2 adapters on Android and desktop Web Bluetooth (Chrome/Edge) to deliver read-only multi-ECU scans, automatic drive recording, offline PDF vehicle health reports, and plain-English diagnostics—without ads, GPS tracking, per-VIN paywalls, or insurance/data-broker sharing.

### OBD Clinic — Short Bio (Technical / Social, ~155 chars)
> Plain-English OBD2 car diagnostics for Android & Web Bluetooth. Read-only multi-ECU scans, auto drive logging, offline PDF reports & recalls. No ads or GPS.

### OBD Clinic — Short Bio (Everyday Driver, ~152 chars)
> Understand Check Engine Lights in plain English. Plug in a ~$25 Bluetooth OBD2 adapter for health checks, recalls & typical repair ranges. No ads or GPS.

### OBD Clinic — Long Bio
> OBD Clinic connects to your standard Bluetooth OBD2 adapter to read your car's computers and explain what's going on in plain English. Record drives automatically in the background, run parked read-only multi-ECU scans across engine, transmission, hybrid/EV, climate, and TPMS modules, inspect used cars with Mode 03/07/0A codes and I/M readiness, export 100% offline PDF Vehicle Health Reports, check official NHTSA recalls and owner complaints, and review alphabetical possible causes with typical repair cost ranges. Built by Dark Silicon Labs as privacy-first, closed-source software: no ads, no GPS location tracking, zero insurance/LexisNexis/Verisk/data-broker sharing, no per-VIN paywalls, no forced subscription on local core diagnostics, and opt-in cloud features you can export or delete anytime.

---

## 5. Social Handle, Platform Setup & Community Guardrails

Preferred handle hierarchy:
- Studio: `@darksiliconlabs`
- Product: `@obdclinic` (fallback: `@obdclinicapp`)

### Do-Not-Post & Moderation Rules (Read Before Posting Anywhere)
- **NEVER post to `r/fossdroid` or F-Droid forums:** Those communities strictly require OSI-approved open-source licenses. OBD Clinic is **privacy-first, closed-source** software; posting there violates their rules and causes deserved backlash.
- **Mandatory modmail required before posting:** `r/Cartalk`, `r/whatcarshouldibuy`, and `r/usedcars` strictly restrict self-promotion. Always message moderators first, never pre-type `[Mod-Approved]` in draft titles, and collapse non-tester-sub posts to **1 link** (`https://darksiliconlabs.com/obd-clinic/`).
- **High-removal-risk / thread-or-forum-only channels:** `r/MechanicAdvice` is strictly a car-repair Q&A sub (do not rely on it—use GarageJournal / diagnostic forums or modmail-cleared `r/AskAMechanic` instead); standalone `r/Android` `[Beta]` promo is routinely removed (Saturday App Appreciation thread or Gate 4 public Play only); unsolicited `r/AndroidAuto` posts risk Off-Topic removal because OBD Clinic is not a head-unit projection app (modmail or comment-only).
- **`r/privacy` / `r/degoogle` hygiene:** Never drop unsolicited promo posts. Only participate in allowed recommendation threads with upfront closed-source + zero-insurance/data-broker + minimal OAuth scope disclosure.
- **No spam / burst posting:** Space Wave 1 posts **24–48 hours apart** and Wave 2/3 community posts **2–4 days apart**, and reply genuinely to every comment.

### Already Live / Configured
- [x] **Domain & DNS (`darksiliconlabs.com`)** — Registered and managed in Cloudflare; DNS-only records already point to GitHub Pages (`darksiliconlabs.github.io`), managed declaratively via `cloudflare/darksiliconlabs.com.json` and `cloudflare.yml`.
- [x] **GitHub Organization (`https://github.com/darksiliconlabs`)** — Already exists.
- [x] **GitHub Pages Repo (`darksiliconlabs/darksiliconlabs.github.io`)** — Already exists with `build.py`, `test_build.py`, and `deploy.yml`.
- [x] **Inbound Email Routing (Cloudflare)** — `support@darksiliconlabs.com` and `legal@darksiliconlabs.com` already configured via Cloudflare Email Routing.
- [x] **Google Play Console Listing (`com.dmitry.obd2prolink`)** — Active in Internal & Closed Testing tracks (`v5.10.10`).

### To Set Up Before Gate 1 / Gate 2
- [ ] **Google Group (Closed Beta Gate)**
  - Create public-join Google Group (e.g., `obd-clinic-beta@googlegroups.com` / `https://groups.google.com/g/obd-clinic-beta`).
  - Set "Who can join group" to *Anyone on the web*.
  - Link the Google Group to the Closed Testing track in Google Play Console.
  - Copy the live URLs into `{{GOOGLE_GROUP_URL}}` and `{{PLAY_OPTIN_URL}}`.
- [ ] **Feedback Intake (`{{FEEDBACK_URL}}`)**
  - Enable GitHub Discussions or a lightweight bug/adapter-report issue template under `darksiliconlabs` (or a privacy-clean form) and wire it into `{{FEEDBACK_URL}}`.
- [ ] **Reddit (`u/darksiliconlabs` or `u/obdclinic`)**
  - Reserve handle, set bio + link to `https://darksiliconlabs.com/obd-clinic/`.
  - Note: Brand-new Reddit accounts often hit karma/age filters in `r/Cartalk`, `r/AndroidAuto`, and `r/obd2`. Build organic helpful comment karma first (answering genuine OBD2/adapter questions without dropping links) or post from an established account that complies with each subreddit's self-promotion rules.
- [ ] **X / Twitter (`@darksiliconlabs` and/or `@obdclinic`)**
  - Reserve handles to prevent squatting; pin launch thread with `og-card` visual and link to `https://darksiliconlabs.com/obd-clinic/`.
- [ ] **YouTube (`@darksiliconlabs` / `@obdclinic`)**
  - Reserve channel handle for short 30–60s screen recordings (5-second under-dash plug-in, automatic drive capture, used-car PPI + offline PDF export, multi-ECU scan walkthrough, Web Bluetooth demo).
- [ ] **Discord (Optional — Gate 3+)**
  - Only create a Discord server once beta volume exceeds what GitHub/email can handle cleanly (e.g., 50+ active testers). Channels if created: `#announcements`, `#adapter-compatibility`, `#vehicle-coverage`, `#bug-reports`.

### To Set Up Before Gate 4 (Production + Email Reports)
- [ ] **Resend Account (`reports@darksiliconlabs.com` — Outbound-Only)**
  - Create Resend account and add `darksiliconlabs.com` sending domain (outbound automated digests only; keep `support@darksiliconlabs.com` for all inbound beta/support email).
  - Add Resend SPF, DKIM, and DMARC TXT/MX records to Cloudflare (`cloudflare/darksiliconlabs.com.json`).
  - Store `RESEND_API_KEY` in Supabase secrets (triggers automatic enablement of the already-deployed `obd-monthly-digest` and email report UI).
- [ ] **Google Play Store Assets**
  - Upload final feature graphic (1024×500), high-res icon (512×512), and 8 phone screenshots per [02-play-store-listing.md](./02-play-store-listing.md).
  - Verify Privacy Policy URL points to the live studio-branded OBD Clinic privacy policy and Data Safety form matches `privacy.html` exactly.
