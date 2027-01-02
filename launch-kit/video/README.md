# OBD Clinic Promo Video Pipeline

Reproducible, zero-npm-dependency HTML/CSS/SVG → Headless Chrome CDP → FFmpeg H.264 renderer for Dark Silicon Labs / OBD Clinic promo videos.

## Render Commands

```bash
# 1. Flagship 9:16 Vertical (Reels, TikTok, YouTube Shorts — 1080x1920, 31.5s)
node render.mjs --mode flagship --aspect 9x16 --out out/obd-clinic-promo-v2-vertical-9x16.mp4

# 2. Flagship 16:9 Landscape (Google Play Store / YouTube / Web — 1920x1080, 31.5s)
node render.mjs --mode flagship --aspect 16x9 --out out/obd-clinic-promo-v2-landscape-16x9.mp4

# 3. Used-Car Pre-Purchase Check 9:16 Vertical (TikTok, Reels, Shorts — 1080x1920, 20.5s)
node render.mjs --mode ppi --aspect 9x16 --out out/obd-clinic-used-car-ppi-vertical-9x16.mp4
```

> Rendered `.mp4` outputs in `out/` are gitignored so the repo stays lightweight; regenerate anytime from `scene.html` + `render.mjs`.
