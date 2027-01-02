# 08 — 15-Minute Launch Day Command Sheet (OBD Clinic)

Single-page execution runbook to take **OBD Clinic** (`com.dmitry.obd2prolink`) and **Dark Silicon Labs** (`darksiliconlabs.com`) from pre-launch lockdown to live Closed Beta + social launch in **15 minutes** with zero guesswork.

> **Prerequisite (Gate 0):** Confirm all hardening PRs are merged on `obd2-pro-link-android` (`edge_security_test.js`, `guard_test.js`, `vault_test.js`, `public_files_test.js`, Kotlin `SignalTest`/`ProtocolTest` green) and check **Play Console → Publishing overview** before pushing any new Closed Testing build so an in-progress review is not cancelled.

---

## Non-Negotiable Guardrails (Check Before Every Click & Paste)

- **Zero personal identity leaks:** Never paste any personal name, personal email address, personal GitHub handle, or personal `github.io` URL anywhere (the only immutable exception is the Android Play package ID `com.dmitry.obd2prolink`).
- **Exact contact emails:**
  - Support, beta feedback, Android 6.0 APK requests & Shop Accounts: `support@darksiliconlabs.com`
  - Privacy / legal / data deletion: `legal@darksiliconlabs.com`
  - Automated Gate 4 email digests (**outbound-only — never list as inbound**): `reports@darksiliconlabs.com`
- **100% patent-safe copy:** Always say *plain-English explanations*, *alphabetical possible causes with typical repair price ranges*, and *official NHTSA safety recalls & owner complaints*. **Never** claim ranked, scored, or counted repairs, or mileage-based failure predictions.
- **Accurate boundaries:** Privacy-first **closed-source** (never open-source / never post to `r/fossdroid`), **read-only** multi-ECU scans + standard DTC clearing (no ECU coding/flashing), **Bluetooth Classic/BLE** adapters only (no Wi-Fi), and never write `"LLC"` until formal filing is complete.

---

## Step 1 (2 min) — Deploy Locked-Down Supabase Functions & Verify IP Rate Limit

Deploy the three rate-limited Edge Functions (`ask-ai`, `log-upload`, `email-reports`) from the Android repo. Legacy JWT verification stays **off** (`--no-verify-jwt`) because these endpoints validate requests themselves and are called with the publishable key.

### 1.1 Deploy Functions
```bash
cd /home/ds/Projects/obd2-pro-link-android
# One-time if not already linked in this shell:
# supabase login && supabase link --project-ref <PROJECT_REF>   # see supabase/README.md for ref
supabase functions deploy ask-ai log-upload email-reports --no-verify-jwt
```

### 1.2 Zero-Side-Effect IP Rate-Limit Smoke Test (15 sec)
Send 6 `register` calls to `log-upload` **without** `consent_version` so nothing is written to the database. Calls `1–5` must return HTTP `403` (`no consent recorded`), and call `6` must return HTTP `429` (`rate limited`) via `take_call()`:

```bash
PROJECT_REF="<PROJECT_REF>"   # from /home/ds/Projects/obd2-pro-link-android/supabase/README.md
for i in 1 2 3 4 5 6; do
  code=$(curl -s -o /tmp/rl.out -w "%{http_code}" \
    -X POST "https://${PROJECT_REF}.supabase.co/functions/v1/log-upload" \
    -H "Content-Type: application/json" \
    -d '{"action":"register","install_id":"00000000-0000-4000-8000-000000000000"}')
  echo "Call $i -> HTTP $code : $(cat /tmp/rl.out)"
done
rm -f /tmp/rl.out
```

- **Expected output:** Calls `1–5` → `HTTP 403 : {"error":"no consent recorded"}`; Call `6` → `HTTP 429 : {"error":"rate limited"}`.
- **Dashboard sanity check (optional):** Confirm `fix_vin_names` is gone and no unexpected `500` errors appear in Supabase → Edge Functions → Logs.

---

## Step 2 (3 min) — Google Group & Play Closed Testing Setup

