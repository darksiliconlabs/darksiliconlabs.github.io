# Pass 3 Audit — Accessibility (WCAG AA), Mobile UX & Conversion

**Target repo:** `/home/ds/Projects/darksiliconlabs.github.io` (branch `gemini/obd-clinic-launch-site`, site `v1.4.0`)  
**Audited files:** `build.py`, `templates/styles.css`, `templates/app.js`, `dist/index.html`, `dist/obd-clinic/index.html`, `dist/privacy.html`, `dist/terms.html`  
**Method:** Live headless Chrome (`google-chrome --headless=new` via CDP) DOM, computed-style, bounding-box, keyboard-focus, anchor-scroll, and screenshot audit across **4 pages × 4 viewports** (`1280×800` desktop, `768×1024` tablet, `390×844` mobile, `360×800` narrow mobile).

---

## Executive Summary & Priority Fix List

The site already has an **exceptionally strong color palette** (`0` WCAG AA text contrast failures across all 4 pages; every text pair measures **`>= 7.52:1`**, exceeding WCAG AAA), **zero horizontal page overflow** (`0px` at `360px`–`1280px`), a clean heading hierarchy (`h1 -> h2 -> h3` with zero skipped levels), and a working native `<dialog>` About modal with `Escape` close and focus return.

However, live rendering revealed **9 high-impact UX, conversion, and accessibility defects** that should be fixed before launch:

| Priority | Severity | Issue | Measured Impact |
| :--- | :--- | :--- | :--- |
| **P0** | High (A11y + UX) | **Anchor jumps occluded behind sticky `<header>`** (no `scroll-margin-top`) | Jumping to `#how-it-works` on `390px` mobile lands at `y = 3px` under a `146px` sticky header (**143px occluded — heading 100% hidden**); `65px` occluded on `1280px` desktop. |
| **P0** | High (Mobile UX) | **Sticky mobile `<header>` wraps to 3 rows (`146px` tall)** | Consumes **17.3%** of `390×844` and **18.3%** of `360×800` viewports permanently while scrolling. |
| **P0** | High (A11y) | **Missing skip-to-content link** on all 4 pages | Keyboard/screen-reader users must tab through 7 header controls on every page before reaching `<main>` (which also lacks an `id`). |
| **P0** | High (A11y) | **WCAG 1.4.1 (Use of Color) on inline links** | `a { text-decoration: none; }` leaves inline links `#7dd3fc` against `#9fb0c7` prose at **1.32:1** link-to-text contrast (`< 3.0:1` required when underlines are removed). |
| **P1** | Medium-High (Layout) | **CSS specificity bug: `.wrap` clobbers `main` padding** | `main { padding: 40px 0 64px; }` is overridden by `.wrap { padding: 0 20px; }`, gluing `.hero` flush against `<header>` (`0px` top gap) and `<footer>` (`0px` bottom gap). |
| **P1** | Medium-High (Conversion) | **Scroll fatigue on `/obd-clinic/` (`16.2×`–`18.0×` mobile screens)** | Page is `13,648px` (`390px`) / `14,358px` (`360px`) tall; `#closed-beta` sits **11.8–12.9 viewports down** with no on-page quick-jump anchor nav or "Back to top" control. |
| **P1** | Medium-High (Mobile A11y) | **11 non-inline tap targets `< 44×44px` on mobile** | Footer links are **`19px` tall** (also failing WCAG 2.5.8 `24×24px` minimum); header nav links are `34.5px` tall; `button#aboutBtn` is `40px` tall. |
| **P1** | Medium (A11y) | **`.table-wrap[tabindex="0"]` lacks `:focus-visible` style & missing scroll cues** | `.table-wrap` omitted from `:focus-visible` CSS rule (`outline-style: none`); Tables 2 (`#tiers`) and 3 (`#trust`) overflow horizontally on mobile/tablet with **no scroll hint or fade cue**. |
| **P2** | Low-Medium (A11y) | **Secondary button border contrast (`1.72:1`) & `prefers-reduced-motion`** | `.btn-secondary` border `#2c4369` on `#101d35` is `< 3.0:1` (WCAG 1.4.11); no `@media (prefers-reduced-motion: reduce)` guard for `scroll-behavior: smooth` or button transforms. |

---

## 1. Viewport Matrix — Layout, Overflow, Header & Scroll Depth

