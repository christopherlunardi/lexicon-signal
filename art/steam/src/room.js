// Draws the game's own room with blank glass and no interface, for the Steam library hero and page background.
// Usage: node art/steam/src/room.js   (needs Playwright; writes room_hero.png and room_page.png beside this file, then run sizes.py)
const { chromium } = require("playwright"), fs = require("fs"), path = require("path"), http = require("http");
const ROOT = path.resolve(__dirname, "../../..");
// w x scene in world pixels; the screen draws 2 fine pixels per world pixel
const SHOTS = [{ name: "room_hero.png", w: 960, scene: 310, center: true }, { name: "room_page.png", w: 720, scene: 405, center: false }];
function page(s) {
  let t = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
  const swap = (a, b) => { if (!t.includes(a)) throw new Error("index.html changed, not found: " + a); t = t.replace(a, () => b); };
  swap("const tall = ww / wh < 1.7, nH = tall ? 495 : 425, nW = Math.max(532, Math.min(950, Math.round(nH * ww / wh / 2) * 2));", `const tall = false, nH = ${s.scene + 120}, nW = ${s.w};`);
  swap("nRS = Math.min(ww * dpr / CVW, wh * dpr / CVH) < .62 ? .5 : 1", "nRS = 1");
  if (s.center) swap("L.radioX = wide ? W - rw - 21", "L.radioX = wide ? Math.round((W - rw) / 2)");
  return `<!doctype html><html><head><meta charset="utf-8"></head><body>${t}</body></html>`;
}
(async () => {
  const srv = http.createServer((q, r) => {
    const u = new URL(q.url, "http://x"), m = u.pathname.match(/^\/shot(\d)$/);
    if (m) { r.setHeader("content-type", "text/html"); return r.end(page(SHOTS[+m[1]])); }
    const f = path.join(ROOT, path.normalize(u.pathname)); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.statusCode = 404; return r.end(); }
    r.end(fs.readFileSync(f)); }).listen(0, "127.0.0.1");
  await new Promise(k => srv.once("listening", k));
  const b = await chromium.launch();
  await Promise.all(SHOTS.map(async (s, i) => {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto(`http://127.0.0.1:${srv.address().port}/shot${i}#test-word-step`); await p.waitForFunction(() => window.LEXSTEP && window.__lex && window.__lex("L.ready"));
    const url = await p.evaluate(() => { LEXSTEP(200); return __lex(`(() => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.imageSmoothingEnabled = false;
      S.path = []; S.grid = S.grid.map(() => null); S.phase = "title"; titleFX.lamps = 6; dialFlash = null;
      wctx.fillStyle = "#000"; wctx.fillRect(0, 0, W, H); wctx.drawImage(roomCv, 0, 0); drawBeacon(); drawRadioLive(); ctx.drawImage(world, 0, 0, CVW, CVH); drawRain(); drawLamps(); drawGlows();
      const o = document.createElement("canvas"); o.width = CVW; o.height = SCENE_H * FINE; o.getContext("2d").drawImage(cv, 0, 0); return o.toDataURL(); })()`); });
    fs.writeFileSync(path.join(__dirname, s.name), Buffer.from(url.split(",")[1], "base64")); console.log(s.name);
  }));
  await b.close(); srv.close();
})();