### 2.1 Create the Public-Join Google Group
1. Open `https://groups.google.com/` → click **Create group**.
2. **Group name:** `OBD Clinic Beta Testers`
3. **Group email:** `obd-clinic-beta@googlegroups.com`
4. **Privacy / Access settings:**
   - **Who can search for group:** `Anyone on the web`
   - **Who can join group:** `Anyone on the web can join`
   - **Who can view conversations:** `Anyone on the web` (or `Group members`)
   - **Who can post:** `Group members`
5. Click **Create group**. Your live Google Group URL is:
   `https://groups.google.com/g/obd-clinic-beta`

### 2.2 Authorize the Group in Google Play Console
1. Open **Google Play Console** → select **OBD Clinic** (`com.dmitry.obd2prolink`).
2. Go to **Testing → Closed testing → Manage track → Testers**.
3. Switch tester list type to **Google Groups** → enter `obd-clinic-beta@googlegroups.com` → click **Save** (and **Save changes** at the bottom).
4. Under **How testers join your test**, copy the **Join on the web** opt-in URL (format: `https://play.google.com/apps/testing/com.dmitry.obd2prolink`).

### 2.3 Pin the Welcome Post (+ Wire Feedback Form)
1. *(Optional, 30 sec)* Create the 6-question Google Form from [07-tester-onboarding-and-social-captions.md](./07-tester-onboarding-and-social-captions.md) (Section 2) and copy its short share link as your `{{FEEDBACK_URL}}` (or use `https://darksiliconlabs.com/obd-clinic/#feedback`).
2. Inside `https://groups.google.com/g/obd-clinic-beta`, click **New conversation**.
3. Copy-paste the **Google Group Pinned Welcome Post** from:
   `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/07-tester-onboarding-and-social-captions.md` (**Section 1**).
4. Replace `{{PLAY_OPTIN_URL}}` and `{{FEEDBACK_URL}}` with your live URLs, post it, then click the topic's `⋮` menu → **Pin topic**.

---

## Step 3 (2 min) — Flip `darksiliconlabs.com` from Early-Access Fallback to Live Beta Links

### 3.1 Edit the 3 Live Keys in `config.darksiliconlabs.json`
Open `/home/ds/Projects/darksiliconlabs.github.io/config.darksiliconlabs.json` and replace the 3 `{{...}}` placeholders inside `"obd_clinic"`:

```json
  "obd_clinic": {
    "google_group_url": "https://groups.google.com/g/obd-clinic-beta",
    "play_optin_url": "https://play.google.com/apps/testing/com.dmitry.obd2prolink",
    "web_app_url": "https://app.darksiliconlabs.com/web/app.html",
    "reports_email": "reports@darksiliconlabs.com"
  }
```

> **Optional `app.darksiliconlabs.com` DNS Note:** Inspecting `/home/ds/Projects/darksiliconlabs.github.io/cloudflare/darksiliconlabs.com.json`, the zone currently defines `A` records for `darksiliconlabs.com` and `CNAME` records for `www.darksiliconlabs.com` and `status.darksiliconlabs.com` (all `proxied: false` → `darksiliconlabs.github.io`), with **no `app` record yet**.
> - If you want the Web Bluetooth companion served at `https://app.darksiliconlabs.com/web/app.html`, add a `CNAME` entry (`"name": "app.darksiliconlabs.com"`, `"content": "<target-host>"`, `"proxied": false`) to `cloudflare/darksiliconlabs.com.json` and deploy via the Cloudflare workflow, then configure that custom domain on the web host.
> - Never use a personal `github.io` URL for `web_app_url` (both `build.py` and `test_build.py` intentionally block personal `github.io` leaks).

### 3.2 Strict Placeholder Verification, Tests & Push
```bash
cd /home/ds/Projects/darksiliconlabs.github.io
python3 build.py config.darksiliconlabs.json --out dist --strict-placeholders
python3 test_build.py
git add config.darksiliconlabs.json
git commit -m "chore: wire live Closed Beta and Web Bluetooth URLs"
git push
```

