# Pass 3 Audit: Legal, Play Policy, SEO & Cross-Repo Consistency

**Scope:** `/home/ds/Projects/darksiliconlabs.github.io` (branch `gemini/obd-clinic-launch-site`, site `v1.4.0`) cross-checked (read-only) against `/home/ds/Projects/obd2-pro-link-android` (`privacy.html`, `docs/play-data-safety.md`, `index.html`).  
**Date:** 2027-01-02  
**Auditor:** Pass 3 Legal, Play Policy, SEO & Cross-Repo Consistency Auditor

---

## Executive Summary

| Severity | Count | Key Blockers / Risks |
| :--- | :---: | :--- |
| **BLOCKER** | 4 | (1) No studio-hosted OBD Clinic privacy policy (`#delete-account` URL cited in `02-play-store-listing.md` does not exist) while `obd2-pro-link-android/privacy.html` still exposes the legacy personal Gmail address & legacy personal `github.io` host; (2) `docs/play-data-safety.md` (Dec 22, v5.8.77) contradicts `privacy.html` (Dec 27) on in-app Google Sign-In & account deletion (Play Account Deletion Policy rejection risk); (3) Unfilled `{{WEB_APP_URL}}` / `{{GOOGLE_GROUP_URL}}` / `{{PLAY_OPTIN_URL}}` tokens in `dist/obd-clinic/index.html` pass `build.py` production checks; (4) `reports@darksiliconlabs.com` is advertised as a beta-feedback inbox on `obd-clinic/index.html` even though it is an unconfigured Resend outbound address (not Cloudflare-routed inbound). |
| **HIGH** | 4 | (1) `og:image` / `twitter:image` uses `.svg` (`og-card.svg`) which X, Reddit, Discord, Facebook, and LinkedIn ignore (broken social cards on launch); (2) Missing `<link rel="canonical">` and `og:url` on all 4 pages + `/index.html` vs `/` link split; (3) Omission of optional Pro / Ask AI Google Play Billing IAPs on `obd-clinic/index.html` and Play Full Description despite Data Safety & `privacy.html` declaring them; (4) Cross-repo privacy omissions (`obd-clinic/index.html` omits retained de-identified `scanner_history` & anti-abuse counters after deletion, omits Supabase/Gemini/Resend processor names, and omits Gate 4 caveat for email digests; `obd2-pro-link-android/privacy.html` omits the 30-day synced drive local trim). |
| **MEDIUM** | 6 | (1) Play metadata risk: `"Free"` + `"no iOS Safari"` + `"~$25"` price string in `02-play-store-listing.md` and Screenshot 1; (2) Missing `SoftwareApplication` / `FAQPage` / `Organization` JSON-LD structured data; (3) Duplicate `<meta name="description">` on `privacy.html` and `terms.html`; (4) Suboptimal `<title>` tags on `index.html` and `obd-clinic/index.html`; (5) `build.py` `patent_pat` regex misses subtle patent-risk phrases (`top fixes`, `most common fix`, `verified fixes`, `fix probability`); (6) Copyright year (`2026`) & Effective Date (`2026-12-07` vs `2026-12-27`) drift. |
| **LOW** | 3 | (1) `sitemap.xml` lacks `<lastmod>`; (2) Negated patent-adjacent wording (`ranked-fix`, `99% likely fix`) in `obd-clinic/index.html` & Reddit drafts can be hardened; (3) `dist/index.html:92` uses root-relative `/obd-clinic/` while line 55 uses `obd-clinic/`. |

---

## 1. Cross-Repo Privacy, Legal & Data Safety Parity

### 1.1 [BLOCKER] Missing Studio-Hosted OBD Clinic Privacy Notice & Personal Identity Leak Across Repos
- **Citations:**
  - `launch-kit/02-play-store-listing.md:86` cites deletion URL `https://darksiliconlabs.com/privacy.html` / *"studio-branded OBD Clinic privacy notice `#delete-account`"*.
  - `dist/privacy.html:42-71` is a generic studio policy with **no `#delete-account` anchor** and **no link to an OBD Clinic privacy notice** (line 56 only says *"Each app has its own privacy notice"*).
  - `obd2-pro-link-android/privacy.html:59` links to the legacy personal `github.io` web app URL; lines `60` and `74` expose the legacy personal Gmail address.
  - `obd2-pro-link-android/docs/play-data-safety.md:14` lists the legacy personal Gmail address and line `81` sets Play Console Privacy Policy URL to the legacy personal `github.io` privacy URL.