Measured live in headless Chrome across all 4 built HTML pages:

| Page | Viewport | `scrollWidth` / Overflow | Child Overflow > `vw` | `scrollHeight` (Viewports) | Header Height (`% vh`, Nav Rows) | Text Contrast Fails | Non-Inline Tap Targets `< 44px` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `/` (`index.html`) | `1280×800` | `1265px` (`0px`) | `0` | `2,182px` (`2.73×`) | `65px` (`8.1%`, 1 row) | `0` | `11` |
| `/` (`index.html`) | `768×1024` | `753px` (`0px`) | `0` | `2,938px` (`2.87×`) | `109px` (`10.6%`, 1 row) | `0` | `11` |
| `/` (`index.html`) | `390×844` | `390px` (`0px`) | `0` | `4,147px` (`4.91×`) | **`146px` (`17.3%`, 3 rows)** | `0` | **`11`** |
| `/` (`index.html`) | `360×800` | `360px` (`0px`) | `0` | `4,415px` (`5.52×`) | **`146px` (`18.3%`, 3 rows)** | `0` | **`11`** |
| `/obd-clinic/` | `1280×800` | `1265px` (`0px`) | `0` | **`7,724px` (`9.65×`)** | `65px` (`8.1%`, 1 row) | `0` | `11` |
| `/obd-clinic/` | `768×1024` | `753px` (`0px`) | `0` | **`9,864px` (`9.63×`)** | `109px` (`10.6%`, 1 row) | `0` | `11` |
| `/obd-clinic/` | `390×844` | `390px` (`0px`) | `0` | **`13,648px` (`16.17×`)** | **`146px` (`17.3%`, 3 rows)** | `0` | **`11`** |
| `/obd-clinic/` | `360×800` | `360px` (`0px`) | `0` | **`14,358px` (`17.95×`)** | **`146px` (`18.3%`, 3 rows)** | `0` | **`11`** |
| `/privacy.html` | `1280×800` | `1265px` (`0px`) | `0` | `1,155px` (`1.44×`) | `65px` (`8.1%`, 1 row) | `0` | `11` |
| `/privacy.html` | `390×844` | `390px` (`0px`) | `0` | `2,180px` (`2.58×`) | `146px` (`17.3%`, 3 rows) | `0` | `11` |
| `/terms.html` | `1280×800` | `1265px` (`0px`) | `0` | `1,088px` (`1.36×`) | `65px` (`8.1%`, 1 row) | `0` | `11` |
| `/terms.html` | `390×844` | `390px` (`0px`) | `0` | `1,982px` (`2.35×`) | `146px` (`17.3%`, 3 rows) | `0` | `11` |

### Layout Bug Caught in Visual + DOM Inspection: `main` Padding Clobbered by `.wrap`
In `templates/styles.css`:
- Line 80: `.wrap { max-width: 1060px; margin: 0 auto; padding: 0 20px; }` (specificity `0,1,0`)
- Line 170: `main { padding: 40px 0 64px; }` (specificity `0,0,1`)

Because `<main class="wrap">` matches both rules and `.wrap` has higher specificity, `padding-top` and `padding-bottom` resolve to **`0px`**. In both desktop (`1280×800`) and mobile (`390×844`) renders, `.hero` starts at `y = headerHeight` (`65px` desktop, `146px` mobile) with **zero breathing room** below the sticky header border and **zero bottom margin** above `<footer>`.

**Concrete CSS fix (`templates/styles.css`):**
```css
main.wrap {
  padding-top: 32px;
  padding-bottom: 64px;
}

@media (max-width: 640px) {
  main.wrap {
    padding-top: 20px;
    padding-bottom: 48px;
  }
}
```

---

## 2. WCAG AA Color Contrast Audit (Exact Computed Ratios)

### 2.1 Text Contrast — 100% Pass (`0` Failures; Every Text Pair `>= 7.52:1`)
All foreground/background pairs were evaluated using composited alpha layers and gradient worst-case (lightest) stops:

| Selector / Component | Foreground | Effective Background | Contrast Ratio | WCAG AA (`4.5:1` / `3:1`) |
| :--- | :---: | :---: | :---: | :---: |
| `.spotlight p` (lowest on site) | `#9fb0c7` | `#101e38` | **7.52:1** | PASS (AAA) |
| `.data-table tbody tr:nth-child(even) td` | `#9fb0c7` | `#0f182a` | **8.04:1** | PASS (AAA) |
| `.card p`, `.card-list li`, `.card-note`, `td`, `footer`, `#aboutDlg .about-note` | `#9fb0c7` | `#0e1627` | **8.18:1** | PASS (AAA) |
| `.telemetry-header` | `#9fb0c7` | `#070d19` | **8.80:1** | PASS (AAA) |
| `nav a` (default), `.section-sub`, `.table-scroll-hint`, `.beta-footnote` | `#9fb0c7` | `#070b14` | **8.91:1** | PASS (AAA) |
| `.btn-primary`, `.nav-cta`, `.dlg-close` | `#04101f` | `#38bdf8` | **8.92:1** | PASS (AAA) |
| `.eyebrow`, `.badge-accent`, `.step-badge`, `.card-icon`, `thead th.col-highlight` | `#7dd3fc` | `#0c2640` | **9.21:1** | PASS (AAA) |
| `.callout-emerald a` | `#7dd3fc` | `#0b2922` | **9.30:1** | PASS (AAA) |
| `.telemetry-row strong.ok` | `#34d399` | `#0e1627` | **9.39:1** | PASS (AAA) |
| `.callout a` (link inside amber callout) | `#7dd3fc` | `#2a200a` | **9.62:1** | PASS (AAA) |
| `.badge` (neutral) | `#cbd5e1` | `#152238` | **10.73:1** | PASS (AAA) |
| `footer a`, `.card a`, `.telemetry-row strong.cyan` | `#7dd3fc` | `#0e1627` | **10.83:1** | PASS (AAA) |
| `.hero p.lead` | `#cbd5e1` | `#101d35` | **11.32:1** | PASS (AAA) |
| `.btn-primary:hover` | `#04101f` | `#7dd3fc` | **11.46:1** | PASS (AAA) |
| `code` on `--bg` | `#7dd3fc` | `#070b14` | **11.80:1** | PASS (AAA) |
| `.pill-green`, `.badge-green`, `.tag-ok`, `.status-badge`, `.callout-emerald` | `#a7f3d0` | `#0b2922` | **12.09:1** | PASS (AAA) |
| `.data-table td.col-highlight` (even row) | `#e2e8f0` | `#0c2640` | **12.46:1** | PASS (AAA) |
| `.beta-guard` | `#dbeafe` | `#0c2640` | **12.59:1** | PASS (AAA) |
| `.callout`, `.price-tag`, `.tag-no` | `#fde68a` | `#2a200a` | **12.88:1** | PASS (AAA) |
| `.pill` (neutral) | `#dbeafe` | `#070b14` | **16.13:1** | PASS (AAA) |
| `.btn-secondary`, `nav a[aria-current="page"]`, `.data-table thead th` | `#ffffff` | `#121d33` | **16.81:1** | PASS (AAA) |
| Focus outline `--accent` on `--surface` / `--bg` | `#38bdf8` | `#0e1627` / `#070b14` | **8.43:1 / 9.19:1** | PASS (AA UI `>= 3:1`) |

### 2.2 Non-Text & Link-Distinction Failures (WCAG 1.4.1 & 1.4.11)
1. **FAIL — WCAG 1.4.1 (Use of Color) on inline links:**  
   `templates/styles.css` line 64 sets `a { color: var(--accent-bright); text-decoration: none; }`. Inside body copy, tables, callouts, legal docs, and the footer, inline links (`#7dd3fc`) sit inside muted prose (`#9fb0c7`). The contrast ratio **between `#7dd3fc` and `#9fb0c7` is `1.32:1`** — failing WCAG G183 (`>= 3.0:1` required if links omit underlines).
2. **FAIL — WCAG 1.4.11 (Non-text Contrast) on `.btn-secondary` boundary:**  
   `.btn-secondary` uses `background: #121d33` with `border-color: #2c4369` on the `#101d35` hero gradient / `#0e1627` card. Border-to-background contrast is **`1.72:1`–`1.82:1`** (`< 3.0:1` required for interactive UI component boundaries).

