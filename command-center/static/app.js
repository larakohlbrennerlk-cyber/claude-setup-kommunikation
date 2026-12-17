"use strict";
let BRANDS = [];
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const store = {
  get(k, d) { try { return localStorage.getItem(k) || d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
};
let openId = null, statusF = "offen", trendF = "Offen", DATA = null, brand = store.get("cc-brand", ""), shown = 12, plat = "Alle";

function applyTheme() {
  const t = store.get("cc-theme", "");
  if (t) document.documentElement.dataset.theme = t; else delete document.documentElement.dataset.theme;
  document.documentElement.dataset.brand = brand;
  $("#mark").textContent = brand ? brand.split(/[ -]/).filter(Boolean).map(w => w[0]).join("").slice(0, 2).toUpperCase() : "CC";
}
function syncBrands() {
  BRANDS = DATA.marken || [];
  if (!BRANDS.includes(brand)) brand = BRANDS[0] || "";
  applyTheme(); renderBrands();
}
$("#theme").onclick = () => {
  const dark = document.documentElement.dataset.theme === "dark" ||
    (!document.documentElement.dataset.theme && matchMedia("(prefers-color-scheme:dark)").matches);
  store.set("cc-theme", dark ? "light" : "dark"); applyTheme();
};
function renderBrands() {
  $("#brands").innerHTML = BRANDS.map(b => `<button role="tab" aria-selected="${b === brand}" data-b="${esc(b)}">${esc(b)}</button>`).join("");
  $("#brands").onclick = e => {
    const b = e.target.closest("button"); if (!b) return;
    brand = b.dataset.b; store.set("cc-brand", brand); shown = 12; plat = "Alle"; applyTheme(); route();
  };
}
const forBrand = (list, key) => list.filter(x => key(x) === brand);
const inspoOf = () => DATA.inspo.filter(i => i.marke.includes(brand));
const trendsOf = () => DATA.trends.filter(t => t.marke.includes(brand) || t.marke.includes("Alle"));
const ISTAT = ["Neu", "Gesichtet", "Im Vorrat", "Im Plan", "Verworfen"];
const pstat = () => ["Idee", "Geplant", "In Bearbeitung", "Fertig", "Gepostet"];
const ESTAT = ["Gesehen", "Idee", "Gebaut", "Im Einsatz", "Verworfen"];
const EART = ["Effekt", "Übergang", "Video-Stil", "Untertitel", "Sound", "Sonstiges"];
const EMOMENT = ["", "Anfang / Hook", "Mitte", "Wechsel zwischen Szenen", "Schluss", "Überall"];
const effekteOf = () => (DATA.effekte || []).filter(x => x.marke.includes(brand) || x.marke.includes("Alle"));
const TSTAT = ["Offen", "Im Vorrat", "Im Plan", "Gestrichen"];
const planOf = () => DATA.plan.filter(p => [].concat(p.marke).includes(brand));

function days(a, b) { return Math.round((new Date(a) - new Date(b)) / 864e5); }
function dateLabel(d, today) {
  if (!d) return "ohne Datum";
  const n = days(d, today);
  if (n === 0) return "heute"; if (n === 1) return "morgen"; if (n === -1) return "gestern";
  if (n < 0) return "seit " + (-n) + " T";
  return d.slice(8, 10) + "." + d.slice(5, 7) + ".";
}
const fmt = n => n == null ? "–" : n >= 1000 ? (n / 1000).toFixed(n >= 10000 ? 0 : 1).replace(".", ",") + "k" : String(n);

function greet() { const h = new Date().getHours(); return (h < 11 ? "Guten Morgen" : h < 18 ? "Guten Tag" : "Guten Abend") + (DATA.name ? ", " + DATA.name : "") + "."; }
function viewHeute() {
  const today = DATA.today, kw = [brand.toLowerCase()];
  const mine = t => kw.some(k => (t.titel + " " + t.bereich).toLowerCase().includes(k));
  const due = DATA.aufgaben.filter(t => t.faellig && days(t.faellig, today) <= 7);
  const brandTasks = due.filter(mine), other = due.filter(t => !mine(t));
  const sorted = a => a.slice().sort((x, y) => x.faellig.localeCompare(y.faellig));
  const plan = planOf();
  const posts = plan.filter(p => p.status !== "Gepostet" && p.termin).sort((a, b) => a.termin.localeCompare(b.termin));
  const next = posts[0], neu = inspoOf().filter(i => i.status === "Neu").length;
  const taskLi = t => `<li><span class="when ${days(t.faellig, today) < 0 ? "late" : ""}">${esc(dateLabel(t.faellig, today))}</span>
    <a href="${esc(t.url)}" target="_blank" rel="noopener"><span class="t">${esc(t.titel)}</span><span class="sub">${esc(t.bereich || "ohne Bereich")}${t.prio ? " · " + esc(t.prio) : ""}</span></a></li>`;
  const stages = pstat();
  const pipe = stages.map(st => `<div><b>${plan.filter(p => p.status === st).length}</b><span>${st}</span></div>`).join("");
  const week = Array.from({length: 7}, (_, n) => {
    const d = new Date(today); d.setDate(d.getDate() + n); const iso = d.toISOString().slice(0, 10);
    const ps = plan.filter(p => p.termin === iso), ts = brandTasks.concat(other).filter(t => t.faellig === iso);
    const os = trendsOf().concat(inspoOf()).filter(x => x.termin === iso && x.entscheid !== "Im Plan" && x.status !== "Im Plan");
    return `<div class="day ${n === 0 ? "now" : ""}"><span class="dn">${d.toLocaleDateString("de-CH", {weekday: "short"})}</span><span class="dd">${d.getDate()}</span>
      ${ps.map(p => `<button class="pill" data-open="${esc(p.id)}">${esc(p.titel.slice(0, 22))}</button>`).join("")}${os.map(x => `<button class="pill o" data-open="${esc(x.id)}">${esc(x.titel.slice(0, 22))}</button>`).join("")}${ts.length ? `<span class="pill t">${ts.length} Aufg.</span>` : ""}</div>`;
  }).join("");
  const komp = DATA.kompass.filter(k => [].concat(k.marke).includes(brand)).sort((a, b) => a.reihenfolge - b.reihenfolge);
  const rich = komp.find(k => k.bereich === "Richtung");
  const rest = ["Was zieht", "Was den Unterschied macht", "Out of the box"].map(bg => ({bg, items: komp.filter(k => k.bereich === bg)})).filter(g => g.items.length);
  return `<div class="hero"><div><span class="when">${new Date(today).toLocaleDateString("de-CH", {weekday: "long", day: "numeric", month: "long"})}</span>
    <h1>${greet()}</h1><p class="lede">${esc(brand)}: ${posts.length} Beiträge offen, ${neu} neue Inspo${brandTasks.length ? ", " + brandTasks.length + " Aufgaben" : ""}.</p></div>
    <div class="pipe">${pipe}</div></div>
  <h2>Diese Woche</h2><div class="week">${week}</div>
  ${rich ? `<div class="richtung" data-open="${esc(rich.id)}" role="button" tabindex="0"><h2>Richtung</h2><p class="rt">${esc(rich.titel)}</p><p class="rx">${esc(rich.text)}</p></div>` : `<p class="hint">Keine Richtung für ${esc(brand)} im Kompass.</p>`}
  <div class="today"><div>
    <h2>Aufgaben</h2>
    ${brandTasks.length ? `<ul class="list">${sorted(brandTasks).map(taskLi).join("")}</ul>` :
      DATA.aufgaben_quelle !== "notion" ? `<p class="hint">Aufgaben stehen in Arbeit/Aufgaben.md.</p>` : `<p class="hint">Nichts mit ${esc(brand)} im Titel fällig.</p>`}
    ${other.length ? `<h2 style="margin-top:28px">Andere Aufgaben</h2><ul class="list">${sorted(other).slice(0, 8).map(taskLi).join("")}</ul>` : ""}
  </div><div>
    <h2>Als Nächstes posten</h2>
    ${next ? `<button class="nextpost" data-open="${esc(next.id)}">
      <span class="when">${esc(dateLabel(next.termin, today))} · ${esc(next.format || "Format offen")} · ${esc(next.status)}</span>
      <p class="hook">${esc(next.hook || next.titel)}</p></button>` :
      `<p class="hint">Kein Beitrag mit Termin geplant.</p>`}
    ${rest.length ? `<h2 class="sp">Kompass</h2>` : ""}
    ${rest.map(g => `<h3>${esc(g.bg)}</h3><ul class="klist">${g.items.map(k => `<li><button class="lnk" data-open="${esc(k.id)}">${esc(k.titel)}</button></li>`).join("")}</ul>`).join("")}
  </div></div>`;
}

function tile(i) {
  const acc = i.account ? `<div class="acc">${esc(i.account)}</div>` : "";
  const chips = [i.termin ? "bis " + termLabel(i.termin) : "", i.format, ...i.plattform, ...(i.tags || []).map(x => "#" + x)].filter(Boolean).map(c => `<span class="chip">${esc(c)}</span>`).join("");
  const img = i.bild ? `<img loading="lazy" src="${esc(i.bild)}" alt="Vorschau: ${esc(i.titel)}" onerror="this.outerHTML='<div class=&quot;noimg&quot;>Bild nicht lesbar</div>'">`
    : `<div class="noimg">${esc((i.plattform || []).join(" · ") || i.format || "")}<span class="hintimg">Bild hierher ziehen oder Strg+V</span></div>`;
  return `<button class="tile" data-open="${esc(i.id)}">${img}
    <div class="meta"><div class="name">${esc(i.titel)}</div>${acc}<div class="chips">${chips}</div></div></button>`;
}
let inspoSort = "neu";
function viewInspo() {
  let list = inspoOf();
  const itags = tagsOf(list);
  if (tagF && !itags.includes(tagF)) tagF = "";
  if (tagF) list = list.filter(i => (i.tags || []).includes(tagF));
  const plats = ["Alle", ...new Set(list.flatMap(i => i.plattform))];
  const total = list.length;
  if (plat !== "Alle") list = list.filter(i => i.plattform.includes(plat));
  const cnt = st => list.filter(i => i.status === st).length;
  list = list.filter(i => statusF === "offen" ? i.status !== "Verworfen" : i.status === statusF);
  if (inspoSort === "termin") list = list.slice().sort((a, b) => (a.termin || "9999").localeCompare(b.termin || "9999"));
  if (inspoSort === "titel") list = list.slice().sort((a, b) => a.titel.localeCompare(b.titel, "de"));
  const withImg = list.filter(i => i.bild).length;
  return `<div class="headrow"><h1>Inspo für ${esc(brand)}</h1><div class="filters"><button class="btn ghost" id="banmelden">Für Bilder anmelden</button><button class="btn ghost" id="bfehlen">${list.filter(i => !i.bild && i.link).length ? "Fehlende Bilder holen (" + list.filter(i => !i.bild && i.link).length + ")" : "Fehlende Bilder holen"}</button><button class="btn" data-new="Inspo">Neue Inspo</button></div></div>
  <p class="lede">${total} Videos zum fast 1:1 Nachbauen, ${withImg} davon mit Vorschaubild. Ein Klick auf eine Kachel öffnet die Details mit Nachbau-Skizze und Beleg.</p>
  <div class="filters" id="pf">${plats.map(p => `<button aria-pressed="${p === plat}" data-p="${esc(p)}">${esc(p)}</button>`).join("")}</div>
  <div class="ctls">${ctl("i-sort", "Sortieren nach", [["neu", "Eingang (neueste zuerst)"], ["termin", "Termin"], ["titel", "Titel A–Z"]], inspoSort)}${itags.length ? ctl("i-tag", "Tag", [["", "alle"], ...itags.map(x => [x, x])], tagF) : ""}</div>
  <div class="filters" id="sf">${["offen", ...ISTAT].map(st => `<button aria-pressed="${st === statusF}" data-s="${esc(st)}">${st === "offen" ? "Ohne Verworfene" : esc(st)}</button>`).join("")}</div>
  ${list.length ? `<div class="masonry">${list.slice(0, shown).map(tile).join("")}</div>` :
    `<div class="empty"><b>Noch keine Inspo für ${esc(brand)}.</b> Über «Link ablegen» kommt der erste Eintrag.</div>`}
  ${list.length > shown ? `<div class="more"><button id="more">Weitere ${Math.min(12, list.length - shown)} zeigen</button></div>` : ""}`;
}
let effArt = "Alle", effSort = "neu", effSt = "alle", effQ = "";
function effTile(x) {
  const img = x.bild ? `<img loading="lazy" src="${esc(x.bild)}" alt="${esc(x.titel)}" onerror="this.outerHTML='<div class=&quot;noimg&quot;>Bild nicht lesbar</div>'">`
    : `<div class="noimg">${esc(x.art || "")}<span class="hintimg">Bild hierher ziehen oder Strg+V</span></div>`;
  const chips = [x.art, x.moment, x.status, ...(x.marke.includes("Alle") ? ["alle Marken"] : []), ...(x.tags || []).map(t => "#" + t)].filter(Boolean).map(c => `<span class="chip">${esc(c)}</span>`).join("");
  return `<button class="tile" data-open="${esc(x.id)}">${img}<div class="meta"><div class="name">${esc(x.titel)}</div>${x.beschreibung ? `<div class="acc">${esc(x.beschreibung.slice(0, 90))}</div>` : ""}<div class="chips">${chips}</div></div></button>`;
}
function viewEffekte() {
  let list = effekteOf();
  const all = list.length, tags = tagsOf(list);
  if (tagF && !tags.includes(tagF)) tagF = "";
  if (tagF) list = list.filter(x => (x.tags || []).includes(tagF));
  if (effSt !== "alle") list = list.filter(x => x.status === effSt);
  const arts = ["Alle", ...EART.filter(a => effekteOf().some(x => x.art === a))];
  const q = effQ.trim().toLowerCase();
  if (q) list = list.filter(x => [x.titel, x.beschreibung, x.umsetzung, x.notiz, x.beleg, x.art, ...(x.tags || [])].join(" ").toLowerCase().includes(q));
  const nArt = a => list.filter(x => a === "Alle" || x.art === a).length;
  if (effArt !== "Alle" && !arts.includes(effArt)) effArt = "Alle";
  if (effArt !== "Alle") list = list.filter(x => x.art === effArt);
  if (effSort === "titel") list = list.slice().sort((a, b) => a.titel.localeCompare(b.titel, "de"));
  if (effSort === "art") list = list.slice().sort((a, b) => (a.art || "").localeCompare(b.art || "", "de") || a.titel.localeCompare(b.titel, "de"));
  return `<div class="headrow"><h1>Effekte und Video-Stile für ${esc(brand)}</h1><button class="btn" data-new="Effekte">Neu speichern</button></div>
  <p class="lede">${all ? `${all} gespeichert. ` : ""}Hier legst du Effekte, Übergänge und Video-Stile ab, die du gesehen oder gebaut hast: Bild oder Standbild per Ziehen oder Strg+V, Link zum Beispiel, Beschreibung, wie man es umsetzt, eigene Abschnitte und Tags. Die gebauten Effekte mit Bauanleitung stehen zusätzlich in <code>Wissen/Video/Effekte-Galerie.md</code>.</p>
  <div class="filters" id="ef-art">${arts.map(a => `<button aria-pressed="${a === effArt}" data-a="${esc(a)}">${esc(a)}${all ? " " + nArt(a) : ""}</button>`).join("")}</div>
  <div class="ctls"><label class="ctl">Suchen<input id="ef-q" type="search" value="${esc(effQ)}" placeholder="Name, Beschreibung, Tag"></label>${ctl("ef-sort", "Sortieren nach", [["neu", "Zuletzt gespeichert"], ["titel", "Name A–Z"], ["art", "Art"]], effSort)}${ctl("ef-st", "Status", [["alle", "alle"], ...ESTAT.map(x => [x, x])], effSt)}${tags.length ? ctl("ef-tag", "Tag", [["", "alle"], ...tags.map(x => [x, x])], tagF) : ""}</div>
  ${list.length ? `<div class="masonry">${list.map(effTile).join("")}</div>` : `<div class="empty"><b>${all ? "Nichts gefunden." : "Noch nichts gespeichert."}</b> ${all ? "Filter lockern." : "«Neu speichern» öffnet das Formular. Ein Screenshot lässt sich danach per Strg+V oder Ziehen auf die Kachel legen."}</div>`}`;
}
function bcard(kind, e) {
  const img = e.bild ? `<img src="${esc(e.bild)}" alt="" loading="lazy">` : `<span class="noimg-b">Bild fehlt: ziehen oder Strg+V</span>`;
  const sub = kind === "Plan" ? [e.termin && e.termin.slice(8, 10) + "." + e.termin.slice(5, 7) + ".", e.format, e.aufrufe != null ? fmt(e.aufrufe) + " Aufr." : ""].filter(Boolean).join(" · ") : [e.format, ...(e.plattform || [])].filter(Boolean).join(" · ");
  return `<div class="bcard" draggable="true" data-drag="${esc(e.id)}" data-open="${esc(e.id)}">${img}<span class="bt">${esc(e.titel)}</span><span class="bs">${esc(sub)}</span></div>`;
}
function viewBoardHtml() {
  const inspo = inspoOf().filter(i => ["Neu", "Gesichtet", "Im Vorrat"].includes(i.status));
  const plan = planOf();
  const cols = [["Inspo", "Inspo", inspo.map(i => bcard("Inspo", i))], ...pstat().map(st => [st, st, plan.filter(p => p.status === st).sort((a, b) => (b.termin || "").localeCompare(a.termin || "")).map(p => bcard("Plan", p))])];
  return `<p class="lede">Karten in eine Spalte ziehen. Inspo in eine Beitragsspalte (${pstat().join(", ")}) ziehen legt einen Beitrag im Plan an. Beim Ziehen nach Gepostet öffnet sich das Formular für Link, Zahlen und Bild. Einen Link aus dem Browser kannst du auf die Spalte «Inspo» ziehen.</p>
  <div class="board" style="--n:${cols.length}">${cols.map(([k, t, cards]) => `<section class="bcol" data-col="${esc(k)}"><h2>${esc(t)} <span>${cards.length}</span></h2><div class="bbody">${cards.join("") || `<p class="bempty">Leer</p>`}</div></section>`).join("")}</div>
  <div class="bin" data-bin>Hierher ziehen zum Löschen</div>`;
}
function bindBoard() {
  let drag = null;
  document.querySelectorAll("[data-drag]").forEach(c => {
    c.addEventListener("dragstart", ev => { drag = c.dataset.drag; ev.dataTransfer.setData("text/plain", drag); ev.dataTransfer.effectAllowed = "move"; c.classList.add("drag"); });
    c.addEventListener("dragend", () => { c.classList.remove("drag"); document.querySelectorAll(".over").forEach(x => x.classList.remove("over")); });
  });
  const zones = document.querySelectorAll("[data-col], [data-bin]");
  zones.forEach(z => {
    z.addEventListener("dragover", ev => { ev.preventDefault(); z.classList.add("over"); });
    z.addEventListener("dragleave", () => z.classList.remove("over"));
    z.addEventListener("drop", async ev => {
      ev.preventDefault(); z.classList.remove("over");
      const text = ev.dataTransfer.getData("text/uri-list") || ev.dataTransfer.getData("text/plain") || "";
      try {
        if (!drag && /^https?:\/\//.test(text.trim()) && z.dataset.col === "Inspo") return dropLink(text.trim().split("\n")[0]);
        if (!drag) return;
        const id = drag; drag = null;
        const e = DATA.inspo.concat(DATA.plan).find(x => x.id === id); if (!e) return;
        const kind = id.split("/")[0];
        if (z.dataset.bin !== undefined) {
          if (!confirm("«" + e.titel + "» löschen?")) return;
          await api("/api/delete", {datei: id});
        } else if (kind === "Inspo") {
          if (z.dataset.col === "Inspo") return;
          await api("/api/to_plan", {datei: id, status: z.dataset.col, marke: brand});
        } else {
          if (z.dataset.col === "Inspo" || z.dataset.col === e.status) return;
          await api("/api/update", {datei: id, felder: {status: z.dataset.col}, teile: {}});
        }
        DATA = null; await route();
        if (z.dataset.col === "Gepostet") { const p = DATA.plan.find(x => x.id === id) || DATA.plan.find(x => x.vault === id); if (p) editForm("Plan", p); }
      } catch (x) { alert(x.message); }
    });
  });
}
async function dropLink(url) {
  const col = $('[data-col="Inspo"] h2'); if (col) col.textContent = "Analysiere Link …";
  try {
    const res = await api("/api/analyze", {url, marke: brand});
    await api("/api/save", res);
    DATA = null; route();
  } catch (x) { alert("Link nicht abgelegt: " + x.message); route(); }
}
let planMode = "spalten";
const planSwitch = () => `<div class="headrow"><h1>Plan ${esc(brand)}</h1><div class="filters" id="pm"><button aria-pressed="${planMode === "spalten"}" data-m="spalten">Spalten</button><button aria-pressed="${planMode === "raster"}" data-m="raster">Raster</button><button class="btn" data-new="Inspo">Neue Inspo</button><button class="btn" data-new="Plan">Neuer Beitrag</button></div></div>`;
function viewPlan() {
  return planSwitch() + (planMode === "spalten" ? viewBoardHtml() : viewRaster());
}
function viewRaster() {
  const list = planOf().slice().sort((a, b) => (b.termin || "9999").localeCompare(a.termin || "9999"));
  const posted = list.filter(p => p.status === "Gepostet");
  const best = posted.filter(p => p.aufrufe != null).sort((a, b) => b.aufrufe - a.aufrufe)[0];
  return `<p class="lede">Neueste oben links, wie das Profil aussieht. Durchgezogener Balken: gepostet. Gestrichelt: noch eine Idee.${best ? ` Bisher stärkster Beitrag: «${esc(best.titel)}» mit ${fmt(best.aufrufe)} Aufrufen.` : ""}</p>
  ${list.length ? `<div class="grid3">${list.map(p => `<button class="cell s-${p.status === "Gepostet" ? "gepostet" : p.status === "Idee" ? "idee" : "plan"}" data-open="${esc(p.id)}">
    <span class="hook">${esc(p.hook || p.titel)}</span>
    <span class="foot"><span>${esc(p.termin ? p.termin.slice(8, 10) + "." + p.termin.slice(5, 7) + "." : p.status)}</span><span>${p.aufrufe != null ? fmt(p.aufrufe) + " Aufr." : esc(p.format || "")}</span></span></button>`).join("")}</div>
  <p class="legend">${list.length === 1 ? "1 Eintrag" : list.length + " Einträge"}, ${posted.length} gepostet</p>` :
    `<div class="empty"><b>Kein Plan für ${esc(brand)}.</b> «Neuer Beitrag» legt den ersten an.</div>`}`;
}

const allGroups = () => [...new Set([...Object.keys(DATA.trendgruppen || {}), ...DATA.trends.map(t => t.gruppe).filter(Boolean)])];
const effF = all => trendF === "Offen" && !all.some(t => t.entscheid === "Offen") ? "Alle" : trendF;
const sel = new Set(), openG = new Set();
const ARTEN = [["Trend", "Trends"], ["Gesprächsthema", "Gesprächsthemen"], ["Idee", "Ideen"], ["Alle", "Alle"]];
let artF = "Trend", grpBy = "gruppe", sortBy = "titel", tagF = "";
const GRPBY = [["gruppe", "Gruppe"], ["entscheid", "Entscheid"], ["art", "Art"], ["tag", "Tag"], ["termin", "Termin"], ["keine", "Keine Gruppen"]];
const TSORT = [["titel", "Titel A–Z"], ["termin", "Termin"], ["neu", "Zuletzt geändert"]];
const SORTFN = {
  titel: (a, b) => a.titel.localeCompare(b.titel, "de"),
  termin: (a, b) => (a.termin || "9999").localeCompare(b.termin || "9999") || a.titel.localeCompare(b.titel, "de"),
  neu: (a, b) => (b.stand || "").localeCompare(a.stand || "")
};
const tagsOf = list => [...new Set(list.flatMap(x => x.tags || []))].sort((a, b) => a.localeCompare(b, "de"));
const ctl = (id, label, opts, cur) => `<label class="ctl">${esc(label)}<select id="${id}">${opts.map(([v, t]) => `<option value="${esc(v)}" ${v === cur ? "selected" : ""}>${esc(t)}</option>`).join("")}</select></label>`;
function termLabel(d) { return d ? d.slice(8, 10) + "." + d.slice(5, 7) + "." : ""; }
function groupKeys(t) {
  if (grpBy === "gruppe") return [t.gruppe || ""];
  if (grpBy === "entscheid") return [t.entscheid || ""];
  if (grpBy === "art") return [t.art || ""];
  if (grpBy === "tag") return (t.tags && t.tags.length) ? t.tags : [""];
  if (grpBy === "termin") return [t.termin ? t.termin.slice(0, 7) : ""];
  return ["Alle Einträge"];
}
const grpField = () => ({gruppe: "gruppe", entscheid: "entscheid", art: "art"})[grpBy] || "";
function groupNames(list) {
  const keys = [...new Set(list.flatMap(groupKeys))];
  if (grpBy === "gruppe") return allGroups().concat([""]);
  if (grpBy === "entscheid") return TSTAT.concat([""]).filter(k => k === "" || keys.includes(k) || true);
  if (grpBy === "art") return ["Trend", "Gesprächsthema", "Idee", ""];
  return keys.sort((a, b) => (a === "" ? 1 : b === "" ? -1 : a.localeCompare(b, "de")));
}
const groupLabel = g => g || (grpBy === "termin" ? "Ohne Termin" : grpBy === "tag" ? "Ohne Tag" : "Ohne Gruppe");
function trendList(all, withMarke) {
  const f = effF(all), defined = Object.keys(DATA.trendgruppen || {});
  const list = all.filter(t => (f === "Alle" || t.entscheid === f) && (!tagF || (t.tags || []).includes(tagF))).sort(SORTFN[sortBy]);
  const names = groupNames(list);
  const groups = names.map(g => ({g, items: list.filter(t => groupKeys(t).includes(g))})).filter(x => x.items.length || (grpBy === "gruppe" && f === "Alle" && !tagF && defined.includes(x.g)));
  if (!groups.length) return `<p class="hint">${all.length ? "Keine Einträge mit diesen Filtern." : "Noch keine Einträge in dieser Art für diese Marke."}</p>`;
  const cnt = items => TSTAT.map(st => [st, items.filter(t => t.entscheid === st).length]).filter(x => x[1]).map(x => `<span class="chip">${x[0]} ${x[1]}</span>`).join("");
  const fld = grpField();
  return `<p class="hint">Ziehen legt einen Eintrag in eine andere Gruppe${fld ? "" : " (nur bei Gruppierung nach Gruppe, Entscheid oder Art)"}. Entscheid und Termin lassen sich direkt in der Zeile ändern. Häkchen setzen für mehrere auf einmal.</p>` +
    groups.map(x => `<details class="tg" data-grp="${esc(x.g)}" data-fld="${fld}" ${openG.has(x.g) ? "open" : ""}><summary><span class="tgh"><b>${esc(groupLabel(x.g))}</b> <span class="n">${x.items.length}</span>
      <input type="checkbox" class="selgrp" data-selgrp="${esc(x.g)}" aria-label="Alle in dieser Gruppe wählen" ${x.items.length && x.items.every(t => sel.has(t.id)) ? "checked" : ""}>
      ${grpBy === "gruppe" && x.g ? `<button class="lnk gedit" type="button" data-gedit="${esc(x.g)}">Gruppe bearbeiten</button>` : ""}</span>
      ${grpBy === "gruppe" && (DATA.trendgruppen || {})[x.g] ? `<span class="tgs"><em>Über alle Marken:</em> ${esc(DATA.trendgruppen[x.g])}</span>` : ""}<span class="chips">${cnt(x.items)}</span></summary>
      <ul class="list tl">${x.items.length ? x.items.map(t => `<li class="tr ${t.termin && t.termin < DATA.today && t.entscheid !== "Im Plan" ? "late" : ""}" draggable="true" data-tdrag="${esc(t.id)}"><input type="checkbox" data-sel="${esc(t.id)}" aria-label="${esc(t.titel)} wählen" ${sel.has(t.id) ? "checked" : ""}>
        <select class="inl" data-inl="entscheid" data-id="${esc(t.id)}" aria-label="Entscheid">${TSTAT.map(o => `<option ${o === t.entscheid ? "selected" : ""}>${esc(o)}</option>`).join("")}</select>
        <button class="lnk" data-open="${esc(t.id)}"><span class="t">${esc(t.titel)}</span><span class="sub">${esc(t.art)}${withMarke ? " · " + esc(t.marke.join(", ")) : ""} · ${esc(t.quelle || "")}${(t.tags || []).length ? " · " + t.tags.map(x => "#" + esc(x)).join(" ") : ""}</span></button>
        <input class="inl" type="date" data-inl="termin" data-id="${esc(t.id)}" value="${esc(t.termin || "")}" aria-label="Termin"></li>`).join("") : `<li class="tr"><span></span><span></span><span class="sub">Leer: Einträge hierher ziehen.</span></li>`}</ul></details>`).join("") + `<div class="bulk" id="bulk" hidden></div>`;
}
function bulkBar() {
  const b = $("#bulk"); if (!b) return;
  if (!sel.size) { b.hidden = true; return; }
  const gs = ["", ...allGroups()];
  b.hidden = false;
  b.innerHTML = `<b>${sel.size} gewählt</b>
    <label>Gruppe<select data-bk="gruppe"><option value="">wählen …</option>${gs.map(g => `<option value="${esc(g || "\u0000")}">${esc(g || "Ohne Gruppe")}</option>`).join("")}</select></label>
    <label>Entscheid<select data-bk="entscheid"><option value="">wählen …</option>${TSTAT.map(o => `<option>${esc(o)}</option>`).join("")}</select></label>
    <label>Art<select data-bk="art"><option value="">wählen …</option>${["Trend", "Gesprächsthema", "Idee"].map(o => `<option>${esc(o)}</option>`).join("")}</select></label>
    <label>Marke dazu<select data-bk="marke"><option value="">wählen …</option>${["Alle", ...BRANDS].map(o => `<option>${esc(o)}</option>`).join("")}</select></label>
    <label>Termin<input type="date" data-bk="termin"></label>
    <label>Tag dazu<input type="text" data-bk="tag" placeholder="Tag, Enter" size="10"></label>
    <button class="btn" data-bk="plan" type="button">Als Idee in den Plan (${esc(brand)})</button>
    <button class="btn ghost" data-bk="inspo" type="button">Als Inspo ablegen</button>
    <button class="lnk" data-bk="none" type="button">Auswahl aufheben</button>`;
}
async function moveTrends(ids, field, value) {
  await api("/api/bulk", {dateien: ids, felder: {[field]: value}});
  sel.clear(); DATA = null; await route();
}
function groupForm(name) {
  const neu = !name, dlg = $("#dlg");
  dlg.innerHTML = `<form method="dialog"><button class="x" aria-label="Schliessen">Schliessen</button></form>
    <h1>${neu ? "Neue Gruppe" : "Gruppe bearbeiten"}</h1>
    <form id="gf" class="eform"><label>Name<input name="name" value="${esc(name || "")}"></label>
    <label>Zusammenfassung (zwei Sätze, über alle Marken)<textarea name="text" rows="5">${esc((DATA.trendgruppen || {})[name] || "")}</textarea></label>
    <p class="sub" id="emsg">${neu ? "" : "Beim Umbenennen ziehen alle Trends der Gruppe mit."}</p>
    <div class="filters"><button class="btn" type="submit">Speichern</button>${neu ? "" : `<button class="danger" id="gdel" type="button">Gruppe löschen</button>`}</div></form>`;
  dlg.showModal();
  $("#gf").addEventListener("submit", async ev => {
    ev.preventDefault(); const fd = new FormData(ev.target);
    try { await api("/api/gruppe", {name: fd.get("name"), text: fd.get("text"), alt: name || null}); openG.add(fd.get("name").trim()); DATA = null; dlg.close(); route(); }
    catch (x) { $("#emsg").textContent = x.message; }
  });
  $("#gdel")?.addEventListener("click", async ev => {
    const b = ev.currentTarget;
    if (b.dataset.sure !== "1") { b.dataset.sure = "1"; b.textContent = "Sicher? Die Trends bleiben, ohne Gruppe"; return; }
    try { await api("/api/gruppe_loeschen", {name}); DATA = null; dlg.close(); route(); } catch (x) { $("#emsg").textContent = x.message; }
  });
}
function bindTrends() {
  const app = $("#app");
  app.addEventListener("click", ev => { const g = ev.target.closest("[data-gedit]"); if (g) { ev.preventDefault(); groupForm(g.dataset.gedit); } });
  app.addEventListener("keydown", async ev => {
    const t = ev.target.closest("input[data-bk=tag]"); if (!t || ev.key !== "Enter" || !t.value.trim()) return;
    ev.preventDefault();
    try { await api("/api/bulk", {dateien: [...sel], felder: {}, tag_dazu: t.value.trim()}); sel.clear(); DATA = null; await route(); } catch (x) { alert(x.message); }
  });
  app.addEventListener("change", ev => {
    const inl = ev.target.closest("[data-inl]");
    if (inl) { (async () => { try { await api("/api/update", {datei: inl.dataset.id, felder: {[inl.dataset.inl]: inl.value}, teile: {}}); DATA = null; await route(); } catch (x) { alert(x.message); } })(); return; }
    const c = ev.target.closest("input[data-sel]"); if (c) { c.checked ? sel.add(c.dataset.sel) : sel.delete(c.dataset.sel); return bulkBar(); }
    const g = ev.target.closest("input[data-selgrp]");
    if (g) { const ids = [...g.closest("details").querySelectorAll("input[data-sel]")].map(x => x.dataset.sel); ids.forEach(i => g.checked ? sel.add(i) : sel.delete(i)); g.closest("details").querySelectorAll("input[data-sel]").forEach(x => x.checked = g.checked); return bulkBar(); }
    const k = ev.target.closest("[data-bk]"); if (!k || !k.value || k.dataset.bk === "tag") return;
    const ids = [...sel];
    (async () => { try {
      if (k.dataset.bk === "gruppe") await api("/api/bulk", {dateien: ids, felder: {gruppe: k.value === "\u0000" ? "" : k.value}});
      else if (k.dataset.bk === "marke") await api("/api/bulk", {dateien: ids, felder: {}, marke_dazu: k.value});
      else await api("/api/bulk", {dateien: ids, felder: {[k.dataset.bk]: k.value}});
      sel.clear(); DATA = null; await route();
    } catch (x) { alert(x.message); } })();
  });
  app.addEventListener("click", async ev => {
    const b = ev.target.closest("button[data-bk]"); if (!b) return;
    const ids = [...sel];
    try {
      if (b.dataset.bk === "none") { sel.clear(); return route(); }
      if (b.dataset.bk === "plan" || b.dataset.bk === "inspo") {
        for (const id of ids) await api("/api/convert", {datei: id, art: b.dataset.bk === "plan" ? "Plan" : "Inspo", marke: brand});
        sel.clear(); DATA = null; await route();
      }
    } catch (x) { alert(x.message); }
  });
  let drag = null;
  app.addEventListener("dragstart", ev => { const r = ev.target.closest("[data-tdrag]"); if (!r) return; drag = r.dataset.tdrag; ev.dataTransfer.setData("text/plain", drag); ev.dataTransfer.effectAllowed = "move"; r.classList.add("drag"); });
  app.addEventListener("dragend", ev => { drag = null; app.querySelectorAll(".drag,.over").forEach(x => x.classList.remove("drag", "over")); });
  app.addEventListener("dragover", ev => { const d = ev.target.closest("details.tg"); if (!d || !drag || !d.dataset.fld) return; ev.preventDefault(); d.classList.add("over"); });
  app.addEventListener("dragleave", ev => { const d = ev.target.closest("details.tg"); if (d && !d.contains(ev.relatedTarget)) d.classList.remove("over"); });
  app.addEventListener("drop", async ev => {
    const d = ev.target.closest("details.tg"); if (!d || !drag || !d.dataset.fld) return;
    ev.preventDefault(); const ids = sel.has(drag) ? [...sel] : [drag]; drag = null;
    try { openG.add(d.dataset.grp); await moveTrends(ids, d.dataset.fld, d.dataset.grp); } catch (x) { alert(x.message); }
  });
}
const trendHead = (title, lede, all, scope) => {
  const art = all.filter(t => artF === "Alle" || t.art === artF);
  return `<div class="headrow"><h1>${title}</h1><div class="filters"><button class="btn ghost" id="newgrp" type="button">Neue Gruppe</button><button class="btn" data-new="Trends">Neuer Eintrag</button></div></div>
  <div class="filters scope"><a href="#trends" aria-pressed="${scope === "marke"}">Nur ${esc(brand)}</a><a href="#alle" aria-pressed="${scope === "alle"}">Für alle Marken</a></div>
  <div class="filters" id="af">${ARTEN.map(([v, t]) => `<button aria-pressed="${v === artF}" data-a="${esc(v)}">${esc(t)} ${v === "Alle" ? all.length : all.filter(x => x.art === v).length}</button>`).join("")}</div>
  <p class="lede">${lede}</p>
  <div class="filters" id="tf">${["Alle", ...TSTAT].map(st => `<button aria-pressed="${st === effF(art)}" data-t="${esc(st)}">${esc(st)}${st === "Alle" ? "" : " " + art.filter(t => t.entscheid === st).length}</button>`).join("")}</div>
  <div class="ctls">${ctl("c-grp", "Gruppieren nach", GRPBY, grpBy)}${ctl("c-sort", "Sortieren nach", TSORT, sortBy)}${tagsOf(all).length ? ctl("c-tag", "Tag", [["", "alle"], ...tagsOf(all).map(x => [x, x])], tagF) : ""}</div>`;
};
function trendView(all, title, lede, scope) {
  const art = all.filter(t => artF === "Alle" || t.art === artF);
  return trendHead(title, lede, all, scope) + trendList(art, false);
}
function viewTrends() {
  const all = DATA.trends.filter(t => t.marke.includes(brand));
  const sig = DATA.signale.filter(x => x.marke.includes(brand));
  const nAlle = DATA.trends.filter(t => t.marke.includes("Alle")).length;
  return trendView(all, `Trends für ${esc(brand)}`, `${all.length} Einträge nur für diese Marke, nach Art getrennt: Trends sind Muster auf den Plattformen, Gesprächsthemen sind aktuelle Anlässe, Ideen sind Übertragungen auf diese Marke. ${nAlle} weitere gelten für alle Marken.`, "marke") +
    (sig.length ? `<h2 style="margin-top:32px">Signale (${sig.length})</h2><ul class="list tl">${sig.map(t => `<li><span class="when">${esc(t.datum || "")}</span><button class="lnk" data-open="${esc(t.id)}"><span class="t">${esc(t.titel)}</span></button></li>`).join("")}</ul>` : "");
}
function viewAlle() {
  const all = DATA.trends.filter(t => t.marke.includes("Alle"));
  return trendView(all, "Für alle Marken", `${all.length} Einträge, die für alle Marken gelten${BRANDS.length ? " (" + BRANDS.map(esc).join(", ") + ")" : ""}. Jede Marke setzt sie in ihrem eigenen Ton um.`, "alle");
}

let draft = null;
function viewLink() {
  return `<h1>Link ablegen</h1>
  <p class="lede">TikTok-Link einfügen. Claude liest, was ohne Login sichtbar ist, schreibt Titel, Beleg und Nachbau-Skizze und legt den Eintrag als Datei im Vault ab, mit Titelbild wenn lesbar.</p>
  <div class="panel">
    <label for="u">Link zum Beitrag</label>
    <input id="u" type="url" placeholder="https://www.tiktok.com/@konto/video/…" autocomplete="off">
    <div class="row"><button class="btn" id="go">Analysieren</button></div>
    <div id="res"></div>
  </div>`;
}

function viewEingang() {
  return `<h1>Eingang</h1>
  <p class="lede">Alles, was dir für Social Media begegnet, kommt hier hinein: Links zu TikToks und Reels, Screenshots, Videodateien, PDFs, Artikel. Claude ordnet es ein: ein Beitrag zum Nachbauen wird Inspo, eine Beobachtung wird Signal, Wissen wird Notiz im Vault. Marke: <b>${esc(brand)}</b>.</p>
  <div class="panel">
    <div class="dropbox" id="dropbox" tabindex="0" role="button" aria-label="Dateien hierher ziehen oder auswählen">
      <b>Hier ablegen</b><span>Dateien hineinziehen, Link oder Text einfügen (Strg+V) oder klicken zum Auswählen</span>
      <input type="file" id="eingfile" multiple hidden>
    </div>
    <label for="eingtext">Link oder Text</label>
    <textarea id="eingtext" rows="3" placeholder="https://www.tiktok.com/@konto/video/…"></textarea>
    <div class="row"><button class="btn" id="eingsend" type="button">Ablegen</button></div>
    <div id="eingres" role="status" aria-live="polite"></div>
  </div>`;
}
function bindEingang() {
  const box = $("#dropbox"), fin = $("#eingfile"), res = $("#eingres");
  async function senden(items) {
    if (!items.length) return;
    const b = $("#eingsend"); b.disabled = true;
    res.innerHTML = `<div class="skel"></div><div class="skel" style="width:70%"></div><p class="sub">Claude liest und ordnet ein (${items.length} ${items.length === 1 ? "Stück" : "Stücke"}).</p>`;
    try {
      const j = await post("/api/eingang", {items, marke: brand});
      DATA = null;
      res.innerHTML = `<div class="panel"><p style="white-space:pre-wrap">${esc(j.antwort)}</p>${j.geaendert.length ? `<p class="sub">Angelegt: ${j.geaendert.map(esc).join(", ")}</p>` : ""}</div>`;
      $("#eingtext").value = "";
    } catch (e) { res.innerHTML = `<p class="err">${esc(e.message)}</p>`; }
    b.disabled = false;
  }
  async function ausDateien(files) {
    const items = [];
    for (const f of files) items.push({name: f.name || "Datei", typ: f.type, daten: await readUrl(f)});
    return items;
  }
  box.onclick = () => fin.click();
  box.onkeydown = ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); fin.click(); } };
  fin.onchange = async () => { senden(await ausDateien([...fin.files])); fin.value = ""; };
  box.addEventListener("dragover", ev => { ev.preventDefault(); box.classList.add("over"); });
  box.addEventListener("dragleave", () => box.classList.remove("over"));
  box.addEventListener("drop", async ev => {
    ev.preventDefault(); ev.stopPropagation(); box.classList.remove("over");
    const items = await ausDateien([...(ev.dataTransfer.files || [])]);
    const t = (ev.dataTransfer.getData("text/uri-list") || ev.dataTransfer.getData("text/plain") || "").trim();
    if (t && !items.length) items.push({text: t});
    senden(items);
  });
  $("#eingsend").onclick = () => { const t = $("#eingtext").value.trim(); if (t) senden([{text: t}]); };
}
document.addEventListener("paste", async ev => {
  if (location.hash !== "#eingang" || document.activeElement?.id === "eingtext") return;
  const f = [...(ev.clipboardData?.files || [])]; const t = ev.clipboardData?.getData("text") || "";
  if (!f.length && !t.trim()) return;
  ev.preventDefault();
  const items = []; for (const x of f) items.push({name: x.name && x.name !== "image.png" ? x.name : "screenshot.png", typ: x.type, daten: await readUrl(x)});
  if (t.trim()) items.push({text: t.trim()});
  const b = $("#eingres"); if (!b) return;
  try { b.innerHTML = `<div class="skel"></div><p class="sub">Claude liest und ordnet ein.</p>`; const j = await post("/api/eingang", {items, marke: brand}); DATA = null; b.innerHTML = `<div class="panel"><p style="white-space:pre-wrap">${esc(j.antwort)}</p></div>`; }
  catch (e) { b.innerHTML = `<p class="err">${esc(e.message)}</p>`; }
});
function renderDraft(d) {
  const i = d.info || {};
  $("#res").innerHTML = `<div class="field"><label>Titel</label><input type="text" id="f-titel" value="${esc(d.titel)}"></div>
   <div class="field"><label>Account</label><input type="text" id="f-account" value="${esc(d.account)}"></div>
   <div class="field"><label>Beleg (was gelesen wurde, was nicht)</label><textarea id="f-beleg">${esc(d.beleg)}</textarea></div>
   <div class="field"><label>Nachbau-Skizze</label><textarea id="f-skizze">${esc(d.skizze)}</textarea></div>
   <p class="sub">Gesehen: ${esc(i.gesehen || "nicht gesehen")}. Titelbild: ${i.cover ? "gefunden" : "nicht lesbar"}. Marke: ${esc(d.marke)}.</p>
   <div class="row"><button class="btn" id="save">Ablegen</button><button class="btn ghost" id="again">Verwerfen</button></div>`;
  $("#again").onclick = () => { draft = null; $("#res").innerHTML = ""; };
  $("#save").onclick = async () => {
    const b = $("#save"); b.disabled = true; b.textContent = "Speichert…";
    const body = Object.assign({}, d, {titel: $("#f-titel").value, account: $("#f-account").value, beleg: $("#f-beleg").value, skizze: $("#f-skizze").value});
    try {
      const r = await post("/api/save", body);
      $("#res").insertAdjacentHTML("beforeend", `<p class="ok">Abgelegt als <code>${esc(r.datei)}</code>. Die Datei liegt im Ordner Daten/Inspo.</p>`);
      DATA = null;
    } catch (e) { $("#res").insertAdjacentHTML("beforeend", `<p class="err">${esc(e.message)}</p>`); b.disabled = false; b.textContent = "Ablegen"; }
  };
}
async function post(url, body) {
  const r = await fetch(url, {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)});
  const j = await r.json(); if (!r.ok) throw new Error(j.fehler || "Fehler"); return j;
}
function bindLink() {
  $("#go").onclick = async () => {
    const url = $("#u").value.trim(); if (!url) return;
    const b = $("#go"); b.disabled = true; b.textContent = "Liest…";
    $("#res").innerHTML = `<div class="skel"></div><div class="skel" style="width:70%"></div><div class="skel" style="width:85%"></div>`;
    try { draft = await post("/api/analyze", {url, marke: brand}); renderDraft(draft); }
    catch (e) { $("#res").innerHTML = `<p class="err">${esc(e.message)}</p>`; }
    b.disabled = false; b.textContent = "Analysieren";
  };
}