- **Risk:** Violates Dark Silicon Labs identity hygiene (`launch-kit/README.md:49`) and leaves Play Console's required **Delete Account URL** pointing to a non-existent anchor.
- **Concrete Fix:**
  1. Add `build_obd_privacy(cfg)` in `build.py` generating `dist/obd-clinic/privacy.html` (porting the full, accurate disclosures from `obd2-pro-link-android/privacy.html` with `id="delete-account"`, studio emails `legal@darksiliconlabs.com` / `support@darksiliconlabs.com`, and `https://darksiliconlabs.com/obd-clinic/`).
  2. Link `obd-clinic/privacy.html` from both `dist/privacy.html` (Section 2) and `dist/obd-clinic/index.html` (Trust section & footer).
  3. In a separate `obd2-pro-link-android` PR, mirror the studio-branded `privacy.html` (or redirect/update contact email to `legal@darksiliconlabs.com`) and update Play Console's Privacy Policy URL + Data Deletion URL to `https://darksiliconlabs.com/obd-clinic/privacy.html` and `https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account`.

### 1.2 [BLOCKER] `docs/play-data-safety.md` Contradicts `obd2-pro-link-android/privacy.html` & Play Account Deletion Policy
- **Citations:**
  - `obd2-pro-link-android/docs/play-data-safety.md:15` & `:48`: *"My app does not allow users to create an account"* / *"The app itself has no sign-in"* / *"Accounts are deleted on the web version"*.
  - `obd2-pro-link-android/privacy.html:27` & `:58` + `launch-kit/02-play-store-listing.md:79`: Users **can** sign in with Google in-app and delete their account in-app (`Settings → App → Your account → Delete account`).
  - `docs/play-data-safety.md:14` says `Settings → Preferences → Delete my shared data`, whereas `privacy.html:50` and `02-play-store-listing.md:80` say `Settings → App → Delete my shared data`.
  - `docs/play-data-safety.md` (last updated `2026-12-22`, v5.8.77) omits four data flows added to `privacy.html` on `2026-12-27`:
    1. **Health Checks (`privacy.html:30`):** scrambled car code, drive start/length + 7-day one-way fingerprint, 2-day scrambled IP rate-limit counter, anti-abuse pause reason.
    2. **Shop Account (`privacy.html:27`):** user-entered shop name.
    3. **Shared Platform Discovery (`privacy.html:32`):** module part/software numbers, learned signal labels, 8-char VIN + model year.
    4. **Car Files (`privacy.html:36`):** 8-char VIN, Y/M/M/engine, `install_id` (cached encrypted on-device, deleted on sign-out).
- **Risk:** Google Play's **Account Deletion Policy** requires apps supporting in-app account sign-in/creation to declare **OAuth / in-app account creation**, provide in-app deletion, and supply a working web deletion URL. Stale Data Safety answers can cause Play review rejection or enforcement flags.
- **Concrete Fix:** Update `obd2-pro-link-android/docs/play-data-safety.md` and resubmit the Play Console Data Safety form before Gate 1/Gate 4 to: (a) switch Account Creation to **OAuth (Google Sign-In)** with in-app + web deletion (`https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account`), (b) fix `Settings → App`, and (c) include Health Checks, Shop Name, Platform Discovery, and Car Files under Fraud Prevention / App Functionality.

