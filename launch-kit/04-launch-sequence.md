# 04 — Ordered Launch Playbook (Gate-Driven)

Each gate must pass its exit criteria before moving to the next gate. Do not skip ahead to Wave 2 or Wave 3 community posts before Gate 0 and Gate 1 are green. Refer to [05-persona-messaging-matrix.md](./05-persona-messaging-matrix.md) for per-audience positioning and guardrails.

---

## Gate 0: Engineering Lockdown Merged (Prerequisite)

**Goal:** Ensure backend endpoints, shared Bluetooth coexistence, and Kotlin test suites are locked down before inviting external strangers.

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

**Goal:** Make sure anyone clicking a beta link lands on a credible, privacy-clean, persona-aware studio site with a frictionless 2-step opt-in path.

- [x] **Already complete:**
  - GitHub org `darksiliconlabs` and repo `darksiliconlabs/darksiliconlabs.github.io` exist.
  - `darksiliconlabs.com` DNS already points to GitHub Pages via Cloudflare (DNS-only).
  - `support@darksiliconlabs.com` and `legal@darksiliconlabs.com` inbound routing active via Cloudflare Email Routing.
- **Cross-Repo & Production Placeholder Checklist (Gate 0.5 / Gate 1):**
  - **Sync `obd2-pro-link-android` privacy & Data Safety before Production submission *(synced in `obd2-pro-link-android` PR #31 — merge & resubmit Play Console Data Safety form)*:** Updated `docs/play-data-safety.md` and `privacy.html` in `obd2-pro-link-android` PR #31 to match `https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account` — switched Account Creation to OAuth (Google Sign-In) with in-app + web deletion, fixed `Settings → App`, added the 30-day synced-drive local trim note, declared Health Checks / Shop Name / Platform Discovery / Car Files, and removed the legacy personal Gmail address and personal `github.io` URLs. Merge PR #31 and resubmit the Play Console Data Safety form before Production submission.
  - **Run strict placeholder verification before merging to `main`:** Once live `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{WEB_APP_URL}}` values are filled into `config.darksiliconlabs.json`, run `python3 build.py config.darksiliconlabs.json --out dist --strict-placeholders` (and `python3 test_build.py`) to confirm zero unfilled `{{...}}` tokens remain in `dist/`.
- [ ] **Create Google Group & wire live URLs:**
  - Create public-join Google Group (`obd-clinic-beta`) and attach it to Play Console Closed Testing.
  - Set up feedback intake (`{{FEEDBACK_URL}}`) with the structured 5-line bug/adapter template.
  - Replace `{{GOOGLE_GROUP_URL}}`, `{{PLAY_OPTIN_URL}}`, and `{{FEEDBACK_URL}}` in the site config and in [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md).
- [ ] **Publish updated `darksiliconlabs.com`:**
  - Merge `gemini/obd-clinic-launch-site` into `main` on `darksiliconlabs/darksiliconlabs.github.io`.
  - Confirm GitHub Actions `Build and deploy site` passes (`test_build.py` + `build.py config.darksiliconlabs.json --out dist`).
  - Verify `https://darksiliconlabs.com`, `https://darksiliconlabs.com/obd-clinic/`, `https://darksiliconlabs.com/obd-clinic/privacy.html` (including `#delete-account`), and `https://darksiliconlabs.com/privacy.html` load cleanly on desktop and mobile with zero console errors, explicit **privacy-first closed-source** disclosure, Wi-Fi exclusion, Offline vs. Optional Account table, and studio-branded contact emails (zero personal identifiers).
- [ ] **Update Google Play Store listing:**
  - Paste upgraded title, 80-char short description, full description, Data Safety alignment, and 8 persona-aligned screenshots from [02-play-store-listing.md](./02-play-store-listing.md).
- [ ] **Reserve social handles:**
  - Lock down `@darksiliconlabs` / `@obdclinic` on Reddit, X, and YouTube per [01-brand-and-handles.md](./01-brand-and-handles.md).
- [ ] **End-to-end Beta Funnel Stress Test:**
  - Test `darksiliconlabs.com/obd-clinic/` → Google Group → Play opt-in → install on a fresh device.
  - Specifically verify behavior inside the **Reddit/Facebook mobile in-app browser** and on an Android phone with **two Gmail accounts signed in** (confirming the same-account & "Open in Chrome" callouts prevent dead-ends).

**Exit criteria:** End-to-end join flow verified cleanly on mobile (including multi-Gmail & in-app browser checks) and Play listing updated.

---

## Gate 2: Wave 1 — Play 12-Tester / 14-Day Closed Testing Gate (Privacy & Beta Testers)

**Goal:** Cross Google Play's mandatory **12 opted-in testers for 14 continuous days** threshold with a comfortable buffer (target **20–25 opted-in testers** to absorb churn) and high retention.

- [ ] **Days 1–3 (Space Wave 1 posts 24–48h apart to avoid Reddit spam filters on a newer account):** Post Wave 1 drafts from [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md):
  1. **Day 1:** `r/AndroidClosedTesting` (actively do test-for-test replies)
  2. **Day 1–2 (24h+ later):** `r/TestersCommunity`
  3. **Day 3:** `r/alphaandbetausers` (highlighting zero-install Chrome/Edge Web Bluetooth tryout; 1 link in body)
- [ ] **Tester Retention & Bounce-Prevention Checklist:**
  - [ ] Every Wave 1 post includes the **same-Gmail-account** + **tap Join group** + **Open in Chrome** callout.
  - [ ] Every Wave 1 post includes the **60-second adapter-less test checklist** (open app, browse UI/Settings/About, check readability, reopen briefly every few days).
  - [ ] Every Wave 1 post reassures testers of **0 idle background BLE scans / ~0% background battery drain** when unpaired (prevents Day 3–7 uninstalls).
  - [ ] Reply promptly to every comment and honor every test-for-test swap for the full 14+ days.
- [ ] **Days 2–7 (Monitoring & Triage):**
  - Monitor Play Console → Closed Testing tester count daily; if under 20 opted-in by Day 4, follow up with additional test-for-test swaps.
  - Ship at most 1–2 high-value bugfix updates during the 14-day window (checking Play **Publishing overview** before each push so reviews aren't reset unnecessarily).
- [ ] **Days 8–14 (Week-2 Engagement & Stability):**
  - Post a brief Day 8–10 thank-you / changelog note to the Google Group so testers open the updated build at least once during week 2.
  - Watch Supabase Edge Function logs (`take_call()` limits, `health-check`, `log-upload`, `ask-ai`) for any unexpected errors or abuse patterns.

**Exit criteria:** Play Console confirms **12+ testers continuously opted in for 14 days**, zero critical crashes, and stable backend metrics.

---

## Gate 3: Wave 2 — Technical, Enthusiast & Power-User Beta Push

**Goal:** Attract real drivers, DIYers, hybrid owners, and Android power users with diverse adapters and vehicle platforms to validate read-only multi-ECU sweeps, `ATCRA` clone recovery, signal sanity checks, and shared Bluetooth coexistence.

- [ ] **Stagger Wave 2 posts (2–4 days apart; 1 link max outside XDA)** from [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md):
  1. `r/obd2` (technical ELM327 / `ATCRA` / multi-ECU / signal-sanity audience — 1 link)
  2. `r/hybrids` (HV battery, inverter/transaxle temps, 12V sanity checks — dev disclosure in sentence 1, 1 link)
  3. XDA Developers (`Android Apps and Games` — permissions, zero-CDN, closed-source transparency; direct beta links allowed)
  4. `r/AndroidAuto` (**modmail required / high off-topic removal risk** — reframed around wireless-AA Bluetooth coexistence; if mods decline, comment-only)
  5. `r/Android` (**high removal risk for standalone `[Beta]` promo** — Saturday App Appreciation thread or hold until Gate 4 public Play)
  6. Make-specific communities (`r/Hyundai`, `r/subaru`, `r/f150`) — tailored per sub, 1 link
  - *Strict guardrail:* **Never post to `r/fossdroid` or F-Droid forums.** Only use the `r/privacy`-adjacent blurb in allowed recommendation threads.
- [ ] **Track adapter & vehicle coverage (using the 3-line tester report template):**
  - Review `scanner_speed` / `scanner_drives` views in Supabase for adapter reply latency and `ATCRA` repair effectiveness.
  - Review daily `reading-check` GitHub issues (`reading_check.yml`) for new vehicle platforms and missing standard PIDs.
  - Confirm idle Bluetooth heartbeat fields (`gatt_open == 0`, `scans_active == 0`) remain clean across diverse Android OEMs (Samsung, Pixel, Motorola).
- [ ] **Fold recurring questions back into product & docs:**
  - Update `darksiliconlabs.com/obd-clinic/` FAQ and in-app help text for any repeated onboarding or adapter questions.

**Exit criteria:** Verified multi-vehicle, multi-adapter stability across real drives, clean `reading-check` triage, and positive technical feedback.

---

## Gate 3B: Wave 3 — Used-Car Buyers, Everyday/Family Drivers & Small Shops

**Goal:** Expand to high-intent consumer, pre-purchase inspection (PPI), multi-car household, and independent shop audiences once technical stability and onboarding friction are proven smooth.

- [ ] **Stagger Wave 3 posts (2–4 days apart; 1 link max, never pre-type `[Mod-Approved]`)** from [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md):
  1. `r/whatcarshouldibuy` (**mandatory modmail first** — truly app-agnostic 5-minute PPI guide + 1-link disclosure)
  2. `r/usedcars` (**mandatory modmail first** — spotting cleared lights + offline PDF buyer reports + no per-VIN paywalls)
  3. `r/Cartalk` (**mandatory modmail first** — direct everyday Check Engine Light UI-feedback post, no infomercial hook)
  4. Mobile-mechanic & independent shop forums (GarageJournal, ScannerDanner / diagnostic forums, mobile mechanic groups) — *prioritize these over `r/MechanicAdvice`, which is strictly a repair Q&A sub with high removal risk*
  5. `r/MechanicAdvice` (**high removal risk / repair Q&A only** — modmail-only, expect polite decline; fall back to `r/AskAMechanic` / `r/Tools` if allowed)
  6. Facebook Neighborhood / Parent Groups & Nextdoor (zero-jargon family-car post)
- [ ] **Monitor consumer onboarding & Shop Account requests:**
  - Watch `support@darksiliconlabs.com` for adapter-buying questions, Android 6.0 APK requests, and **Shop Account** limit requests.
  - Verify offline PDF Vehicle Health Report generation and multi-car switching feedback across real buyers and shops.

**Exit criteria:** Clean consumer onboarding with low support friction, verified offline PDF / PPI workflow, and ready-to-publish Play Store readiness summary.

---

## Gate 4: Production Play Store Release & Resend Email Reports Activation

**Goal:** Graduate OBD Clinic to public Google Play Production and turn on automated vehicle email reports (including multi-car monthly digests).

- [ ] **Apply for Google Play Production access:**
  - Complete Play Console's production readiness questionnaire honestly (summarize what Wave 1–3 testers found, what fixes shipped in `v5.10.11+`, and how feedback was collected via `{{FEEDBACK_URL}}`).
  - Wait for Google Play approval (typically 1–7 days).
- [ ] **Activate Resend for `reports@darksiliconlabs.com`:**
  - Create Resend account and verify `darksiliconlabs.com` domain.
  - Add Resend SPF, DKIM, and DMARC records to `cloudflare/darksiliconlabs.com.json` and deploy via `cloudflare.yml`.
  - Add `RESEND_API_KEY` to Supabase secrets.
  - Run an end-to-end test: opt in from a test device, confirm double opt-in email arrives cleanly (not spam), trigger test report, and verify one-tap unsubscribe works.
  - Confirm daily `obd-monthly-digest` schedule executes cleanly.
- [ ] **Switch public CTAs from "Closed Beta" to "Get it on Google Play":**
  - Update `darksiliconlabs.com/obd-clinic/` CTA buttons from the 2-step Google Group flow to the direct Google Play Store URL (and remove the "activates at public release" caveat on monthly email reports).
  - Keep the Beta Google Group open for opt-in early-access testing of future releases.
- [ ] **Post production launch announcement:**
  - Short update on `darksiliconlabs.com`, X (`@darksiliconlabs`), and follow-up comments on active Wave 2/3 threads thanking beta testers.

**Exit criteria:** OBD Clinic is live on Google Play Production, `darksiliconlabs.com/obd-clinic/` links directly to Play, and `reports@darksiliconlabs.com` delivers verified opt-in reports.