async function api(url, body) { return post(url, body); }
const TRENDSTAT = ["Offen", "Im Vorrat", "Im Plan", "Gestrichen"];
const SCHEMA = {
  Effekte: {name: "Effekt, Übergang oder Video-Stil", f: [["titel", "Name"], ["art", "Art", EART], ["marke", "Marke", "marke"], ["status", "Status", ESTAT], ["moment", "Wann im Video", EMOMENT], ["link", "Beispiel-Link"], ["bild", "Bild oder Standbild", "bild"]], p: ["Beschreibung", "Umsetzung", "Beleg", "Notiz"]},
  Trends: {name: "Trend", f: [["titel", "Titel"], ["marke", "Marke", "marke"], ["art", "Art", ["Trend", "Gesprächsthema", "Idee"]], ["gruppe", "Gruppe", () => ["", ...allGroups()]], ["entscheid", "Entscheid", TRENDSTAT], ["termin", "Termin (umsetzen oder posten bis)"], ["quelle", "Quelle", ["eigene Messung", "zweite Hand", "offiziell"]]], p: ["Beleg", "Grund", "Übertragung offen", "Link"]},
  Inspo: {name: "Inspo", f: [["titel", "Titel"], ["marke", "Marke", "marke"], ["status", "Status", ISTAT], ["termin", "Termin (nachbauen bis)"], ["format", "Format"], ["account", "Account"], ["link", "Link"], ["bild", "Vorschaubild", "bild"]], p: ["Nachbau-Skizze", "Beleg", "Notiz"]},
  Plan: {name: "Beitrag", f: [["titel", "Titel"], ["marke", "Marke", "marke"], ["format", "Format"], ["status", "Status", () => pstat()], ["termin", "Termin oder Datum des Posts"], ["hook", "Hook"], ["link", "Link zum gepostetem Beitrag"], ["aufrufe", "Aufrufe"], ["gespeichert", "Gespeichert"], ["geteilt", "Geteilt"], ["video", "Videodatei (Name oder Pfad auf deinem Computer)"], ["bild", "Titelbild", "bild"]], p: ["Notiz", "Was gelernt"]},
  Kompass: {name: "Karte", f: [["titel", "Titel"], ["marke", "Marke", "marke"], ["bereich", "Bereich", ["Richtung", "Was zieht", "Was den Unterschied macht", "Out of the box"]], ["reihenfolge", "Reihenfolge (Zahl)"]], p: ["Text", "Beleg"]},
  Signale: {name: "Signal", f: [["titel", "Titel"], ["marke", "Marke", "marke"], ["quelle", "Quelle", ["eigene Messung", "zweite Hand", "offiziell"]], ["link", "Link"]], p: ["Beleg"]},
};
const PART_KEY = h => h.toLowerCase().replace(/ü/g, "ue").replace(/ö/g, "oe").replace(/ä/g, "ae").replace(/[- ]/g, "_");
const FIELD_OK = /^[a-z_]{2,24}$/;
const DATEKEYS = ["termin", "datum"];
const KNOWN = new Set(["id", "datei", "notion", "stand", "bild", "tags", "skizze", "beleg", "notiz", "text", "grund", "uebertragung_offen", "was_gelernt", "link", "eingang", "gesehen", "quelle", "content_art", "wann", "plattform", "herkunft", "vault", "quelle_eintrag", "reihenfolge", "hook", "video", "nachbau_skizze", "aufrufe", "gespeichert", "geteilt", "marke", "titel"]);
const keySlug = s => s.toLowerCase().replace(/ü/g, "ue").replace(/ö/g, "oe").replace(/ä/g, "ae").replace(/[^a-z]+/g, "_").replace(/^_+|_+$/g, "").slice(0, 24);
function editForm(kind, e) {
  const sc = SCHEMA[kind], neu = !e;
  e = e || {marke: [brand], entscheid: "Offen", status: kind === "Inspo" ? "Neu" : kind === "Effekte" ? "Gesehen" : kind === "Plan" ? "Idee" : "", art: kind === "Effekte" ? (effArt !== "Alle" ? effArt : "Effekt") : artF !== "Alle" ? artF : "Idee", datum: DATA.today, tags: []};
  const dlg = $("#dlg");
  const custom = neu ? [] : Object.keys(e).filter(k => !KNOWN.has(k) && !(e.abschnitte || []).some(([h]) => PART_KEY(h) === k) && !sc.f.some(f => f[0] === k) && e[k] != null && typeof e[k] !== "object" && FIELD_OK.test(k));
  const field = ([k, label, opt]) => {
    const v = e[k] == null ? "" : e[k];
    if (opt === "marke") return `<fieldset><legend>${label}</legend>${["Alle", ...BRANDS].filter(m => m !== "Alle" || kind === "Trends" || kind === "Effekte").map(m => `<label class="chk"><input type="checkbox" name="${k}" value="${esc(m)}" ${[].concat(v).includes(m) ? "checked" : ""}>${esc(m)}</label>`).join("")}</fieldset>`;
    if (opt === "bild") return `<fieldset class="bildbox"><legend>${label}</legend>${e.bild ? `<img class="eprev" src="${esc(e.bild)}" alt="">` : `<p class="sub">Noch kein Bild. Datei wählen, Strg+V oder ein Bild auf die Kachel ziehen.</p>`}<input type="file" name="bildfile" accept="image/*">${!neu && e.link ? `<button class="btn ghost" type="button" id="bholen">Bild vom Link holen</button>` : ""}${!neu && e.bild ? `<button class="btn ghost" type="button" id="bweg">Bild entfernen</button>` : ""}</fieldset>`;
    const list = typeof opt === "function" ? opt() : opt;
    if (list) return `<label>${label}<select name="${k}">${[...new Set([...list, v])].map(o => `<option ${o === v ? "selected" : ""}>${esc(o)}</option>`).join("")}</select></label>`;
    if (DATEKEYS.includes(k)) return `<label>${label}<input type="date" name="${k}" value="${esc(v)}"></label>`;
    return `<label>${label}<input name="${k}" value="${esc(v)}"></label>`;
  };
  const kindOf = neu ? kind : e.datei.split("/")[0];
  const known = new Set([...sc.p.map(h => h.toLowerCase()), e.titel ? e.titel.toLowerCase() : ""]);
  const extra = neu ? [] : (e.abschnitte || []).filter(([h]) => !known.has(h.toLowerCase()) && !known.has(PART_KEY(h)) && !sc.p.some(q => PART_KEY(q) === PART_KEY(h)));
  dlg.innerHTML = `<form method="dialog"><button class="x" aria-label="Schliessen">Schliessen</button></form>
    <h1>${neu ? "Neu: " + sc.name : esc(e.titel)}</h1>
    ${neu ? "" : `<p class="sub">${esc(sc.name)} · ${esc(e.datei)}${e.link ? ` · <a href="${esc(e.link)}" target="_blank" rel="noopener">Original öffnen</a>` : ""} · Änderungen werden beim Verlassen eines Feldes gespeichert.</p>`}
    <form id="ef" class="eform">${sc.f.map(field).join("")}
    <label>Tags (mit Komma trennen)<input name="tags" value="${esc((e.tags || []).join(", "))}" placeholder="z. B. Dezember, Reel, Sound"></label>
    ${sc.p.map(h => `<label>${esc(h)}<textarea name="p:${esc(h)}" rows="${h === "Link" ? 1 : h === "Notiz" ? 8 : 5}">${esc(e[PART_KEY(h)] || "")}</textarea></label>`).join("")}
    ${extra.map(([h, t]) => `<label>${esc(h)} <span class="sub">(leeren = Abschnitt löschen)</span><textarea name="x:${esc(h)}" rows="5">${esc(t)}</textarea></label>`).join("")}
    <fieldset class="newf"><legend>Eigenen Abschnitt hinzufügen</legend><input name="newhead" placeholder="Überschrift, z. B. Ablauf, Musik, Drehort"><textarea name="newtext" rows="3" placeholder="Text"></textarea></fieldset>
    ${custom.length ? `<fieldset><legend>Eigene Felder</legend>${custom.map(k => `<label>${esc(k.replace(/_/g, " "))}<input name="c:${esc(k)}" value="${esc(e[k])}"></label>`).join("")}</fieldset>` : ""}
    <fieldset class="newf"><legend>Eigenes Feld hinzufügen</legend><input name="newkey" placeholder="Name, z. B. Priorität"><input name="newval" placeholder="Wert"></fieldset>
    <p class="sub" id="emsg" role="status"></p>
    <div class="filters">${neu ? `<button class="btn" type="submit">Speichern</button>` : `<button class="btn" type="button" id="done">Fertig</button>`}</div></form>
    ${neu || !["Trends", "Signale", "Inspo"].includes(kindOf) ? "" : `<h2>Weiterverarbeiten</h2><div class="filters" id="conv"><button class="btn ghost" data-art="Plan" type="button">Als Idee in den Plan (${esc(brand)})</button>${kindOf === "Inspo" ? "" : `<button class="btn ghost" data-art="Inspo" type="button">Als Inspo ablegen</button>`}</div>`}
    ${neu ? "" : `<div class="filters" style="margin-top:14px"><button id="del" class="danger" type="button">Löschen</button></div>`}`;
  if (!neu) { openId = e.datei; dlg.dataset.id = e.datei; }
  if (!dlg.open) dlg.showModal();
  const form = $("#ef");
  async function collect() {
    const fd = new FormData(form), felder = {}, teile = {};
    for (const [k, , o] of sc.f) {
      if (o === "bild") continue;
      const all = fd.getAll(k);
      felder[k] = form.querySelectorAll(`input[type=checkbox][name="${k}"]`).length ? all : (all[0] || "");
    }
    felder.tags = (fd.get("tags") || "").split(",").map(s => s.trim()).filter(Boolean);
    for (const h of sc.p) teile[h] = fd.get("p:" + h) || "";
    for (const [h] of extra) teile[h] = fd.get("x:" + h) || "";
    const nh = (fd.get("newhead") || "").trim(), nt = (fd.get("newtext") || "").trim();
    if (nh && nt && !/^(#|\n)/.test(nh)) teile[nh.replace(/\s+/g, " ").slice(0, 60)] = nt;
    for (const k of custom) { const v = fd.get("c:" + k); if (v !== String(e[k])) felder[k] = v; }
    const nk = keySlug(fd.get("newkey") || ""), nv = (fd.get("newval") || "").trim();
    if (nk && nv) felder[nk] = nv;
    if (!felder.titel.trim()) throw new Error("Titel fehlt.");
    if (felder.marke && !felder.marke.length) throw new Error("Mindestens eine Marke wählen.");
    const file = form.querySelector("input[name=bildfile]")?.files[0];
    if (file) { felder.bild = (await api("/api/upload", {name: file.name, daten: await readUrl(file)})).datei; form.querySelector("input[name=bildfile]").value = ""; }
    return {felder, teile};
  }
  if (neu) {
    form.addEventListener("submit", async ev => {
      ev.preventDefault();
      try { const {felder, teile} = await collect(); await api("/api/create", {art: kind, felder, teile}); DATA = null; dlg.close(); route(); }
      catch (x) { $("#emsg").textContent = x.message; }
    });
    return;
  }
  let busy = false, again = false;
  async function autosave() {
    if (busy) { again = true; return; }
    busy = true; $("#emsg").textContent = "Speichert …";
    let reopen = false;
    try {
      const neuAbschnitt = !!(form.querySelector("[name=newhead]").value.trim() && form.querySelector("[name=newtext]").value.trim());
      const neuFeld = !!(form.querySelector("[name=newkey]").value.trim() && form.querySelector("[name=newval]").value.trim());
      const {felder, teile} = await collect();
      reopen = neuAbschnitt || neuFeld || !!felder.bild;
      await api("/api/update", {datei: e.datei, felder, teile});
      DATA = null;
      if (!reopen) { $("#emsg").textContent = "Gespeichert."; route(); }
    } catch (x) { $("#emsg").textContent = x.message; }
    busy = false;
    if (reopen) { const id = e.id; await route(); detail(id); return; }
    if (again) { again = false; autosave(); }
  }
  form.addEventListener("change", autosave);
  form.addEventListener("submit", ev => ev.preventDefault());
  $("#done").addEventListener("click", () => dlg.close());
  $("#bholen")?.addEventListener("click", async () => {
    $("#emsg").textContent = "Hole Bild …";
    try { await api("/api/bild_holen", {datei: e.datei}); const id = e.id; DATA = null; await route(); detail(id); }
    catch (x) { $("#emsg").textContent = x.message; }
  });
  $("#bweg")?.addEventListener("click", async () => {
    try { await api("/api/update", {datei: e.datei, felder: {bild: ""}, teile: {}}); const id = e.id; DATA = null; await route(); detail(id); }
    catch (x) { $("#emsg").textContent = x.message; }
  });
  $("#conv")?.addEventListener("click", async ev => {
    const b = ev.target.closest("button[data-art]"); if (!b) return;
    try {
      if (kindOf === "Inspo") await api("/api/to_plan", {datei: e.datei, status: "Idee", marke: brand});
      else await api("/api/convert", {datei: e.datei, art: b.dataset.art, marke: brand});
      DATA = null; dlg.close(); route();
    } catch (x) { $("#emsg").textContent = x.message; }
  });
  $("#del").addEventListener("click", async ev => {
    const b = ev.currentTarget;
    if (b.dataset.sure !== "1") { b.dataset.sure = "1"; b.textContent = "Sicher? Nochmals klicken"; return; }
    try { await api("/api/delete", {datei: e.datei}); DATA = null; dlg.close(); route(); }
    catch (x) { $("#emsg").textContent = x.message; }
  });
}
function detail(id) {
  const e = DATA.inspo.concat(DATA.plan, DATA.trends, DATA.signale, DATA.kompass, DATA.effekte || []).find(x => x.id === id); if (!e) return;
  editForm(e.datei.split("/")[0], e);
}
document.addEventListener("click", e => { const n = e.target.closest("[data-new]"); if (n) editForm(n.dataset.new, null); });
$("#newbtn").addEventListener("click", () => {
  const dlg = $("#dlg"), kinds = [["Trends", "Trend, Gesprächsthema oder Idee"], ["Inspo", "Inspo (Video zum Nachbauen)"], ["Plan", "Beitrag im Plan"], ["Effekte", "Effekt, Übergang oder Video-Stil"], ["Signale", "Signal"], ["Kompass", "Kompass-Karte"], ["Gruppe", "Trend-Gruppe"]];
  dlg.innerHTML = `<form method="dialog"><button class="x" aria-label="Schliessen">Schliessen</button></form><h1>Neu für ${esc(brand)}</h1><div class="newlist">${kinds.map(([k, t]) => `<button class="btn ghost" data-nk="${k}" type="button">${esc(t)}</button>`).join("")}</div>`;
  dlg.showModal();
  dlg.querySelector(".newlist").addEventListener("click", ev => { const b = ev.target.closest("[data-nk]"); if (!b) return; if (b.dataset.nk === "Gruppe") groupForm(null); else editForm(b.dataset.nk, null); });
});
document.addEventListener("click", ev => {
  const o = ev.target.closest("[data-open]"); if (o) detail(o.dataset.open);
  if (ev.target.id === "dlg") ev.target.close();
});

// ---- Ablauf: gefuehrter Durchgang in vier Schritten --------------------------
let abStep = 0;
const AB_STEPS = [["Marke", "Deine Marke"], ["Hooks", "Sechs Hooks"], ["Woche", "Die Woche"], ["Alles", "Eine Idee, jeder Kanal"]];
function abImg(x, alt) {
  return x && x.bild ? `<img loading="lazy" src="${esc(x.bild)}" alt="${esc(alt || x.titel)}" onerror="this.remove()">` : "";
}
function abCard(x, fallback, extra) {
  const img = abImg(x);
  const txt = x.hook || x.titel;
  return `<button class="ab-card ${img ? "" : "ab-noimg"}" data-open="${esc(x.id)}">${img}<span class="ab-tag">${esc(extra || x.format || "")}</span><span class="ab-txt">${esc(txt)}</span></button>`;
}
const abKurz = (t, n) => t.length <= n ? t : t.slice(0, n).replace(/\s+\S*$/, "") + " …";
function abKopf(titel, notiz) {
  return `<h1 class="ab-h">${titel}</h1><span class="ab-hand">${esc(notiz)}</span>`;
}
function viewAblauf() {
  const insp = inspoOf().filter(i => i.bild), plan = planOf(), today = new Date(DATA.today);
  const pick = n => insp.length ? insp[n % insp.length] : null;
  const held = insp.find(i => i.status === "Im Plan") || insp[0];
  const komp = DATA.kompass.filter(k => [].concat(k.marke).includes(brand)).sort((a, b) => a.reihenfolge - b.reihenfolge);
  let body = "";
  if (abStep === 0) {
    const rich = komp.find(k => k.bereich === "Richtung");
    const grp = ["Was zieht", "Was den Unterschied macht", "Out of the box"].map(bg => ({bg, items: komp.filter(k => k.bereich === bg)})).filter(g => g.items.length);
    body = abKopf("Deine <em>Marke</em>", "einmal festgelegt, überall genutzt") +
      (rich ? `<button class="ab-richtung" data-open="${esc(rich.id)}"><span class="ab-k">Richtung</span><span class="ab-satz">${esc(rich.titel)}</span><span class="ab-sub">${esc(abKurz(rich.text || "", 220))}</span></button>` : `<p class="hint">Für ${esc(brand)} ist noch keine Richtung im Kompass eingetragen.</p>`) +
      `<div class="ab-gruppen">${grp.map(g => `<div class="ab-gr"><span class="ab-k">${esc(g.bg)}</span><ul>${g.items.slice(0, 5).map(k => `<li><button class="lnk" data-open="${esc(k.id)}">${esc(k.titel)}</button></li>`).join("")}</ul></div>`).join("")}</div>`;
  } else if (abStep === 1) {
    const mitHook = plan.filter(p => p.hook);
    const rest = inspoOf().filter(i => !mitHook.some(p => p.titel === i.titel));
    const six = mitHook.concat(rest).slice(0, 6);
    body = abKopf("Sechs <em>Hooks</em>", "ein Thema, sechs Anfänge") +
      (six.length ? `<div class="ab-reihe">${six.map((x, n) => abCard(x, pick(n), x.hook ? x.format : "Inspo")).join("")}</div><p class="ab-fuss">Zuerst Hooks aus dem Plan, danach Beispiele aus der Inspo. Ein Klick öffnet den Eintrag.</p>` : `<p class="hint">Noch keine Hooks oder Inspo für ${esc(brand)}.</p>`);
  } else if (abStep === 2) {
    const mit = plan.filter(p => p.termin && p.status !== "Gepostet").map(p => p.termin).sort();
    const wk = d => { const m = new Date(d); m.setDate(m.getDate() - ((m.getDay() + 6) % 7)); m.setHours(12, 0, 0, 0); return m; };
    const dieseW = wk(today), iso0 = d => d.toISOString().slice(0, 10);
    const inW = t => t >= iso0(dieseW) && t <= iso0(new Date(dieseW.getTime() + 6 * 864e5));
    const ziel = mit.find(inW) || mit[mit.length - 1] || iso0(today);
    const mo = wk(ziel);
    const tage = Array.from({length: 7}, (_, n) => { const d = new Date(mo); d.setDate(mo.getDate() + n); return d; });
    const iso = d => d.toISOString().slice(0, 10);
    const col = (d, n) => {
      const ps = plan.filter(p => p.termin === iso(d)).concat(inspoOf().filter(i => i.termin === iso(d) && i.status !== "Im Plan"));
      return `<div class="ab-tag-sp"><span class="ab-wd">${d.toLocaleDateString("de-CH", {weekday: "short"})} <b>${d.getDate()}.</b></span>${ps.length ? ps.map(x => abCard(x, pick(n), x.format || "Beitrag")).join("") : `<div class="ab-frei">frei</div>`}</div>`;
    };
    body = abKopf(`Woche vom <em>${mo.getDate()}.${mo.getMonth() + 1}.</em>`, "in einer Sitzung geplant") + `<div class="ab-woche">${tage.map(col).join("")}</div>`;
  } else {
    const posts = plan.filter(p => p.status !== "Gepostet" && p.termin).sort((a, b) => a.termin.localeCompare(b.termin));
    const next = posts[0] || plan.find(p => p.hook) || plan[0];
    const v = [["Reel", "Das Hauptformat, zuerst gedreht"], ["Karussell", "Fünf Standbilder aus dem Reel mit je einem Satz"], ["Story", "Frage oder Umfrage zum Beitrag"], ["Text", "Drei Sätze für Newsletter oder Aushang"]];
    body = abKopf("Eine <em>Idee</em>, jeder Kanal", "der Reel zuerst, der Rest folgt daraus") +
      (next ? `<div class="ab-faecher"><div class="ab-mitte">${abCard(next, pick(0), next.format || "Reel")}</div><div class="ab-vars">${v.map(([t, d]) => `<div class="ab-var"><b>${t}</b><span>${d}</span></div>`).join("")}</div></div><p class="ab-fuss">Die vier Formate sind Vorschläge für diesen Beitrag. Gespeichert ist nur der Beitrag selbst.</p>` : `<p class="hint">Noch kein Beitrag im Plan für ${esc(brand)}.</p>`);
  }
  const nav = `<div class="ab-nav"><button class="btn ghost" data-abgo="-1" ${abStep === 0 ? "disabled" : ""}>Zurück</button><span class="ab-pos">Schritt ${abStep + 1} von 4</span><button class="btn" data-abgo="1" ${abStep === 3 ? "disabled" : ""}>Weiter</button></div>`;
  return `<div class="ab"><div class="ab-pills" role="tablist">${AB_STEPS.map(([k, t], n) => `<button role="tab" class="ab-pill ${n === abStep ? "on" : n < abStep ? "done" : ""}" data-abstep="${n}" aria-selected="${n === abStep}"><i>${n + 1}</i>${esc(k)}</button>`).join("<span class=\"ab-dash\"></span>")}</div>
    <div class="ab-main${held ? "" : " ab-ohne"}">${held ? `<figure class="ab-held"><img src="${esc(held.bild)}" alt="Vorschau: ${esc(held.titel)}" onerror="this.parentNode.remove()"><figcaption class="ab-hand">${esc(held.titel.slice(0, 48))}</figcaption></figure>` : ""}<div class="ab-body">${body}</div></div>${nav}</div>`;
}
async function route() {
  const v = (location.hash || "#heute").slice(1);
  document.querySelectorAll("#views a").forEach(a => a.setAttribute("aria-current", a.dataset.view === (v === "alle" ? "trends" : v) ? "page" : "false"));
  const app = $("#app");
  if (!DATA) {
    app.innerHTML = `<div class="skel" style="width:40%;height:34px"></div><div class="skel"></div><div class="skel" style="width:80%"></div>`;
    try {
      const r = await fetch("/api/data"); const j = await r.json();
      if (!r.ok) throw new Error(j.fehler || "Daten nicht lesbar");
      DATA = j;
      syncBrands();
      $("#source").textContent = "Dateien im Vault\n" + DATA.today;
      $("#source").style.whiteSpace = "pre";
    } catch (e) { app.innerHTML = `<div class="empty"><b>Daten nicht geladen.</b> ${esc(e.message)}</div>`; return; }
  }
  if (!brand) { app.innerHTML = `<div class="empty"><b>Noch keine Marke angelegt.</b> Lege mit <code>/brandbook</code> eine Marke an. Es entsteht ein Ordner unter <code>Marken/</code>, und die Marke erscheint hier oben.</div>`; return; }
  app.innerHTML = {heute: viewHeute, inspo: viewInspo, plan: viewPlan, board: viewPlan, link: viewLink, eingang: viewEingang}[v]?.() || viewHeute();
  if (v === "inspo") {
    $("#sf")?.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { statusF = b.dataset.s; shown = 12; route(); } });
    $("#pf")?.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { plat = b.dataset.p; shown = 12; route(); } });
    $("#more")?.addEventListener("click", () => { shown += 12; route(); });
    $("#banmelden")?.addEventListener("click", () => {
      const dlg = $("#dlg");
      dlg.innerHTML = `<form method="dialog"><button class="x" aria-label="Schliessen">Schliessen</button></form><h1>Für Bilder anmelden</h1>
        <p class="sub">Es öffnet sich ein eigenes Browserfenster (Chrome oder Edge) nur für das Command Center. Dort meldest du dich einmal an, danach das Fenster schliessen. Das Passwort bleibt in diesem Browserprofil auf deinem Computer, es wird nirgends sonst gespeichert. «Fehlende Bilder holen» liest die Seiten danach mit dieser Anmeldung.</p>
        <div class="filters"><button class="btn" data-lg="https://www.tiktok.com/login" type="button">Bei TikTok anmelden</button><button class="btn" data-lg="https://www.instagram.com/accounts/login/" type="button">Bei Instagram anmelden</button></div><p class="sub" id="emsg" role="status"></p>`;
      dlg.showModal();
      dlg.querySelector(".filters").addEventListener("click", async ev => { const b = ev.target.closest("[data-lg]"); if (!b) return;
        try { await api("/api/anmelden", {url: b.dataset.lg}); $("#emsg").textContent = "Fenster geöffnet. Anmelden, danach das Fenster schliessen und hier «Fehlende Bilder holen» drücken."; }
        catch (x) { $("#emsg").textContent = x.message; } });
    });
    $("#bfehlen")?.addEventListener("click", async ev => {
      const b = ev.currentTarget; b.disabled = true; b.textContent = "Hole Bilder …";
      try { const r = await api("/api/bilder_fehlen", {}); DATA = null; await route(); alert(r.geholt + " Bilder geholt." + (r.nicht.length ? "\nOhne Login nicht lesbar: " + r.nicht.join(", ") + "\nDiese Bilder per Strg+V, Ziehen oder im Eintrag hinzufügen." : "")); }
      catch (x) { alert(x.message); b.disabled = false; }
    });
    $("#i-sort")?.addEventListener("change", e => { inspoSort = e.target.value; route(); });
    $("#i-tag")?.addEventListener("change", e => { tagF = e.target.value; route(); });
  }
  if (v === "trends" || v === "alle") {
    $("#tf")?.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { trendF = b.dataset.t; route(); } });
    $("#af")?.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { artF = b.dataset.a; route(); } });
    $("#c-grp")?.addEventListener("change", e => { grpBy = e.target.value; route(); });
    $("#c-sort")?.addEventListener("change", e => { sortBy = e.target.value; route(); });
    $("#c-tag")?.addEventListener("change", e => { tagF = e.target.value; route(); });
    $("#newgrp")?.addEventListener("click", () => groupForm(null));
    app.querySelectorAll("details.tg").forEach(d => d.addEventListener("toggle", () => d.open ? openG.add(d.dataset.grp) : openG.delete(d.dataset.grp)));
    if (!app.dataset.tb) { app.dataset.tb = "1"; bindTrends(); }
    bulkBar();
  }
  if (v === "effekte") {
    $("#ef-art")?.addEventListener("click", e => { const b = e.target.closest("button"); if (b) { effArt = b.dataset.a; route(); } });
    $("#ef-sort")?.addEventListener("change", e => { effSort = e.target.value; route(); });
    $("#ef-st")?.addEventListener("change", e => { effSt = e.target.value; route(); });
    $("#ef-tag")?.addEventListener("change", e => { tagF = e.target.value; route(); });
    $("#ef-q")?.addEventListener("input", e => { effQ = e.target.value; clearTimeout(window.__eq); window.__eq = setTimeout(async () => { await route(); const q = $("#ef-q"); if (q) { q.focus(); q.setSelectionRange(q.value.length, q.value.length); } }, 250); });
  }
  if (v === "plan" || v === "board") { $("#pm")?.addEventListener("click", e => { const b = e.target.closest("[data-m]"); if (b) { planMode = b.dataset.m; route(); } }); if (planMode === "spalten") bindBoard(); }
  if (v === "ablauf") {
    app.querySelectorAll("[data-abstep]").forEach(b => b.addEventListener("click", () => { abStep = +b.dataset.abstep; route(); }));
    app.querySelectorAll("[data-abgo]").forEach(b => b.addEventListener("click", () => { abStep = Math.max(0, Math.min(3, abStep + +b.dataset.abgo)); route(); }));
  }
  if (v === "eingang") bindEingang();
  if (v === "link") { bindLink(); if (draft) renderDraft(draft); }
}
window.addEventListener("hashchange", route);
applyTheme(); renderBrands(); route();