- Confirm **GitHub Actions → `Build and deploy site`** finishes green.
- **30-second mobile smoke check (Chrome on Android):** Open `https://darksiliconlabs.com/obd-clinic/`, verify both Step 1 (Google Group) and Step 2 (Play Opt-In) buttons open live URLs, and confirm `https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account` scrolls straight to the Account & Data Deletion section.

---

## Step 4 (5 min) — Google Play Console Assets & YouTube Promo Video Upload

### 4.1 Upload Promo Video to YouTube First (2 min)
Upload to `@darksiliconlabs` (or `@obdclinic`) on YouTube Studio:

| Field | Exact File / Value |
| :--- | :--- |
| **Video File (`1920×1080`, `31.5s`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/video/out/obd-clinic-promo-v2-landscape-16x9.mp4` |
| **Custom Thumbnail (`1920×1080`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/video/out/video-thumbnail-16x9.png` |
| **Title, Description, Tags & Pinned Comment** | Copy-paste from `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/07-tester-onboarding-and-social-captions.md` (**Section 4B**) |
| **Play Store Policy Flags (Mandatory)** | Visibility: **`Public`** or **`Unlisted`** (never `Private`) · Monetization/Ads: **OFF** · Audience: **`No, it's not made for kids`** · Age Restriction: **None** · Allow Embedding: **ON** |
| **URL to Copy for Play Console** | Standard watch URL (`https://www.youtube.com/watch?v=VIDEO_ID`) — **never** a `/shorts/` or playlist link |

### 4.2 Upload Store Listing, Graphics & Policy URLs in Play Console (3 min)
In **Google Play Console → OBD Clinic (`com.dmitry.obd2prolink`)**:

1. **Grow → Main store listing:**
   - **App name (≤30 chars), Short description (≤80 chars), Full description (≤4,000 chars):** Copy-paste from `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/02-play-store-listing.md` (**Sections 1–3**).
   - **App icon (`512×512`):** `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/assets/avatar-obd-clinic-512x512.png`
   - **Feature graphic (`1024×500`):** `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/assets/play-feature-graphic-1024x500.png`
   - **Video:** Paste the `https://www.youtube.com/watch?v=...` URL from Step 4.1.
   - **Phone screenshots:** Upload the 8 persona-aligned screenshots listed in `launch-kit/02-play-store-listing.md`.
2. **Policy → App content → Privacy policy:**
   - **Privacy Policy URL:** `https://darksiliconlabs.com/obd-clinic/privacy.html`
3. **Policy → App content → Data safety:**
   - **Delete account URL:** `https://darksiliconlabs.com/obd-clinic/privacy.html#delete-account`
   - Align every toggle (OAuth Google Sign-In, Health Checks, Shop Name, Platform Discovery, Car Files, no Location collected, 30-day synced-drive local trim) with `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/02-play-store-listing.md` (**Section 4**).
4. **Store settings → Contact details:**
   - **Email:** `support@darksiliconlabs.com` · **Website:** `https://darksiliconlabs.com/obd-clinic/`
5. Check **Publishing overview** and submit changes cleanly (confirming no in-progress Closed Testing build review is accidentally cancelled).

---

## Step 5 (3 min) — Social Profile Setup & Wave 1 Day-1 → Day-14 Launch Schedule

### 5.1 Upload Brand Graphics & Promo Videos to Social Profiles
Handles: `@darksiliconlabs` (studio) and `@obdclinic` (product) per [01-brand-and-handles.md](./01-brand-and-handles.md).

| Asset | Exact Local File Path | Where to Upload |
| :--- | :--- | :--- |
| **Profile Banner (`1500×500`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/assets/social-banner-1500x500.png` | X, YouTube banner, Reddit profile banner |
| **Studio Avatar (`512×512`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/assets/avatar-dark-silicon-labs-512x512.png` | `@darksiliconlabs` on X, YouTube, GitHub org |
| **App Avatar (`512×512`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/assets/avatar-obd-clinic-512x512.png` | `@obdclinic` on TikTok, Instagram, YouTube, X |
| **Video 1 — Flagship Vertical (`9:16`, `31.5s`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/video/out/obd-clinic-promo-v2-vertical-9x16.mp4` | YouTube Shorts, TikTok, Instagram Reels (captions: `07`, Section 4A) |
| **Video 2 — Flagship Landscape (`16:9`, `31.5s`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/video/out/obd-clinic-promo-v2-landscape-16x9.mp4` | YouTube standard + Play Store + X pinned launch post (captions: `07`, Section 4A/4B) |
| **Video 3 — Used-Car PPI Vertical (`9:16`, `20.5s`)** | `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/video/out/obd-clinic-used-car-ppi-vertical-9x16.mp4` | YouTube Shorts, TikTok, Instagram Reels, X (captions: `07`, Section 4C) |

### 5.2 Day 1 → Day 14 Wave 1 Execution Schedule (Target: 20–25 Opted-In Testers)
Space Wave 1 Reddit posts **24–48 hours apart** to avoid spam filters on a newer account, and include the **same-Gmail-account + Open in Chrome + 0 idle BLE scans** callout in every post (copy from `/home/ds/Projects/darksiliconlabs.github.io/launch-kit/03-reddit-and-forum-posts.md` with placeholders replaced).

| Day | Channel / Action | Source Copy & Goal |
| :--- | :--- | :--- |
| **Day 1** | **Reddit `r/AndroidClosedTesting`** + **X pinned launch post** (attach Video 2) + **Shorts/Reels/TikTok** (Video 1) | `03-reddit-and-forum-posts.md` (Wave 1 #1) & `07` (Section 4A). Actively do test-for-test swaps and honor every swap for 14+ days. |
| **Day 1 (evening)** | **Google Group — Post 1 (Day 1 Check-In)** | `07-tester-onboarding-and-social-captions.md` (Section 3, Post 1). Welcomes first wave and reinforces the 60-second adapter-less test. |
| **Day 2 (24h+ later)** | **Reddit `r/TestersCommunity`** | `03-reddit-and-forum-posts.md` (Wave 1 #2). Second closed-testing wave; keep test-for-test replies prompt. |
| **Day 3 (24–48h later)** | **Reddit `r/alphaandbetausers`** + **Shorts/Reels/TikTok/X** (Video 3 — Used-Car PPI) | `03-reddit-and-forum-posts.md` (Wave 1 #3, 1 link in body, highlights zero-install Chrome/Edge Web Bluetooth) & `07` (Section 4C). |
| **Day 4** | **Play Console tester-count check** | If opted-in count is `< 20`, do 5–10 additional test-for-test swaps in `r/AndroidClosedTesting` to maintain a churn buffer above Google's 12-tester minimum. |
| **Day 5** | **Google Group — Post 2 (Day 5 Retention Ping)** | `07-tester-onboarding-and-social-captions.md` (Section 3, Post 2). Fill in 1–2 real fixes/observations so testers briefly reopen the app during Week 1. |
| **Days 6–10** | **Monitor & triage** | Watch Play Console crashes/ANRs, Supabase Edge Function logs (`take_call()`, `ask-ai`, `log-upload`, `health-check`), and `support@darksiliconlabs.com`. Ship at most 1–2 high-value bugfixes (check **Publishing overview** first). |
| **Day 11** | **Google Group — Post 3 (Day 11 Final-Stretch Ping)** | `07-tester-onboarding-and-social-captions.md` (Section 3, Post 3). Reminds testers to reopen once in Week 2 and stay installed through **Day 15+**. |
| **Day 14–15** | **Gate 2 Exit → Apply for Play Production & Start Wave 2** | Confirm Play Console shows **12+ testers for 14 continuous days**, submit Production access questionnaire, then begin staggered Wave 2 (`r/obd2`, `r/hybrids`, XDA) per [04-launch-sequence.md](./04-launch-sequence.md). |