**Concrete CSS fix (`templates/styles.css`):**
```css
/* Restore underlines on inline prose/table/callout/footer links (WCAG 1.4.1) */
main p a:not(.btn),
main li a:not(.btn),
main td a:not(.btn),
.callout a:not(.btn),
.beta-footnote a,
footer a {
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 3px;
}

/* Raise .btn-secondary border contrast >= 3.0:1 (WCAG 1.4.11) */
.btn-secondary {
  background: var(--surface-2);
  color: var(--text-strong);
  border-color: #4f6f9e; /* ~3.45:1 against #101d35 hero & #0e1627 surface */
}
```

---

## 3. Above-the-Fold Conversion & Scroll Fatigue (`/obd-clinic/` & `/`)

### 3.1 Above-the-Fold Hero Measurements

| Page & Viewport | Hero `top`–`bottom` (`height`) | Primary CTA (`top`–`bottom`, size) | Secondary CTA (`top`–`bottom`, size) | Spec Strip `bottom` | Primary CTA Above Fold? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `/` `1280×800` | `65`–`448px` (`383px`) | `302`–`353px` (`183×51`) | `302`–`353px` (`202×51`) | `411px` | **Yes** (whole hero fits) |
| `/` `390×844` | `146`–`671px` (`525px`) | `387`–`437px` (`312×51`) | `449`–`500px` (`312×51`) | `648px` | **Yes** (whole hero fits) |
| `/` `360×800` | `146`–`697px` (`551px`) | `413`–`463px` (`282×51`) | `475`–`526px` (`282×51`) | `674px` | **Yes** (whole hero fits) |
| `/obd-clinic/` `1280×800` | `65`–`538px` (`473px`) | `393`–`444px` (`230×51`) | `393`–`444px` (`301×51`) | `501px` | **Yes** (whole hero + next `h2` visible) |
| `/obd-clinic/` `768×1024` | `109`–`589px` (`480px`) | `398`–`449px` (`230×51`) | `398`–`449px` (`301×51`) | `552px` | **Yes** (whole hero fits) |
| `/obd-clinic/` `390×844` | `146`–`873px` (`727px`) | `543`–`594px` (`312×51`) | `606`–`656px` (`312×51`) | `850px` (clips 6px) | **Yes**, but header (`146px`) pushes hero down |
| `/obd-clinic/` `360×800` | `146`–`924px` (`778px`) | `569`–`620px` (`282×51`) | `632`–`707px` (`282×75`, 2 lines) | `901px` (below fold) | **Yes**, tight margin (`93px` left) |

**Observations:**
- Both primary and secondary CTAs sit cleanly above the fold on **all 4 viewports**, including `360×800`!
- On `390×844` and `360×800`, the `.eyebrow` (`ANDROID CLOSED BETA & FREE DESKTOP WEB APP`) wraps onto 2 lines inside a `border-radius: 999px` pill, and the `146px` 3-row sticky header pushes the hero down so `.spec-strip` spills past the fold. Making the mobile header compact (`<= 88px`, or unsticking the secondary nav links on `<= 640px`) immediately brings the entire `/obd-clinic/` hero + spec strip cleanly above the fold on `390×844`.

### 3.2 Scroll Fatigue on `/obd-clinic/` — Exact Section Offsets

| Section (`id`) | Desktop `1280×800` (`offsetTop`, `vh`) | Mobile `390×844` (`offsetTop`, `vh`) | Mobile `360×800` (`offsetTop`, `vh`) |
| :--- | :---: | :---: | :---: |
| `#how-it-works` — How It Works in 3 Simple Steps | `578px` (`0.72×`) | `913px` (`1.08×`) | `964px` (`1.21×`) |
| `#who-its-for` — Built for Every Kind of Driver | `1,040px` (`1.30×`) | `2,006px` (`2.38×`) | `2,081px` (`2.60×`) |
| `#compare` — How OBD Clinic Compares | `2,178px` (`2.72×`) | `4,566px` (`5.41×`) | `4,759px` (`5.95×`) |
| `#tiers` — Offline vs. Optional Account & Shop Tiers | `3,011px` (`3.76×`) | `5,783px` (`6.85×`) | `6,002px` (`7.50×`) |
| `#trust` — Trust, Privacy & Permissions at a Glance | `3,752px` (`4.69×`) | `6,890px` (`8.16×`) | `7,108px` (`8.89×`) |
| `#adapters` — Supported Bluetooth OBD-II Adapters | `4,822px` (`6.03×`) | `8,661px` (`10.26×`) | `8,982px` (`11.23×`) |
| **`#closed-beta` — Join the Android Closed Beta** | **`5,378px` (`6.72×`)** | **`9,959px` (`11.80×`)** | **`10,351px` (`12.94×`)** |
| `#faq` — Frequently Asked Questions | `6,242px` (`7.80×`) | `11,578px` (`13.72×`) | `12,109px` (`15.14×`) |
| *(no `id`)* — Beta Feedback & Support | `7,456px` (`9.32×`) | `13,231px` (`15.68×`) | `13,916px` (`17.39×`) |

