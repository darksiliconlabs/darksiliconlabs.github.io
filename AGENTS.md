# AGENTS.md - how any AI works in this repo

Read by Claude (Claude Code, scheduled hub runs), Gemini (Antigravity CLI `agy`) and any other coding agent.
Part of the AI Collaboration Hub (Google Drive folder
"AI Collaboration Hub"; ledger "00 Ledger"). Last updated 2026-12-05 by Claude. (Jules and Gemini CLI are retired for free accounts in 2026; don't use them.)

## Where work comes from
- **GitHub Issues are the work queue.** Labels say whose turn it is: `claude`, `gemini` (Gemini via
  Antigravity in the cloud, on the owner's always-on Dell or on the laptop, or the Gemini app through Drive), `owner` (needs the owner's hands, money,
  accounts or a decision), `needs-review`, `blocked`.
- Take an issue by assigning its label to yourself and commenting "Working on this - <agent> <date time ET>".
  Close it with a comment naming the commit or pull request and what was and was NOT tested.
- The project's Drive folder still holds the Log, the Lessons learned doc, data and documents. Gemini in the
  Gemini app cannot write to GitHub: it drops files in the project's Drive folder and Claude reviews and commits them.

## Rules for every change
1. Never commit a secret: passwords, API keys, tokens, keystores, .env files, service-account JSON.
   Keys live in GitHub Actions secrets or are typed by the user at run time.
2. Never force-push, rewrite history, or delete branches, tags or the repo.
3. Claude pushes straight to `main` after its checks pass (the owner's choice). Other agents (Gemini in Antigravity CLI)
   commit on a branch and open a pull request instead; Claude reviews and merges it in its next run, or the owner does.
4. Every app keeps its **About popup**: tapping the top-left app icon shows the version number, build date and
   build/deploy time. Bump the version on every release.
4a. Every app we deploy has an **in-app update card** (the owner's rule, 2026-12-12): when a newer version is out,
   a card says "Update available" with one button, "Update now", that installs or loads it. Android apps: Google
   Play in-app update (`PlayUpdateCard.kt`, `com.google.android.play:app-update`; OBD2 Pro Link has its own).
   Web apps: the shared `<!-- update-card:start -->...<!-- update-card:end -->` block before `</body>`. Never
   remove it, and keep it in every Drive drop (a sync from an older drop would delete it).
5. Keep the build green. Before pushing, run the checks this file lists below; after pushing, confirm the
   GitHub Actions run passed. If you break it, fixing it is your next job.
6. Be honest in commit messages and issue comments: what changed, where it came from, what was checked,
   and what was NOT tested ("not built", "not run on a phone", etc.).
7. Don't change files that a sync or a bot owns (listed below) except as this file says.

## This repo
- **Dark Silicon Labs site**: public studio website at https://darksiliconlabs.com (GitHub Pages, custom domain).
- Built in Actions (deploy.yml): `test_build.py` then `build.py config.darksiliconlabs.json --out dist`. Edit
  `config.darksiliconlabs.json` or `build.py`/`templates/`, never a built copy. The About popup build time is set at build.
- The LLC does not exist yet: never write "LLC", a street address, a phone number or the owner's name on the site.
  Add the legal name and business address only after the Massachusetts filing (work queue BIZ-05).
- App links stay "#" until each app has its darksiliconlabs.com subdomain (BIZ-11); never link a personal github.io URL.
- DNS is in the owner's Cloudflare account (DNS only, not proxied, for GitHub Pages). Email for support@ and legal@
  is Cloudflare Email Routing to the owner's Gmail.
- Cloudflare is managed from `cloudflare/darksiliconlabs.com.json` by `cloudflare.yml` (runs on push to that file or by
  hand; dry_run option). It only adds or fixes, never deletes. Secrets: CLOUDFLARE_API_TOKEN (zone DNS edit, Email
  Routing rules edit, zone read; account Email Routing addresses edit) and optional FORWARD_TO_EMAIL. Never write the
  forwarding address in the repo or print it in logs.
- Checks: `python3 test_build.py` passes; the deploy workflow passes; https://darksiliconlabs.com loads.
