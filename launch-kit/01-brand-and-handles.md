# 01 — Brand Voice, Bios & Social Handle Setup Checklist

## 1. Brand Architecture

- **Studio Brand:** **Dark Silicon Labs** (`https://darksiliconlabs.com`)
  - Role: Independent software studio building privacy-first diagnostic, automotive, finance, and utility tools.
  - Contact emails:
    - Support: `support@darksiliconlabs.com` (active via Cloudflare Email Routing)
    - Legal & Privacy: `legal@darksiliconlabs.com` (active via Cloudflare Email Routing)
    - Automated Vehicle Reports: `reports@darksiliconlabs.com` (configured for Resend outbound delivery; pending Resend DNS + API key activation)
- **Flagship Product:** **OBD Clinic** (`com.dmitry.obd2prolink`, currently `v5.10.10` in Google Play Closed Testing)
  - Role: Multi-ECU Android + Web Bluetooth OBD2 car diagnostics app that turns raw sensor data and trouble codes into plain-English vehicle health checks.

---

## 2. Brand Voice & Messaging Pillars

**Tone:** Calm, technical, direct, mechanic-respecting, zero hype. Speak like an engineer who actually drives with an OBD2 adapter plugged in—not a growth marketer.

| Pillar | What We Say | What We Never Say |
| :--- | :--- | :--- |
| **Clarity over jargon** | "Plain-English explanations of trouble codes and live sensor behavior." | "AI magic that diagnoses your car with 99% accuracy." |
| **Patent-safe guidance** | "Possible causes listed alphabetically with typical repair price ranges, plus NHTSA recalls and owner complaints." | "Ranked most likely fixes," "mileage-based failure predictions," or "crowdsourced fix rankings." |
| **Hands-free depth** | "Automatic drive recording and multi-ECU deep scans (engine, transmission, hybrid, climate, and more)." | "Works on every module of every car ever made." |
| **Local-first privacy** | "No ads, no GPS tracking, no data brokers. Local storage by default; cloud sync, health checks, and email reports are strictly opt-in." | "100% offline" (be accurate: basic reading & recording work locally; server health checks, recall lookups, and Ask AI require internet). |
| **Respect for hardware** | "Works with standard Bluetooth ELM327, Vgate iCar Pro, and OBDLink adapters—and shares your phone's Bluetooth politely." | "Requires our proprietary $99 dongle." |

---

## 3. Taglines

**Dark Silicon Labs**
- Primary: *Independent, privacy-first diagnostic and utility software.*
- Short: *Privacy-first diagnostics and engineering tools.*
- Technical: *Local-first software with zero ad trackers.*

**OBD Clinic**
- Primary: *Plain-English car diagnostics from your Bluetooth OBD2 adapter.*
- Short: *Understand your car's health in plain English.*
- Feature-led: *Multi-ECU OBD2 scans, automatic drive recording, and plain-English health checks.*
- Anti-subscription angle: *Deep OBD2 diagnostics without ad trackers or forced subscriptions.*

---

## 4. Ready-to-Use Bios

### Dark Silicon Labs — Short Bio (~150 chars)
> Independent software studio building privacy-first diagnostic, automotive, and utility tools. Makers of OBD Clinic. Zero ad trackers. https://darksiliconlabs.com

### Dark Silicon Labs — Long Bio
> Dark Silicon Labs is an independent software studio focused on practical, privacy-first tools for automotive diagnostics, personal finance, and everyday engineering. Our flagship product, OBD Clinic, connects to standard Bluetooth OBD2 adapters on Android and desktop Web Bluetooth (Chrome/Edge) to deliver multi-ECU scans, automatic drive recording, and plain-English vehicle health checks—without ads, GPS tracking, or third-party data brokers.

### OBD Clinic — Short Bio (~155 chars)
> Plain-English OBD2 car diagnostics for Android & Web Bluetooth. Multi-ECU scans, automatic drive recording, NHTSA recalls & possible causes. No ads or GPS.

### OBD Clinic — Long Bio
> OBD Clinic connects to your Bluetooth OBD2 adapter to read your car's computers and explain what's going on in plain English. Record drives automatically in the background, run parked multi-ECU deep scans across engine, transmission, hybrid, and climate modules, check NHTSA recalls and owner complaints, and review alphabetical possible causes with typical repair cost ranges. Built by Dark Silicon Labs with strict privacy defaults: no ads, no GPS location tracking, and opt-in cloud features you can download or delete anytime.

---

## 5. Social Handle & Platform Setup Checklist

Preferred handle hierarchy:
- Studio: `@darksiliconlabs`
- Product: `@obdclinic` (fallback: `@obdclinicapp`)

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
  - Reserve channel handle for short 30–60s screen recordings (pairing an adapter, automatic drive capture, multi-ECU scan walkthrough, Web Bluetooth demo).
- [ ] **Discord (Optional — Gate 3+)**
  - Only create a Discord server once beta volume exceeds what GitHub/email can handle cleanly (e.g., 50+ active testers). Channels if created: `#announcements`, `#adapter-compatibility`, `#vehicle-coverage`, `#bug-reports`.

### To Set Up Before Gate 4 (Production + Email Reports)
- [ ] **Resend Account (`reports@darksiliconlabs.com`)**
  - Create Resend account and add `darksiliconlabs.com` sending domain.
  - Add Resend SPF, DKIM, and DMARC TXT/MX records to Cloudflare (`cloudflare/darksiliconlabs.com.json`).
  - Store `RESEND_API_KEY` in Supabase secrets (triggers automatic enablement of the already-deployed `obd-monthly-digest` and email report UI).
- [ ] **Google Play Store Assets**
  - Upload final feature graphic (1024×500), high-res icon (512×512), and 8 phone screenshots per [02-play-store-listing.md](./02-play-store-listing.md).
  - Verify Privacy Policy URL points to the live policy and Data Safety form matches `privacy.html` exactly.