### 1.3 [BLOCKER] `reports@darksiliconlabs.com` Advertised as Beta Feedback Inbox Before Resend / Inbound Setup
- **Citations:**
  - `dist/obd-clinic/index.html:465` & `:472` (`build.py:678,685`): Tells beta testers *"Email us anytime at `reports@darksiliconlabs.com` or `support@darksiliconlabs.com`"* and labels `reports@darksiliconlabs.com` as **"Reports & Beta Feedback"**.
  - `launch-kit/01-brand-and-handles.md:7-9` & `:83` + `04-launch-sequence.md:129-133`: Explicitly state that **only** `support@darksiliconlabs.com` and `legal@darksiliconlabs.com` have Cloudflare inbound Email Routing active; `reports@darksiliconlabs.com` is the **outbound Resend automated digest sender** (not active until Gate 4).
- **Risk:** Beta testers clicking `reports@darksiliconlabs.com` to send bug reports will get a bounce/NDR unless Cloudflare inbound routing is also added for `reports@`.
- **Concrete Fix:** Change `dist/obd-clinic/index.html` (`build.py:678,685`) to direct all beta feedback, bug reports, and Shop Account requests to `support@darksiliconlabs.com` (and optionally note `reports@darksiliconlabs.com` only as the outbound sender for opt-in email digests once enabled at public launch).

### 1.4 [BLOCKER] Unfilled `{{...}}` Placeholders Pass `build.py` Production Checks
- **Citations:**
  - `config.darksiliconlabs.json:16-18`: `"google_group_url": "{{GOOGLE_GROUP_URL}}"`, `"play_optin_url": "{{PLAY_OPTIN_URL}}"`, `"web_app_url": "{{WEB_APP_URL}}"`.
  - `dist/obd-clinic/index.html:44,343,353,358`: Literal `href="{{WEB_APP_URL}}"`, `href="{{GOOGLE_GROUP_URL}}"`, `href="{{PLAY_OPTIN_URL}}"`.
  - `build.py:761`: `placeholder_pat` only checks `[STUDIO_NAME|...]`, NOT `{{[A-Z0-9_]+}}`, so `build.py config.darksiliconlabs.json` exits `0` even without `--allow-placeholders`.
- **Risk:** Merging `gemini/obd-clinic-launch-site` to `main` before replacing these tokens will deploy broken CTA buttons (`https://darksiliconlabs.com/obd-clinic/%7B%7BPLAY_OPTIN_URL%7D%7D`).
- **Concrete Fix:** Extend `placeholder_pat` in `build.py:761` to also reject `\{\{[A-Z0-9_]+\}\}` unless `--allow-placeholders` is passed, and update `test_build.py` accordingly so CI blocks any accidental deploy with unfilled tokens.

### 1.5 [HIGH] Cross-Repo Disclosure Gaps & Feature Parity Matrix

