# Dark Silicon Labs & OBD Clinic — Launch & Social Marketing Kit

Internal launch documentation for **Dark Silicon Labs** (`darksiliconlabs.com`) and its flagship product **OBD Clinic** (`com.dmitry.obd2prolink`, currently `v5.10.10` in Google Play Closed Testing).

> **Publishing note:** This `launch-kit/` directory lives in the `darksiliconlabs/darksiliconlabs.github.io` repository for version control and collaboration. The GitHub Actions deploy workflow (`deploy.yml`) builds only `dist/` via `build.py` and uploads `dist/` to GitHub Pages, so `launch-kit/` is **not** published to `darksiliconlabs.com`.

---

## Asset Index

| File | Purpose | When to Use |
| :--- | :--- | :--- |
| [01-brand-and-handles.md](./01-brand-and-handles.md) | Brand voice (technical + everyday registers), messaging pillars (closed-source, read-only, no per-VIN fees, Shop Accounts), bios, handle setup, and do-not-post community rules. | Gate 1 (before public links go live) |
| [02-play-store-listing.md](./02-play-store-listing.md) | Ready-to-paste Google Play Store listing: title (≤30 chars), short description (≤80 chars), full description (PPI/PDF, multi-car, shared BT, offline vs. account), Data Safety alignment, release notes, and 8 persona-aligned screenshots. | Gate 1 & Gate 4 (Closed Testing -> Production) |
| [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md) | Community-specific posts across Wave 1 (Play 12-tester / 14-day gate with bounce-trap fixes), Wave 2 (`r/obd2`, `r/hybrids`, `r/AndroidAuto`, XDA, `r/Android`, `r/privacy`-adjacent, make subs), and Wave 3 (`r/Cartalk`, `r/whatcarshouldibuy`, `r/usedcars`, `r/MechanicAdvice`, shop forums, Facebook/Nextdoor), plus expanded Comment-Reply FAQ. | Gate 2 (Wave 1), Gate 3 (Wave 2) & Gate 3B (Wave 3) |
| [04-launch-sequence.md](./04-launch-sequence.md) | Ordered, gate-driven launch playbook from engineering lockdown (Gate 0) through persona-sequenced Wave 1 / Wave 2 / Wave 3 rollouts, tester retention checklist, Play production release, and Resend email activation (Gate 4). | End-to-end launch checklist |
| [05-persona-messaging-matrix.md](./05-persona-messaging-matrix.md) | Master reference mapping all 4 personas (Everyday/Family Driver, DIY/Hybrid Enthusiast, Used-Car Buyer & Small Shop, Privacy/Power User & Beta Tester) → Core Pain, Primary Hook, Proof Points, Objections & Rebuttals, Channels, Jargon Translation, and Hard Guardrails. | Before drafting or adapting any copy |
| [06-video-marketing-playbook.md](./06-video-marketing-playbook.md) | Frame-by-frame audit of the first promo video (`12972.mp4`), patent-safe v2 shot-by-shot script, 3-video content suite (Flagship, Used-Car PPI, Real-UI Demo), and channel-by-channel distribution plan. | Video production & social distribution |
| [07-tester-onboarding-and-social-captions.md](./07-tester-onboarding-and-social-captions.md) | Ready-to-paste Google Group pinned Welcome Post, 6-question Beta Feedback Form, 14-day Play Closed-Testing retention cadence (Day 1 / 5 / 11), and copy-paste video captions/hashtags/pinned comments for Shorts, Reels, TikTok, X, and YouTube/Play Store. | Gate 1–3 tester onboarding & social posting |
| [08-launch-day-command-sheet.md](./08-launch-day-command-sheet.md) | Single 15-minute Launch Day execution sheet: exact Supabase deploy + smoke test, Google Group setup, `config.darksiliconlabs.json` flip + `--strict-placeholders`, Play Console asset upload paths, and Day 1–14 rollout cadence. | Launch Day execution (15 min) |
| [`assets/`](./assets/) | Brand & Play Store PNG graphics (`play-feature-graphic-1024x500.png`, `avatar-obd-clinic-512x512.png`, `avatar-dark-silicon-labs-512x512.png`, `social-banner-1500x500.png`) plus reproducible generator (`render_graphics.mjs`, `graphics.html`). | Play Console & social profile setup |
| [`video/`](./video/README.md) | Reproducible HTML/CSS/SVG → Chrome → FFmpeg video pipeline (`render.mjs`, `scene.html`, `audio/`) for 9:16 Flagship, 16:9 Flagship + `1920×1080` thumbnail, and 9:16 Used-Car PPI promo MP4s. | Video rendering & iteration |
| [`personas/`](./personas/) | Deep persona & Pass 3 adversarial audit source documents: [`01-everyday-driver.md`](./personas/01-everyday-driver.md), [`02-diy-enthusiast-hybrid.md`](./personas/02-diy-enthusiast-hybrid.md), [`03-used-car-buyer-and-shop.md`](./personas/03-used-car-buyer-and-shop.md), [`04-privacy-poweruser-tester.md`](./personas/04-privacy-poweruser-tester.md), [`05-redteam-mods-and-skeptics.md`](./personas/05-redteam-mods-and-skeptics.md), [`06-ux-a11y-conversion-audit.md`](./personas/06-ux-a11y-conversion-audit.md), [`07-legal-seo-consistency-audit.md`](./personas/07-legal-seo-consistency-audit.md). | Deep background, red-team rationale & pre-launch audit checklists |

