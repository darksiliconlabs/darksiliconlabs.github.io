#!/usr/bin/env node
// Deterministic HTML/CSS/SVG -> Headless Chrome CDP -> PNG brand & store graphics renderer.
// Zero npm dependencies (uses Node 22 built-in WebSocket + fetch + /usr/bin/google-chrome).
// Usage:
//   node render_graphics.mjs

import { spawn } from 'node:child_process';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { writeFileSync } from 'node:fs';

const __dir = dirname(fileURLToPath(import.meta.url));
const port = 9222 + Math.floor(Math.random() * 500);

const ASSETS = [
  { id: 'play-feature',  file: 'play-feature-graphic-1024x500.png',   width: 1024, height: 500 },
  { id: 'avatar-obd',    file: 'avatar-obd-clinic-512x512.png',       width: 512,  height: 512 },
  { id: 'avatar-dsl',    file: 'avatar-dark-silicon-labs-512x512.png', width: 512, height: 512 },
  { id: 'social-banner', file: 'social-banner-1500x500.png',          width: 1500, height: 500 },
];

const chrome = spawn('/usr/bin/google-chrome', [
  '--headless=new',
  '--disable-gpu',
  '--no-sandbox',
  '--disable-dev-shm-usage',
  '--hide-scrollbars',
  '--window-size=1500,500',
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

  const pageUrl = `file://${resolve(__dir, 'graphics.html')}`;
  await cdp.send('Page.navigate', { url: pageUrl });

  for (let i = 0; i < 40; i++) {
    const r = await cdp.send('Runtime.evaluate', {
      expression: 'document.readyState === "complete" && typeof window.showArtboard === "function"',
      returnByValue: true,
    });
    if (r.result?.value === true) break;
    await new Promise((r) => setTimeout(r, 100));
  }
  await cdp.send('Runtime.evaluate', { expression: 'document.fonts.ready', awaitPromise: true });

  for (const asset of ASSETS) {
    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width: asset.width,
      height: asset.height,
      deviceScaleFactor: 1,
      mobile: false,
    });
    await cdp.send('Runtime.evaluate', {
      expression: `window.showArtboard(${JSON.stringify(asset.id)})`,
    });
    // Wait one animation frame for layout/paint to settle
    await cdp.send('Runtime.evaluate', {
      expression: 'new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))',
      awaitPromise: true,
    });
    const shot = await cdp.send('Page.captureScreenshot', {
      format: 'png',
      clip: { x: 0, y: 0, width: asset.width, height: asset.height, scale: 1 },
    });
    const outPath = resolve(__dir, asset.file);
    writeFileSync(outPath, Buffer.from(shot.data, 'base64'));
    console.log(`Rendered ${asset.file} (${asset.width}x${asset.height})`);
  }

  cdp.close();
} finally {
  chrome.kill('SIGKILL');
}