| Topic | `obd2-pro-link-android/privacy.html` | `darksiliconlabs.com/obd-clinic/index.html` | Gap / Concrete Fix |
| :--- | :--- | :--- | :--- |
| **Supabase Storage (full drive logs)** | Disclosed (`:26`, `:49`): compressed full sensor logs uploaded to private Supabase Storage when opt-in sharing is on. | Not mentioned (only mentions "local drive history" & "shared drives"). | Add a concise sentence in Trust box (`build.py:481`) naming Supabase (backend/storage), Google Gemini API (Ask AI), and Resend (opt-in email digests) as service providers, and linking to `obd-clinic/privacy.html`. |
| **Google Gemini Ask AI scrubbing** | Disclosed (`:33`, `:49`): sends question + scrubbed readings snapshot to Gemini API; question text not stored (only usage/token counts). | Line `221` lists `Ask AI` under Online Lookups without mentioning Gemini API or ephemeral processing. | Add *"Ask AI sends your question + scrubbed readings snapshot ephemerally to Google Gemini API (not stored on our servers)"* in the Tiers/Trust section. |
| **Resend email reports & Gate 4 status** | Disclosed (`:28`, `:49`): double opt-in via Resend, one-tap unsubscribe. | Line `226` lists *"optional double opt-in email health digests"* with **no Gate 4 caveat** (violates `05-persona-messaging-matrix.md:87`). | Append `*(activates at public Play release)*` on line `226` until Gate 4 is live. |
| **NHTSA lookups & VIN-8/11 truncation** | Disclosed (`:29,35,36`): 11-char VIN for NHTSA recalls/vPIC/logs, 8-char VIN for Car Files & Platform Discovery, never 6-digit serial. | Matches (`:222`, `:289`): *"at most the first 8–11 VIN characters (never your unique 6-digit serial)"*. | **Consistent** — keep aligned. |
| **30-day synced drive local trim** | **OMITTED** from `privacy.html`! | Disclosed (`:282`, `:289`) & `02-play-store-listing.md:61,78`. | Add 1 sentence to `obd2-pro-link-android/privacy.html` Section 3: *"Unsynced drives stay on your phone permanently; already-synced drives trim locally after 30 days."* |
| **Account/data deletion & retained records** | Disclosed (`:50`, `:62-68`): de-identified `scanner_history` retained; purchase records, Ask AI counts, platform discovery under random `install_id`; 2–7 day anti-abuse counters. | Line `227` says *"Full in-app data/account deletion built in"* without noting retained de-identified scanner metrics / anti-abuse counters. | Change `:227` to *"In-app data & account deletion built in (de-identified scanner speed stats & short-lived anti-abuse counters are retained; see Privacy Policy)."* |
| **Optional Pro / Ask AI In-App Purchases** | Disclosed (`:34`): Optional Pro & AI Add-on via Google Play Billing. | **OMITTED** from `obd-clinic/index.html` (`:48,190,224-227`) & Play Full Description (`02-play-store-listing.md:27-68`). | Add 1 line to Tiers table (`build.py:424`) & Play Full Description: *"Core diagnostics are free with no subscription; optional Pro / Ask AI upgrades are available via Google Play."* |
| **Contact emails** | Legacy personal Gmail address (`:60,74`). | `support@`, `legal@`, `reports@darksiliconlabs.com`. | Standardize both repos on `support@darksiliconlabs.com` (support/feedback/shops) and `legal@darksiliconlabs.com` (privacy/deletion). |
| **Effective Date & Copyright Year** | Effective `2026-12-22`, Updated `2026-12-27`. | Effective `2026-12-07` (`dist/privacy.html:42`, `terms.html:42`); Footer `© 2026` vs About `Build Date: 2027-01-02`. | Derive footer year from `build_date[:4]` (or `2026–2027`) in `build.py:39`, and update `effective_date` in `config.darksiliconlabs.json` when publishing the updated policy. |

*(Note on `obd2-pro-link-android/index.html`: Contains `<meta name="robots" content="noindex">` on line 6, which correctly prevents SEO duplication with `darksiliconlabs.com/obd-clinic/`. Once `darksiliconlabs.com/obd-clinic/` is live, consider adding a link to `https://darksiliconlabs.com/obd-clinic/` there too.)*

---

## 2. Google Play Store Metadata & Policy Audit (`launch-kit/02-play-store-listing.md`)

### 2.1 Character Limits & Structural Compliance
- **App Title (`:10`):** `OBD Clinic: Car Health & Scan` — **29 / 30 chars** (PASS).
- **Short Description (`:18`):** `Plain-English Check Engine Light help, multi-ECU scan & auto drive recorder.` — **76 / 80 chars** (PASS).
- **Full Description (`:27-68`):** **3,788 / 4,000 chars** (PASS).
- **What's New (`:93-101`):** **487 / 500 chars** with `v5.10.11` (PASS).
- **Competitor App Names Check:** **PASS** — Zero mentions of `Torque`, `BlueDriver`, `Carly`, `Fixd`, `Car Scanner`, `AutoZone`, or `Dr. Prius` anywhere in Play Store metadata (`02-play-store-listing.md`). Hardware mentions (`Vgate iCar Pro BLE`, `OBDLink MX+/CX`, `ELM327` on `:65`, `:118`) are strictly nominative accessory compatibility references.
- **Health/Safety Disclaimers & Keyword Stuffing:** **PASS** — Line `67` includes a clear informational/driving-safety/flashing-CEL disclaimer; copy is natural, well-structured, and free of keyword stuffing or unattributed user quotes.