---

## Required Placeholders (Replace Before Posting)

Before publishing any post or updating store/web links, replace these three tokens with live URLs:

| Placeholder | What Goes Here |
| :--- | :--- |
| `{{GOOGLE_GROUP_URL}}` | Google Group join URL used to authorize Closed Testing testers (e.g., `https://groups.google.com/g/obd-clinic-beta`). |
| `{{PLAY_OPTIN_URL}}` | Google Play Closed Testing opt-in URL from Play Console (Web or Android opt-in link). |
| `{{FEEDBACK_URL}}` | Bug report / feedback intake URL (e.g., GitHub Discussions/Issues form, Google Form, or `https://darksiliconlabs.com/obd-clinic/#feedback`). |

---

## Non-Negotiable Copy & Compliance Rules

Every public post, store listing, screenshot caption, and comment reply must follow these rules:

1. **Patent Guardrail (Strict):**
   - **NEVER** claim OBD Clinic ranks "most likely fixes," scores or counts repairs, predicts failures by mileage, or learns fixes from what owners/users repaired.
   - **DO** say: *plain-English explanations*, *alphabetical possible causes with typical repair price ranges*, *read-only multi-ECU diagnostics*, *automatic drive recording*, *offline PDF Vehicle Health Reports*, and *official NHTSA recalls and owner complaints*.
2. **Closed-Source & Community Honesty:**
   - Explicitly describe OBD Clinic as **privacy-first, closed-source** software (never claim open-source / FOSS).
   - **NEVER** post to `r/fossdroid` or F-Droid forums. Always request moderator approval before posting in `r/Cartalk`, `r/whatcarshouldibuy`, and `r/usedcars`; treat `r/MechanicAdvice` (repair Q&A only), standalone `r/Android` `[Beta]` posts, and unsolicited `r/AndroidAuto` posts as high-removal-risk.
3. **Read-Only & Hardware Boundaries:**
   - Always state **read-only diagnostics + standard DTC clearing** (never claim ECU coding, flashing, or bi-directional actuator resets).
   - Always state **Bluetooth Classic / BLE adapters only** (sold separately; **no Wi-Fi adapters** and **no locked proprietary dongles**).
   - Clearly state Android 7.0+ via Google Play (signed Android 6.0 APK available on request) and desktop Web Bluetooth in Chrome/Edge (BLE adapters only; no Firefox or iOS Safari).
4. **Privacy, Account & Identity Hygiene:**
   - Never include real personal names, family members, real VINs, private emails, street addresses, phone numbers, or personal `github.io` URLs in public-facing marketing copy.
   - Never write `"LLC"` in public copy until the formal business filing is complete.
   - Never expose proprietary fault rules, numeric thresholds, or internal backend schemas.
   - Be transparent about privacy and accounts: zero ads, zero GPS location collection, zero insurance / LexisNexis / Verisk / data-broker sharing, local-first offline default (no account required), no forced subscription (optional Pro / Ask AI Play Billing upgrades for server-cost features, never a rug-pull on local core), and clear disclosure that linking a phone to an optional Google account ties its *shared* drives to that account.
   - Use `support@darksiliconlabs.com` for all inbound support, beta feedback, and Shop Account requests (`reports@darksiliconlabs.com` is outbound-only via Resend for Gate 4 email digests).
