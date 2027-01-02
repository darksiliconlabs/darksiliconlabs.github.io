# 04 — Ordered Launch Playbook (Gate-Driven)

Each gate must pass its exit criteria before moving to the next gate. Do not skip ahead to Wave 2 community posts before Gate 0 and Gate 1 are green.

---

## Gate 0: Engineering Lockdown Merged (Prerequisite)

**Goal:** Ensure backend endpoints, Bluetooth coexistence, and Kotlin test suites are locked down before inviting external strangers.

- [ ] **Supabase Edge Function rate limits deployed:**
  - `ask-ai`, `log-upload`, and `email-reports` enforce `take_call()` IP rate-limiting (hashed IP / IPv6 `/64` + daily salt).
  - `fix_vin_names` removed from `log-upload`.
  - `tests/edge_security_test.js`, `tests/guard_test.js`, `tests/vault_test.js`, and `tests/public_files_test.js` all pass.
- [ ] **Bluetooth coexistence fix merged:**
  - Paired car stereo detection seeded from bonded devices (`BtFootprint.kt`, `BluetoothTriggerReceiver.kt`, `AppConfig.kt`) so phones paired with a car stereo don't fall back to idle background scanning or earbud-triggered probes.
  - `install_id` SharedPreferences excluded from Android Auto Backup (`backup_rules.xml` / `data_extraction_rules.xml`).
  - Patent guardrail audit clean (no `"likely fixes"` phrasing anywhere in `data/` or `index.html`).
- [ ] **Kotlin CI gate green:**
  - Both `SignalTest.kt` (including `LinkTest.kt` & `TrustTest.kt`) and `ProtocolTest.kt` run automatically on every PR (`pr-check.yml`) and Play release (`build-apk.yml`).
- [ ] **Release build uploaded to Play Closed Testing:**
  - Check Play Console **Publishing overview** first (remember: pushing a new Closed Testing release cancels an in-progress review).
  - Confirm `v5.10.11+` is approved and available on the Closed Testing track.

**Exit criteria:** Hardened APK/AAB is live on Closed Testing and all CI checks are green.

---

## Gate 1: Web Presence, Beta Funnel & Store Listing Ready

**Goal:** Make sure anyone clicking a beta link lands on a credible, privacy-clean studio site and has a frictionless 2-step opt-in path.

- [x] **Already complete:**
  - GitHub org `darksiliconlabs` and repo `darksiliconlabs/darksiliconlabs.github.io` exist.
  - `darksiliconlabs.com` DNS already points to GitHub Pages via Cloudflare (DNS-only).
  - `support@darksiliconlabs.com` and `legal@darksiliconlabs.com` inbound routing active via Cloudflare Email Routing.
- [ ] **Create Google Group & wire live URLs:**
  - Create public-join Google Group (`obd-clinic-beta`) and attach it to Play Console Closed Testing.
  - Set up feedback intake (`{{FEEDBACK_URL}}`).
  - Replace `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{FEEDBACK_URL}}` in the site config and in `launch-kit/03-reddit-and-forum-posts.md`.
- [ ] **Publish updated `darksiliconlabs.com`:**
  - Merge `gemini/obd-clinic-launch-site` into `main` on `darksiliconlabs/darksiliconlabs.github.io`.
  - Confirm GitHub Actions `Build and deploy site` passes (`test_build.py` + `build.py config.darksiliconlabs.json --out dist`).
  - Verify `https://darksiliconlabs.com`, `https://darksiliconlabs.com/obd-clinic/`, and `https://darksiliconlabs.com/privacy.html` load cleanly on desktop and mobile with zero console errors.
- [ ] **Update Google Play Store listing:**
  - Paste title, 80-char short description, full description, Data Safety alignment, and 8 screenshots from [02-play-store-listing.md](./02-play-store-listing.md).
- [ ] **Reserve social handles:**
  - Lock down `@darksiliconlabs` / `@obdclinic` on Reddit, X, and YouTube per [01-brand-and-handles.md](./01-brand-and-handles.md).

**Exit criteria:** End-to-end join flow tested from a fresh browser/device: `darksiliconlabs.com/obd-clinic/` -> Google Group -> Play opt-in -> app installs cleanly.

---

## Gate 2: Wave 1 Tester Recruitment (12+ Testers / 14-Day Play Clock)

**Goal:** Cross Google Play's mandatory **12 opted-in testers for 14 continuous days** threshold with a comfortable buffer (target **20–25 opted-in testers** to absorb churn).