### 2.2 Policy Risks & Concrete Fixes
1. **[BLOCKER] Data Safety & Account Deletion Alignment (`02-play-store-listing.md:70-86`):** See Section 1.1 & 1.2 above — update `obd2-pro-link-android/docs/play-data-safety.md`, publish `darksiliconlabs.com/obd-clinic/privacy.html#delete-account`, and update Play Console Data Safety before publishing.
2. **[MEDIUM] Currency/Price String (`~$25`) in Full Description & Screenshot 1 (`02-play-store-listing.md:29,112`):**
   - Google Play's Metadata Policy prohibits pricing/promotional price text in screenshots and can trigger automated rejections or locale confusion (non-USD markets) when `$` prices appear in store copy.
   - **Fix:** Replace `standard ~$25 Bluetooth OBD2 adapter (sold separately)` (`:29`) with `standard Bluetooth OBD2 adapter (sold separately)`, and remove `~$25` from Screenshot 1's subtle cue (`:112`).
3. **[MEDIUM] `"Free"` Claim + Competing Platform Reference (`"no iOS Safari"`) + Omitted IAP Disclosure (`02-play-store-listing.md:56`):**
   - Line `56` says *"Free Chrome/Edge Web Bluetooth companion on Windows, macOS, Linux, and Chromebook (BLE adapters; no iOS Safari)"*. Mentioning `iOS` / `Safari` in Google Play metadata can occasionally trigger Play metadata review flags, and claiming `"Free"` / `"no forced subscriptions"` without mentioning optional Pro / Ask AI Google Play Billing upgrades (declared in Data Safety `:84`) can look inconsistent to reviewers.
   - **Fix:** Change `:56` to *"Companion Chrome/Edge Web Bluetooth web app on desktop (Windows, macOS, Linux, Chromebook; BLE adapters)."* and add *"Core diagnostics require no subscription; optional Pro and Ask AI upgrades are available via Google Play."*

---

## 3. Patent Guardrail Deep Audit (Innova / CarMD Patents — Issue #5)

**Rule checked:** Never rank, score, or count fixes; never learn fixes from owner/user repairs; never predict failures by mileage. Possible causes must always be one general list in **alphabetical order** with typical repair price ranges.

- **`dist/index.html`, `dist/privacy.html`, `dist/terms.html`:** **CLEAN** (zero patent-risky phrases).
- **`dist/obd-clinic/index.html`:** **COMPLIANT** — consistently states *"alphabetical possible causes with typical repair price ranges"* (`:41,69,85,377`).
  - **[LOW] Hardening opportunity (`:129`):** *"never pushes fake ranked-fix gimmicks."* While negated, replacing `ranked-fix gimmicks` with `single-part "magic fix" gimmicks` avoids even negated patent terminology in public HTML.
- **`launch-kit/02-play-store-listing.md`:** **100% CLEAN** (zero hits).
- **`launch-kit/03-reddit-and-forum-posts.md`:** **COMPLIANT** — all occurrences (`:135`, `:430`, `:438`, `:518`) are explicitly negated (*`no "AI ranked #1 fix" gimmick`*, *`zero "ranked fix" gimmicks`*, *`No fake "99% likely fix" rankings`*).
  - **[LOW] Hardening opportunity:** Optionally rephrase negated `"ranked fix"` / `"99% likely fix"` lines (`:135,430,438`) to `"single-part 'guaranteed fix' gimmicks"` so no automated patent-keyword scanner flags them out of context.
- **`build.py:766-768` (`patent_pat`):** **[MEDIUM] Regex coverage gap** — currently only matches `ranks? most likely`, `most likely fix`, `likely fixes`, `predicts? (repairs?|failures?) by mileage`, `learns? from repairs?`.
  - **Concrete Fix:** Expand `patent_pat` in `build.py` to also catch:
    ```python
    patent_pat = re.compile(
        r"ranks?\s+(?:most\s+likely|fixes?|repairs?)|most\s+(?:likely|common)\s+fix(?:es)?|"
        r"likely\s+fix(?:es)?|top\s+fix(?:es)?|verified\s+fix(?:es)?|"
        r"fix\s+probabilit|repair\s+scor|mileage[- ]based\s+(?:failure|repair|predict)|"
        r"predicts?\s+(?:repairs?|failures?)\s+by\s+mileage|learns?\s+from\s+(?:user\s+|owner\s+)?repairs?|"
        r"crowdsourced\s+(?:fix|repair)",
        re.IGNORECASE,
    )
    ```

