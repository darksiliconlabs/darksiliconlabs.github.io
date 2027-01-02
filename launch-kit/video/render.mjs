#!/usr/bin/env node
// Deterministic HTML/CSS/SVG -> Headless Chrome CDP -> FFmpeg H.264 video renderer.
// Zero npm dependencies (uses Node 22 built-in WebSocket + fetch).
// Usage:
//   node render.mjs --mode flagship --aspect 9x16 --out out/obd-clinic-promo-v2-vertical-9x16.mp4
//   node render.mjs --mode flagship --aspect 16x9 --out out/obd-clinic-promo-v2-landscape-16x9.mp4
//   node render.mjs --mode ppi      --aspect 9x16 --out out/obd-clinic-used-car-ppi-vertical-9x16.mp4

import { spawn } from 'node:child_process';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { mkdirSync, writeFileSync } from 'node:fs';

const __dir = dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const getArg = (flag, fallback) => {
  const i = args.indexOf(flag);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
};

const mode = getArg('--mode', 'flagship');
const aspect = getArg('--aspect', '9x16');
const fps = Number(getArg('--fps', '30'));
const duration = Number(getArg('--duration', mode === 'ppi' ? '20.5' : '31.5'));
const outPath = resolve(__dir, getArg('--out', `out/obd-clinic-${mode}-${aspect}.mp4`));
const audioPath = resolve(__dir, getArg('--audio', mode === 'ppi' ? 'audio/synth-bed-20s.m4a' : 'audio/synth-bed-31s.m4a'));
const thumbArg = getArg('--thumb', (mode === 'flagship' && aspect === '16x9') ? 'out/video-thumbnail-16x9.png' : '');
const thumbPath = thumbArg && thumbArg !== 'none' ? resolve(__dir, thumbArg) : '';
const thumbTime = Number(getArg('--thumb-time', '29.5'));
const width = aspect === '16x9' ? 1920 : 1080;
const height = aspect === '16x9' ? 1080 : 1920;
const totalFrames = Math.round(duration * fps);
const port = Number(getArg('--port', String(9222 + ((process.pid * 13 + Math.floor(Math.random() * 1000)) % 2000))));

mkdirSync(dirname(outPath), { recursive: true });

const chrome = spawn('/usr/bin/google-chrome', [
  '--headless=new',
  '--disable-gpu',
  '--no-sandbox',
  '--disable-dev-shm-usage',
  '--hide-scrollbars',
  `--window-size=${width},${height}`,
  `--remote-debugging-port=${port}`,
  'about:blank',
], { stdio: 'ignore' });

async function waitForWsUrl() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/list`);
      const list = await r.json();
      const page = list.find((t) => t.type === 'page' && t.webSocketDebuggerUrl);
      if (page) return page.webSocketDebuggerUrl;
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error('Chrome CDP did not become ready');
}

function createCdp(wsUrl) {
  return new Promise((resolveCdp, rejectCdp) => {
    const ws = new WebSocket(wsUrl);
    let id = 0;
    const pending = new Map();
    ws.onopen = () => resolveCdp({
      send(method, params = {}) {
        return new Promise((res, rej) => {
          const cid = ++id;
          pending.set(cid, { res, rej });
          ws.send(JSON.stringify({ id: cid, method, params }));
        });
      },
      close() { ws.close(); },
    });
    ws.onerror = (e) => rejectCdp(e);
    ws.onmessage = (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && pending.has(msg.id)) {
        const { res, rej } = pending.get(msg.id);
        pending.delete(msg.id);
        if (msg.error) rej(new Error(`${msg.error.code}: ${msg.error.message}`));
        else res(msg.result);
      }
    };
  });
}

try {
  const wsUrl = await waitForWsUrl();
  const cdp = await createCdp(wsUrl);
  await cdp.send('Page.enable');
  await cdp.send('Runtime.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', {
    width,
    height,
    deviceScaleFactor: 1,
    mobile: false,
  });

  const sceneUrl = `file://${resolve(__dir, 'scene.html')}?mode=${encodeURIComponent(mode)}&aspect=${encodeURIComponent(aspect)}`;
  await cdp.send('Page.navigate', { url: sceneUrl });
  // Wait for document ready and fonts loaded
  for (let i = 0; i < 40; i++) {
    const r = await cdp.send('Runtime.evaluate', {
      expression: 'document.readyState === "complete" && typeof window.renderAt === "function"',
      returnByValue: true,
    });
    if (r.result?.value === true) break;
    await new Promise((r) => setTimeout(r, 100));
  }
  await cdp.send('Runtime.evaluate', { expression: 'document.fonts.ready', awaitPromise: true });

  const ff = spawn('/home/ds/.local/bin/ffmpeg', [
    '-y',
    '-f', 'image2pipe',
    '-vcodec', 'mjpeg',
    '-r', String(fps),
    '-i', '-',
    '-i', audioPath,
    '-c:v', 'libx264',
    '-pix_fmt', 'yuv420p',
    '-crf', '17',
    '-preset', 'medium',
    '-c:a', 'aac',
    '-b:a', '192k',
    '-movflags', '+faststart',
    '-shortest',
    outPath,
  ], { stdio: ['pipe', 'ignore', 'pipe'] });

  let ffErr = '';
  ff.stderr.on('data', (d) => { ffErr += d.toString(); });

  const t0 = Date.now();
  for (let f = 0; f < totalFrames; f++) {
    const t = f / fps;
    await cdp.send('Runtime.evaluate', { expression: `window.renderAt(${t.toFixed(5)})` });
    const shot = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 96 });
    const buf = Buffer.from(shot.data, 'base64');
    if (!ff.stdin.write(buf)) {
      await new Promise((r) => ff.stdin.once('drain', r));
    }
    if ((f + 1) % 150 === 0 || f === totalFrames - 1) {
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      process.stdout.write(`  [${mode} ${aspect}] frame ${f + 1}/${totalFrames} (${elapsed}s)\n`);
    }
  }
  ff.stdin.end();
  const code = await new Promise((r) => ff.on('close', r));
  if (code !== 0) {
    cdp.close();
    console.error(ffErr.slice(-1500));
    process.exit(code);
  }
  if (thumbPath) {
    mkdirSync(dirname(thumbPath), { recursive: true });
    await cdp.send('Runtime.evaluate', { expression: `window.renderAt(${thumbTime.toFixed(5)})` });
    const pngShot = await cdp.send('Page.captureScreenshot', { format: 'png' });
    writeFileSync(thumbPath, Buffer.from(pngShot.data, 'base64'));
    console.log(`Thumbnail: ${thumbPath}`);
  }
  cdp.close();
  console.log(`Rendered: ${outPath}`);
} finally {
  chrome.kill('SIGKILL');
}