- [ ] **Day 1:** Post Wave 1 drafts from [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md) to:
  1. `r/AndroidClosedTesting` (actively do test-for-test replies)
  2. `r/TestersCommunity`
  3. `r/alphaandbetausers`
- [ ] **Days 2–7 (Retention & Triage):**
  - Reply promptly to every comment and test-for-test partner.
  - Monitor Play Console -> Closed Testing tester count daily; if under 20 opted-in by Day 4, follow up with more test-for-test swaps.
  - Ship at most 1–2 high-value bugfix updates during the 14-day window (checking Publishing overview before each push so reviews aren't reset unnecessarily).
- [ ] **Days 8–14 (Stability):**
  - Post a brief thank-you / changelog note to the Google Group or beta testers so they open the updated build at least once during week 2.
  - Watch Supabase Edge Function logs (`take_call()` limits, `health-check`, `log-upload`, `ask-ai`) for any unexpected errors or abuse patterns.

**Exit criteria:** Play Console confirms **12+ testers continuously opted in for 14 days**, zero critical crashes, and stable backend metrics.

---

## Gate 3: Wave 2 Car-Enthusiast Beta Push & Coverage Tracking

**Goal:** Attract real drivers with diverse OBD2 adapters and vehicle platforms to validate multi-ECU discovery, Bluetooth coexistence, and scanner reliability.

- [ ] **Stagger Wave 2 posts (2–4 days apart)** from [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md):
  1. `r/obd2` (technical OBD2 audience)
  2. `r/hybrids` (hybrid/12V/multi-ECU audience)
  3. `r/AndroidAuto` (Bluetooth coexistence & hands-free recording audience)
  4. XDA Developers (`Android Apps and Games`)
  5. Make-specific communities (`r/Hyundai`, `r/subaru`, `r/f150`) — tailored per sub
  6. `r/Cartalk` — **only after moderator approval**
- [ ] **Track adapter & vehicle coverage:**
  - Review `scanner_speed` / `scanner_drives` views in Supabase for adapter reply latency and `ATCRA` repair effectiveness.
  - Review daily `reading-check` GitHub issues (`reading_check.yml`) for new vehicle platforms and missing standard PIDs.
  - Confirm idle Bluetooth heartbeat fields (`gatt_open == 0`, `scans_active == 0`) remain clean across diverse Android OEMs (Samsung, Pixel, Motorola).
- [ ] **Collect qualitative feedback:**
  - Note recurring onboarding questions and fold answers directly into `darksiliconlabs.com/obd-clinic/` FAQ and in-app help text.

**Exit criteria:** Verified multi-vehicle, multi-adapter stability across real drives, clean `reading-check` triage, and positive tester feedback.

---

## Gate 4: Production Play Store Release & Resend Email Reports Activation

**Goal:** Graduate OBD Clinic to public Google Play Production and turn on automated vehicle email reports.

- [ ] **Apply for Google Play Production access:**
  - Complete Play Console's production readiness questionnaire honestly (summarize what testers found, what fixes were shipped in `v5.10.11+`, and how feedback was collected).
  - Wait for Google Play approval (typically 1–7 days).
- [ ] **Activate Resend for `reports@darksiliconlabs.com`:**
  - Create Resend account and verify `darksiliconlabs.com` domain.
  - Add Resend SPF, DKIM, and DMARC records to `cloudflare/darksiliconlabs.com.json` and deploy via `cloudflare.yml`.
  - Add `RESEND_API_KEY` to Supabase secrets.
  - Run an end-to-end test: opt in from a test device, confirm double opt-in email arrives cleanly (not spam), trigger test report, and verify one-tap unsubscribe works.
  - Confirm daily `obd-monthly-digest` schedule executes cleanly.
- [ ] **Switch public CTAs from "Closed Beta" to "Get it on Google Play":**
  - Update `darksiliconlabs.com/obd-clinic/` CTA buttons from the 2-step Google Group flow to the direct Google Play Store URL.
  - Keep the Beta Google Group open for opt-in early-access testing of future releases.
- [ ] **Post production launch announcement:**
  - Short update on `darksiliconlabs.com`, X (`@darksiliconlabs`), and follow-up comments on active Wave 2 threads thanking beta testers.

**Exit criteria:** OBD Clinic is live on Google Play Production, `darksiliconlabs.com/obd-clinic/` links directly to Play, and `reports@darksiliconlabs.com` delivers verified opt-in reports.