// ---- Chat mit Claude --------------------------------------------------------
const chatState = {msgs: [], busy: false};
function renderChat() {
  const box = $("#chatlog");
  box.innerHTML = chatState.msgs.length ? chatState.msgs.map(m => `<div class="msg ${m.role}"><p>${esc(m.content).replace(/\n/g, "<br>")}</p>${m.changed && m.changed.length ? `<p class="chg">${m.changed.map(c => esc(c)).join("<br>")}</p>` : ""}</div>`).join("") + (chatState.busy ? `<div class="msg assistant"><p class="skel" style="height:14px;width:60%"></p></div>` : "") :
    `<div class="chint"><b>Frag Claude.</b><p>Er sieht die gewählte Marke, die Ansicht und den offenen Eintrag. Beispiele:</p><ul><li>Lege aus der Inspo «…» einen geplanten Beitrag an.</li><li>Trag beim Beitrag … Aufrufe 4200 und den Link ein.</li><li>Welche offenen Trends passen zum Kompass dieser Marke?</li></ul><p>Löschen geht nur über den Knopf im Eintrag.</p></div>`;
  box.scrollTop = box.scrollHeight;
}
async function sendChat(text) {
  if (!text.trim() || chatState.busy) return;
  chatState.msgs.push({role: "user", content: text.trim()});
  chatState.busy = true; renderChat();
  try {
    const j = await post("/api/chat", {messages: chatState.msgs.map(m => ({role: m.role, content: m.content})), kontext: {marke: brand, ansicht: (location.hash || "#heute").slice(1), offen: $("#dlg").open ? openId : null}});
    chatState.msgs.push({role: "assistant", content: j.antwort || "(keine Antwort)", changed: j.geaendert});
    if (j.geaendert && j.geaendert.length) { DATA = null; chatState.busy = false; renderChat(); await route(); }
  } catch (x) { chatState.msgs.push({role: "assistant", content: "Fehler: " + x.message}); }
  chatState.busy = false; renderChat();
}
$("#chatform").addEventListener("submit", ev => { ev.preventDefault(); const i = $("#chatin"); const t = i.value; i.value = ""; sendChat(t); });
$("#chatin").addEventListener("keydown", ev => { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); $("#chatform").requestSubmit(); } });
$("#chatclear").addEventListener("click", () => { chatState.msgs = []; renderChat(); });
$("#chatbtn").addEventListener("click", () => { const sh = $(".shell"); const on = sh.classList.toggle("chat-on"); $("#chatbtn").setAttribute("aria-pressed", on); try { localStorage.setItem("cc-chat", on ? "1" : "0"); } catch (e) {} });
try { if (localStorage.getItem("cc-chat") === "1") { $(".shell").classList.add("chat-on"); $("#chatbtn").setAttribute("aria-pressed", "true"); } } catch (e) {}
renderChat();

