#!/usr/bin/env node
/* Steinpositionen für eine Strass-Schrift berechnen.
 *   node strass_punkte.js "name" [schriftdatei.woff2] [groesse_px] [abstand_px] > punkte.json
 * Zeichnet den Text in Satisfy (oder der angegebenen Schrift) auf eine Leinwand
 * 1080 x 600 und tastet ihn in einem versetzten Raster ab. Ausgabe: [[x,y],...]
 * relativ zur Leinwand, Textmitte bei (540, 300). Braucht Playwright und Chromium.
 */
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");
const text = process.argv[2] || "name";
const schrift = path.resolve(process.argv[3] || path.join(__dirname, "vendor/fonts/satisfy-latin-400-normal.woff2"));
const groesse = Number(process.argv[4] || 420);
const abstand = Number(process.argv[5] || 11);
const exe = ["/opt/pw-browsers/chromium-1194/chrome-linux/chrome"].find(p => fs.existsSync(p));
(async () => {
  const b = await chromium.launch(exe ? { executablePath: exe } : {});
  const p = await b.newPage();
  const b64 = fs.readFileSync(schrift).toString("base64");
  await p.setContent(`<canvas id="c" width="1080" height="600"></canvas>`);
  await p.evaluate(async (daten) => {
    const f = new FontFace("Strass", `url(data:font/woff2;base64,${daten})`);
    await f.load(); document.fonts.add(f);
  }, b64);
  const pts = await p.evaluate(([t, g, s]) => {
    const c = document.getElementById("c"), x = c.getContext("2d");
    x.font = g + "px Strass"; x.textAlign = "center"; x.textBaseline = "middle";
    let gg = g; while (x.measureText(t).width > 1000 && gg > 60) { gg -= 10; x.font = gg + "px Strass"; }
    x.fillStyle = "#000"; x.fillText(t, 540, 300);
    const d = x.getImageData(0, 0, 1080, 600).data, out = [];
    for (let y = 0; y < 600; y += s) for (let xx = ((y / s) % 2) * s / 2; xx < 1080; xx += s) {
      const i = (Math.round(y) * 1080 + Math.round(xx)) * 4;
      if (d[i + 3] > 120) out.push([Math.round(xx), Math.round(y)]);
    }
    return out;
  }, [text, groesse, abstand]);
  process.stdout.write(JSON.stringify(pts));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
