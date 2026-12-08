# Dark Silicon Labs

Source for https://darksiliconlabs.com : the studio home page, Privacy Policy and Terms of Service.
A static site with no cookies, no analytics and no third-party scripts, built by `build.py` and deployed to
GitHub Pages by `.github/workflows/deploy.yml`.

    python3 test_build.py
    python3 build.py config.darksiliconlabs.json --out dist

Started from the BIZ-09 template in the Business & Entity Setup project (v1.1 by Gemini, v1.2 by Claude, v1.2.1 CSP/test fixes by Gemini).
The Privacy Policy and Terms are starting templates: have a lawyer review them before any paid feature launches.