---

## 4. Technical SEO & Social Share Audit

### 4.1 [HIGH] `og:image` & `twitter:image` Point to `.svg` Instead of `.png`
- **Citations:** `build.py:44-50`, `dist/index.html:12,14`, `dist/obd-clinic/index.html:12,14`, `dist/privacy.html:12,14`, `dist/terms.html:12,14`.
- **Problem:** `https://darksiliconlabs.com/assets/og-card.svg` is an SVG. **X (Twitter), Reddit, Discord, Facebook, LinkedIn, Slack, and iMessage do not render SVG social preview images** — link shares during Waves 1–3 will show a blank/broken card.
- **Concrete Fix:**
  1. Rasterize `templates/assets/og-card.svg` (`1200×630`) to `templates/assets/og-card.png` (losslessly compressed PNG, <200 KB) and ship it in `dist/assets/og-card.png`.
  2. Update `build.py:44-51` to emit:
     ```html
     <meta property="og:site_name" content="Dark Silicon Labs">
     <meta property="og:url" content="https://darksiliconlabs.com/...">
     <meta property="og:image" content="https://darksiliconlabs.com/assets/og-card.png">
     <meta property="og:image:type" content="image/png">
     <meta property="og:image:width" content="1200">
     <meta property="og:image:height" content="630">
     <meta property="og:image:alt" content="OBD Clinic by Dark Silicon Labs — Plain-English Car Diagnostics">
     <meta name="twitter:card" content="summary_large_image">
     <meta name="twitter:title" content="...">
     <meta name="twitter:description" content="...">
     <meta name="twitter:image" content="https://darksiliconlabs.com/assets/og-card.png">
     ```

### 4.2 [HIGH] Missing `<link rel="canonical">` & Internal `/index.html` vs `/` Split
- **Citations:** `build.py:66-76`, `dist/index.html:27`, `dist/obd-clinic/index.html:27`, `dist/sitemap.xml:4`.
- **Problem:** None of the 4 pages emit `<link rel="canonical">`. Meanwhile, `sitemap.xml` declares `https://darksiliconlabs.com/`, but nav links point to `index.html` / `../index.html` (`dist/index.html:27`, `dist/obd-clinic/index.html:27`), splitting canonical signals.
- **Concrete Fix:** Pass `canonical_path` (e.g., `"/"`, `"/obd-clinic/"`, `"/privacy.html"`, `"/terms.html"`) to `shell_page()` in `build.py`, emit `<link rel="canonical" href="https://{domain}{canonical_path}">` and matching `og:url`, and change Home nav links to `./` (or `/`) and `../` instead of `index.html`.

### 4.3 [MEDIUM] Missing JSON-LD Structured Data (`Organization`, `SoftwareApplication`, `FAQPage`)
- **Citations:** `dist/index.html`, `dist/obd-clinic/index.html`.
- **Note on CSP:** `script-src 'self'` does **not** block `<script type="application/ld+json">` because JSON-LD is non-executable metadata.
- **Concrete Fix:** Emit JSON-LD blocks from `build.py`:
  - **`dist/index.html`:** `Organization` schema (`name`, `url`, `logo`, `sameAs: ["https://github.com/darksiliconlabs"]`, `contactPoint` with `support@darksiliconlabs.com`).
  - **`dist/obd-clinic/index.html`:**
    1. `SoftwareApplication` (`name: "OBD Clinic"`, `applicationCategory: "UtilitiesApplication"`, `operatingSystem: "Android 7.0+, Web Bluetooth (Chrome, Edge)"`, `offers: {"@type": "Offer", "price": "0", "priceCurrency": "USD"}`, `publisher: "Dark Silicon Labs"`).
    2. `FAQPage` generated from the 13 `<details class="faq-item">` Q&As on `obd-clinic/index.html` so Google can surface FAQ rich snippets and keep structured data 100% synchronized with visible copy.