**Verdict:** Yes — **`13,648px` (`16.17×` mobile screens)** creates real scroll fatigue. A visitor who wants to check adapter compatibility (`10.3×` screens down), privacy (`8.2×` screens down), or FAQs (`13.7×` screens down) has no on-page wayfinding, and once at the bottom of the FAQ (`17.4×` screens down) there is no "Back to top" link. Also give `Beta Feedback & Support` an `id="support"` so it is linkable.

**Concrete HTML + CSS fix — On-Page Quick-Jump Bar + Back-to-Top (`build.py` in `build_obd_clinic()` & `templates/styles.css`):**

Place immediately below `.hero` on `/obd-clinic/`:
```html
    <nav class="quick-nav" aria-label="On this page">
      <a href="#how-it-works">How it works</a>
      <a href="#who-its-for">Who it&apos;s for</a>
      <a href="#compare">Compare</a>
      <a href="#tiers">Tiers</a>
      <a href="#trust">Privacy</a>
      <a href="#adapters">Adapters</a>
      <a class="quick-nav-cta" href="#closed-beta">Join Beta</a>
      <a href="#faq">FAQ</a>
    </nav>
```
And at the bottom of `<main>` on `/obd-clinic/` (above `</main>`):
```html
    <div class="back-top-row">
      <a class="btn btn-secondary" href="#closed-beta">Join Android Closed Beta</a>
      <a class="back-top" href="#top">&uarr; Back to top</a>
    </div>
```
*(Add `id="top"` on `<body>` or `<header>`.)*

```css
.quick-nav {
  display: flex;
  align-items: center;
  gap: 8px;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  padding: 10px 12px;
  margin: -14px 0 28px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  scrollbar-width: thin;
}

.quick-nav a {
  flex: 0 0 auto;
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--muted);
  background: var(--surface-2);
  border: 1px solid var(--border);
  white-space: nowrap;
}

.quick-nav a:hover {
  color: var(--text-strong);
  border-color: var(--accent);
  text-decoration: none;
}

.quick-nav a.quick-nav-cta {
  background: var(--accent-soft);
  border-color: var(--accent-border);
  color: var(--accent-bright);
}

.back-top-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-top: 28px;
}

.back-top {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 8px 14px;
  border-radius: 8px;
  border: 1px solid var(--border-strong);
  color: var(--accent-bright);
  font-weight: 600;
  font-size: 0.9rem;
}

@media (max-width: 640px) {
  .quick-nav a {
    min-height: 44px;
    padding: 8px 14px;
  }
}
```

---

## 4. Keyboard & Screen-Reader Accessibility Audit

### 4.1 Skip-to-Content Link — FAIL (Missing on All 4 Pages)
- Live DOM check: `skipLink: false`, `mainHasId: false` on `/`, `/obd-clinic/`, `/privacy.html`, and `/terms.html`.

**Concrete HTML + CSS fix (`build.py` in `shell_page()` & `templates/styles.css`):**
```html
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header id="top">
  ...
  <main id="main-content" class="wrap" tabindex="-1">
```
```css
.skip-link {
  position: absolute;
  left: -9999px;
  top: 8px;
  z-index: 100;
  background: var(--accent);
  color: #04101f;
  font-weight: 700;
  padding: 10px 16px;
  border-radius: 8px;
  text-decoration: none;
}

.skip-link:focus {
  left: 12px;
}
```

### 4.2 Anchor Jump Occlusion Behind Sticky Header — FAIL
Measured live by navigating to `#how-it-works`, `#compare`, `#closed-beta`, and `#faq`:

| Anchor Target | `1280×800` (`headerBottom: 65px`) | `390×844` (`headerBottom: 146px`) |
| :--- | :---: | :---: |
| `#how-it-works` | `targetTop: 0px` (**65px occluded — heading hidden**) | `targetTop: 3px`, `targetBottom: 28px` (**143px occluded — 100% hidden under header**) |
| `#compare` | `targetTop: 51px` (**14px occluded**) | Scrolls further down, `0px` occluded only when smooth-scroll was mid-flight |

**Concrete CSS fix (`templates/styles.css`):**
```css
[id] {
  scroll-margin-top: 84px;
}

@media (max-width: 860px) {
  [id] {
    scroll-margin-top: 124px;
  }
}

@media (max-width: 640px) {
  /* If header is un-stuck on <=640px (recommended below), 16px is enough;
     if kept sticky, match the compact mobile header height + 16px */
  [id] {
    scroll-margin-top: 20px;
  }
}
```

### 4.3 Heading Hierarchy — PASS
All 4 pages have exactly one `<h1>` and zero skipped heading levels:
- `index.html`: `h1` → `h2` (`#flagshipTitle`, `#apps`, `Engineering Principles`, `#contact`) → `h3` (cards) + `dialog h2#aboutTitle`.
- `obd-clinic/index.html`: `h1` → 9 `h2` sections → `h3` (step cards, persona cards, adapter cards, beta step cards, 4 FAQ group headings) + `dialog h2#aboutTitle`.
- `privacy.html` & `terms.html`: `h1` → 5 `h2` sections + `dialog h2#aboutTitle`.

### 4.4 `:focus-visible` Outlines & Scrollable `.table-wrap` Regions — PARTIAL FAIL
- `a`, `button`, `summary` all have `outline: 2px solid var(--accent); outline-offset: 3px;` (`8.43:1`–`9.19:1` contrast). **Pass.**
- **FAIL:** `.table-wrap[tabindex="0"]` is **not** in the `:focus-visible` selector (`templates/styles.css` lines 71–77). Live focus test confirmed `activeElementIsTableWrap: true`, `outlineStyle: "none"`.
- **Table overflow & scroll-cue audit (`/obd-clinic/`):**

| Table (`role="region"`, `tabindex="0"`) | `1280px` (`clientW / scrollW`) | `768px` (`clientW / scrollW`) | `390px` (`clientW / scrollW`) | `360px` (`clientW / scrollW`) | Has `.table-scroll-hint`? |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Table 1: `#compare` (`OBD Clinic comparison table`) | `1018 / 1018` (no scroll) | `711 / 826` (**scrolls**) | `348 / 826` (**scrolls**) | `318 / 826` (**scrolls**) | Yes (even on `1280px`!) |
| Table 2: `#tiers` (`Offline vs optional account and shop tiers`) | `1018 / 1018` (no scroll) | `711 / 765` (**scrolls**) | `348 / 765` (**scrolls**) | `318 / 765` (**scrolls**) | **No — missing** |
| Table 3: `#trust` (`Permissions and data handling table`) | `1018 / 1018` (no scroll) | `711 / 711` (no scroll) | `348 / 680` (**scrolls**) | `318 / 680` (**scrolls**) | **No — missing** |

**Concrete HTML + CSS fixes:**
1. Add `.table-wrap:focus-visible` and `[tabindex]:focus-visible` to the focus-ring rule in `templates/styles.css`:
```css
a:focus-visible,
button:focus-visible,
summary:focus-visible,
.table-wrap:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 3px;
  border-radius: 4px;
}
```
2. Add `<p class="table-scroll-hint">Swipe horizontally on smaller screens to view all columns.</p>` after Tables 2 and 3 in `build.py`, and hide `.table-scroll-hint` on desktop (`min-width: 901px`) where no table overflows:
```css
.table-scroll-hint {
  display: none;
  margin: 8px 0 0;
  font-size: 0.82rem;
  color: var(--muted);
}

@media (max-width: 900px) {
  .table-scroll-hint {
    display: block;
  }

  .table-wrap {
    box-shadow: inset -18px 0 18px -18px rgba(56, 189, 248, 0.45);
  }
}
```