// Bild direkt auf eine Karte legen: Datei ziehen, oder Bild einfügen (Strg+V) über einer Karte oder bei offenem Eintrag.
const readUrl = f => new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = no; r.readAsDataURL(f); });
const entryOf = id => DATA && DATA.inspo.concat(DATA.plan, DATA.effekte || []).find(x => x.id === id);
async function setImage(id, file) {
  const e = entryOf(id);
  if (!e || !file || !/^image\//.test(file.type)) return false;
  try {
    const name = file.name && file.name !== "image.png" ? file.name : "screenshot.png";
    const up = await api("/api/upload", {name, daten: await readUrl(file)});
    await api("/api/update", {datei: e.datei, felder: {bild: up.datei}, teile: {}});
    DATA = null; const open = dlg.open; if (open) dlg.close(); await route(); if (open) detail(id);
    return true;
  } catch (x) { alert("Bild nicht gespeichert: " + x.message); return false; }
}
let hoverId = null;
document.addEventListener("mouseover", ev => { const c = ev.target.closest(".tile[data-open], .bcard[data-open]"); hoverId = c ? c.dataset.open : null; });
const dropTarget = ev => ev.target.closest && ev.target.closest(".tile[data-open], .bcard[data-open]");
document.addEventListener("dragover", ev => {
  if (![...(ev.dataTransfer?.types || [])].includes("Files")) return;
  const c = dropTarget(ev); if (!c) return; ev.preventDefault(); c.classList.add("imgdrop");
});
document.addEventListener("dragleave", ev => { const c = dropTarget(ev); if (c) c.classList.remove("imgdrop"); });
document.addEventListener("drop", ev => {
  const files = ev.dataTransfer?.files; if (!files || !files.length) return;
  const c = dropTarget(ev); if (!c) return;
  ev.preventDefault(); ev.stopPropagation(); c.classList.remove("imgdrop"); setImage(c.dataset.open, files[0]);
}, true);
document.addEventListener("paste", ev => {
  const f = [...(ev.clipboardData?.files || [])].find(x => /^image\//.test(x.type)); if (!f) return;
  if (/^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName)) return;
  const id = dlg.open ? dlg.dataset.id : hoverId; if (!id || !entryOf(id)) return;
  ev.preventDefault(); setImage(id, f);
});