### 4.4 [MEDIUM] Duplicate `<meta name="description">` & Suboptimal `<title>` Tags
- **Citations:**
  - `dist/privacy.html:8` & `dist/terms.html:8` (`build.py:725,758`): Both fall back to the homepage tagline.
  - `dist/index.html:15`: `<title>Home — Dark Silicon Labs</title>` leads with `"Home"`.
  - `dist/obd-clinic/index.html:15`: `<title>OBD Clinic — Dark Silicon Labs</title>` omits key search terms (`OBD2`, `Car Diagnostics`, `Android`).
- **Concrete Fix:**
  - `index.html`: `<title>Dark Silicon Labs — Privacy-First Diagnostics &amp; Utility Software</title>`
  - `obd-clinic/index.html`: `<title>OBD Clinic — Plain-English OBD2 Car Diagnostics (Android &amp; Web)</title>`
  - `privacy.html`: `description="Privacy Policy for Dark Silicon Labs websites and local-first software — zero ads, zero trackers, and transparent opt-in data handling."`
  - `terms.html`: `description="Terms of Service for Dark Silicon Labs websites and applications, including automotive diagnostic and informational tool disclaimers."`

### 4.5 [LOW] `sitemap.xml`, `robots.txt` & Relative Link Consistency
- `dist/robots.txt:1-4`: Valid (`Allow: /` + `Sitemap:` directive).
- `dist/sitemap.xml:1-23`: Valid XML, covers all 4 current pages.
  - **Fix:** Add `<lastmod>{cfg['build_date']}</lastmod>` per URL in `build.py:846`, and add `https://darksiliconlabs.com/obd-clinic/privacy.html` once created.
- `dist/index.html:92`: Uses root-relative `href="/obd-clinic/"` while line `55` uses `href="obd-clinic/"` (`config.darksiliconlabs.json:27`). Standardize to `obd-clinic/` for clean local/subpath preview parity.

---

## 5. Prioritized Pre-Launch Fix Checklist

- [ ] **P0 (Blocker):** Create `dist/obd-clinic/privacy.html` (via `build.py`) with `#delete-account` anchor, full Supabase/Gemini/Resend/NHTSA/30-day-trim/retention disclosures, and studio emails; link it from `dist/privacy.html` and `dist/obd-clinic/index.html`.
- [ ] **P0 (Blocker):** In `obd2-pro-link-android` (separate PR), update `privacy.html` (remove the legacy personal Gmail address & legacy personal `github.io` URLs, add 30-day trim) and update `docs/play-data-safety.md` + Play Console Data Safety form (OAuth in-app account creation/deletion, `Settings → App`, Health Checks / Shop Name / Platform Discovery / Car Files).
- [ ] **P0 (Blocker):** Replace `reports@darksiliconlabs.com` beta-feedback mailtos on `dist/obd-clinic/index.html` with `support@darksiliconlabs.com`.
- [ ] **P0 (Blocker):** Tighten `build.py` `placeholder_pat` to reject `{{...}}` tokens in production builds, and populate live URLs before merging to `main`.
- [ ] **P1 (High):** Generate `templates/assets/og-card.png` (`1200×630`) and switch `og:image` / `twitter:image` from `.svg` to `.png` with width/height/alt + `og:url` + `<link rel="canonical">`.
- [ ] **P1 (High):** Add optional Pro / Ask AI Google Play Billing disclosure + Gate 4 email-digest caveat + post-deletion retention note to `obd-clinic/index.html` (and IAP disclosure to `02-play-store-listing.md`).
- [ ] **P2 (Medium):** Clean Play metadata (`02-play-store-listing.md`: drop `~$25` from copy/Screenshot 1, drop `no iOS Safari`, clarify free core vs optional IAPs), add `Organization` / `SoftwareApplication` / `FAQPage` JSON-LD, unique legal meta descriptions, improved `<title>` tags, `<lastmod>` in `sitemap.xml`, dynamic copyright year, and expanded `patent_pat` regex in `build.py`.
