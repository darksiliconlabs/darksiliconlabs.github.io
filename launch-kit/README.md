# Dark Silicon Labs & OBD Clinic — Launch & Social Marketing Kit

Internal launch documentation for **Dark Silicon Labs** (`darksiliconlabs.com`) and its flagship product **OBD Clinic** (`com.dmitry.obd2prolink`, currently `v5.10.10` in Google Play Closed Testing).

> **Publishing note:** This `launch-kit/` directory lives in the `darksiliconlabs/darksiliconlabs.github.io` repository for version control and collaboration. The GitHub Actions deploy workflow (`deploy.yml`) builds only `dist/` via `build.py` and uploads `dist/` to GitHub Pages, so `launch-kit/` is **not** published to `darksiliconlabs.com`.

---

## Asset Index

| File | Purpose | When to Use |
| :--- | :--- | :--- |
| [01-brand-and-handles.md](./01-brand-and-handles.md) | Brand voice, taglines, short/long bios, and platform/handle setup checklist (`@darksiliconlabs`, `@obdclinic`, Cloudflare/Resend, Play Console). | Gate 1 (before public links go live) |
| [02-play-store-listing.md](./02-play-store-listing.md) | Ready-to-paste Google Play Store listing: title, 80-char short description, full description, Data Safety talking points, release notes template, and 8-screenshot storyboard. | Gate 1 & Gate 4 (Closed Testing -> Production) |
| [03-reddit-and-forum-posts.md](./03-reddit-and-forum-posts.md) | Community-specific posts for Wave 1 (Play 12-tester / 14-day gate) and Wave 2 (OBD2, car, hybrid, make-specific subreddits & XDA), plus flair notes and comment-reply FAQ. | Gate 2 (Wave 1) & Gate 3 (Wave 2) |
| [04-launch-sequence.md](./04-launch-sequence.md) | Ordered, gate-driven launch playbook from engineering lockdown (Gate 0) through Play production release and Resend email reports activation (Gate 4). | End-to-end launch checklist |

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
   - **DO** say: *plain-English explanations*, *possible causes (alphabetical) with typical cost ranges*, *multi-ECU diagnostics*, *automatic drive recording*, *live vehicle health checks*, and *NHTSA recalls and owner complaints*.
2. **Privacy & Identity Hygiene:**
   - Never include real personal names, family members, private emails, street addresses, phone numbers, or personal `github.io` URLs in public-facing marketing copy.
   - Never write "LLC" in public copy until the formal business filing is complete.
   - Never expose proprietary fault rules, numeric thresholds, or internal backend schemas.
3. **Honest Claims Only:**
   - Clearly state that Android 7.0+ is served via Google Play (Android 6.0 devices require a separate signed APK sideload).
   - Clearly state that the desktop Web Bluetooth version runs in Chrome/Edge on a computer (not iOS Safari).
   - Be transparent about privacy: no ads, no cross-app tracking, no GPS location collection, and all cloud sharing / accounts / email reports are strictly opt-in.