### 4.5 About Modal (`#aboutDlg`) Keyboard & Focus Check — PASS (with 1 hardening suggestion)
Live CDP test results on `#aboutDlg`:
- Clicking `#aboutBtn` opens native top-layer modal (`dlg.open === true`) and moves focus into the dialog (`activeElement.id === "aboutClose"`). **Pass.**
- Native `<dialog>.showModal()` traps `Tab` / `Shift+Tab` inside the modal. **Pass.**
- Pressing `Escape` closes the modal (`dlg.open === false`) and automatically returns focus to `#aboutBtn` (`focusReturnedToAboutBtn: true`). **Pass.**
- **Minor hardening in `templates/app.js`:** Replace bounding-box click math with `if (e.target === dlg) dlg.close();` (or guard `e.clientX !== 0 || e.clientY !== 0`) so synthetic keyboard clicks (`clientX === 0, clientY === 0`) on future dialog controls can never accidentally trigger backdrop close.

### 4.6 Reduced Motion — Missing Guard
`templates/styles.css` sets `html { scroll-behavior: smooth; }` and `.btn:hover { transform: translateY(-1px); }` without a `prefers-reduced-motion` media query. Add:
```css
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }

  .btn,
  .card {
    transition: none;
  }

  .btn:hover {
    transform: none;
  }
}
```

---

## 5. Mobile Header Bloat & Tap-Target Sizing (`360px` & `390px`)

### 5.1 Failing Tap Targets (`< 44×44px` on `390×844` Mobile)
All `.btn` CTAs (`51px`–`75px` tall) and `.faq-item summary` accordions (`>= 56px` tall) pass `>= 44px`. The **11 failing non-inline interactive targets** on every page are:

| Area | Selector | Text | Measured Size (`w × h`) | Fails `44px`? | Fails WCAG 2.5.8 (`24px`)? |
| :--- | :--- | :--- | :---: | :---: | :---: |
| Header | `button#aboutBtn` | `Dark Silicon Labs` | `190.7 × 40.0px` | Yes (`-4px`) | No |
| Header | `header nav a` (×5) | `Home`, `OBD Clinic`, `Privacy Policy`, `Terms of Service`, `Contact` | `58–126 × 34.5px` | Yes (`-9.5px`) | No |
| Header | `header a.nav-cta` | `Join Beta` | `91.0 × 36.5px` | Yes (`-7.5px`) | No |
| **Footer** | **`footer a` (×4)** | `OBD Clinic`, `Privacy Policy`, `Terms of Service`, `support@darksiliconlabs.com` | **`69–196 × 19.0px`** | **Yes (`-25px`)** | **Yes (`-5px`)** |

### 5.2 Concrete CSS Fix for Mobile Header + Tap Targets (`templates/styles.css`)
1. Unstick `<header>` on narrow mobile (`<= 640px`) — or keep only a compact single row — so it stops eating **17.3%–18.3%** of mobile screen height during scroll, AND make header/footer links `>= 44px` tall on touch viewports:
```css
.brand-btn {
  min-height: 44px;
  padding: 6px 4px;
}

.footer-links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px 12px;
}

footer a {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 6px 2px;
}

@media (max-width: 640px) {
  header {
    position: static; /* Reclaims 146px (18.3% of 360x800 viewport) while scrolling */
  }

  nav a,
  nav a.nav-cta {
    display: inline-flex;
    align-items: center;
    min-height: 44px;
    padding: 8px 11px;
  }

  .eyebrow {
    border-radius: 10px; /* Cleaner appearance when wrapping to 2 lines on 360px/390px */
    line-height: 1.35;
  }
}
```
*(In `build.py` footer markup, wrap the footer links in `<div class="footer-links">` and drop the `&middot;` separators or hide them on mobile so touch targets have generous spacing.)*

---

## 6. Quick Verification Checklist for Next Pass
After applying the fixes above and rebuilding `dist/`:
1. Confirm `main.wrap` computed `paddingTop` is `32px` (desktop) / `20px` (mobile) and `.hero` no longer touches `<header>`.
2. Confirm jumping to `#how-it-works` and `#closed-beta` leaves `targetTop >= headerBottom + 12px` at both `1280×800` and `390×844`.
3. Confirm `a.skip-link` is the first focusable element on all 4 pages and jumps focus to `#main-content`.
4. Confirm `.table-wrap:focus-visible` renders a `2px solid #38bdf8` outline, and all 3 tables on `/obd-clinic/` show a scroll hint on `<= 900px` and hide it on `1280px`.
5. Confirm `0` non-inline tap targets `< 44px` tall on `390×844` and `360×800`, and `0px` horizontal overflow across all 4 viewports.
