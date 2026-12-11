/* Sondereffekte für HyperFrames-Kompositionen (Collage-Stil).
 * Alles läuft über eine pausierte GSAP-Timeline und ist deterministisch
 * (fester Zufallsgenerator), damit Vorschau und Render gleich aussehen.
 *
 *   FX.strass(tl, {...})      Strass-Schrift: Steine fliegen ein, setzen sich zur Schrift, funkeln, zerfallen
 *   FX.peel(tl, {...})        Sticker-Peel: eine Szene wird wie ein Aufkleber von der Ecke her abgezogen (silhouette: nur ein freigestellter Sticker)
 *   FX.zerknuellen(tl, {...}) Szene knüllt sich zur weissen Papierkugel, die am Ort verschwindet (wegfliegen: true wirft sie weg)
 *   FX.funkeln(tl, {...})     Vierzackige Glanzsterne poppen auf
 *   FX.strahlen(tl, {...})    Comic-Strahlen hinter einem Objekt, drehen langsam
 * Weitere Effekte im selben Stil:
 *   FX.stempel(tl, {...})     Badge oder Bild knallt wie ein Stempel auf, Bühne wackelt
 *   FX.kritzel(tl, {...})     Handgezeichneter Kreis, Unterstrich oder Pfeil zeichnet sich
 *   FX.schreiben(tl, {...})   Schreibschrift-Zeile schreibt sich von links nach rechts
 *   FX.konfetti(tl, {...})    Konfetti in der Palette fällt durchs Bild
 *   FX.polaroid(tl, {...})    Polaroid fällt ins Bild, das Foto entwickelt sich
 *   FX.flip(tl, {...})        Karte dreht sich um und zeigt die Rückseite
 *   FX.tape(tl, {...})        Washi-Tape klebt ein Element fest
 *   FX.wackeln(tl, {...})     Kurzes Wackeln eines Elements (Aufprall)
 * Effekte für Erklär- und Lernvideos (siehe Wissen/Video/Effekte-Galerie.md):
 *   FX.markenwort(tl, {...})  Wiederkehrendes Wort poppt auf, Sternchen tauchen auf und fallen weg
 *   FX.faecher(tl, {...})     Kartenstapel fliegt ein und fächert sich zum Halbkreis auf
 *   FX.zahl(tl, {...})        Zahl oder kurzer Text baut sich Zeichen für Zeichen auf, eine Linie streicht ihn durch
 *   FX.auswahl(tl, {...})     Varianten erscheinen nebeneinander, eine wird gewählt, gerahmt und betitelt
 *   FX.titel(tl, {...})       Titel in Serifenschrift Wort für Wort, einzelne Wörter kursiv
 *   FX.stift(tl, {...})       Wachsmalstift schreibt ein Wort in Blockbuchstaben, danach Unterstrich
 *   FX.handschrift(tl, {...}) Kurzer Titel erscheint Buchstabe für Buchstabe, leicht gedreht
 *   FX.marker(tl, {...})      Markerstrich zieht sich hinter ein Label
 *   FX.schreibmaschine(tl,{}) Text tippt sich mit Cursor (Aufruf am Schluss)
 *   FX.stapel(tl, {...})      Sammelkarten legen sich versetzt übereinander
 *   FX.raster(tl, {...})      Moodboard-Kacheln setzen sich zum Raster zusammen
 *   FX.verzweigung(tl, {...}) Linien zeichnen sich vom Ursprung zu Vorschaubildern
 *   FX.textmarker(tl, {...})  Karte mit Textzeilen, Textmarker streicht eine Stelle an, optional Kreis
 *   FX.mauszeiger(tl, {...})  Bedienelement mit Auswahlrahmen, Zeiger fährt hin und klickt
 *   FX.zeitleiste(tl, {...})  Schnittspur mit Abspielkopf, Zeiger setzt einen Schnitt
 *   FX.wellenform(tl, {...})  Wellenform mit rotem Abspielkopf
 *   FX.outro(tl, {...})       Abschlusskarte mit Logo oder Wortmarke und Suchfeld
 * Vlog- und Stop-Motion-Effekte:
 *   FX.fensterwechsel(tl, {...})  Freisteller bleibt stehen, in einem Fenster dahinter wechseln Hintergründe mit Wisch-Streifen
 *   FX.schriftwechsel(tl, {...})  Titelstufen wechseln hart die Schrift (Serife kursiv, schmale fette Grotesk), liegen hinter dem Freisteller
 *   FX.papierfigur(tl, {...})     Ausgeschnittene Figur mit weissem Rand wandert in Einzelbildern (Stop-Motion) über eine Papierfläche
 *
 * Alles nur mit Tweens auf Eigenschaften, keine onUpdate-Callbacks: HyperFrames
 * rendert per Seek, und dabei laufen keine Callbacks.
 *
 * Koordinaten in Pixeln der Komposition (1080 x 1920).
 */
(function () {
  const W = 1080, H = 1920;

  function rng(seed) {
    let s = seed >>> 0 || 1;
    return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  }
  function el(tag, cls, parent, css) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (css) Object.assign(e.style, css);
    parent.appendChild(e);
    return e;
  }

  const STEINFARBEN = {
    kristall: ["#ffffff", "#e8eef3", "#8e9aa6"],
    butter: ["#ffffff", "#FFF8CA", "#b9a65a"],
    rosewood: ["#ffd9d9", "#a3191b", "#3d0506"],
    gold: ["#fff6d8", "#e2b857", "#7a5414"],
  };

  /* Strass-Schrift.
   * o.ziel: Element, in das gezeichnet wird (absolut positioniert)
   * o.punkte: [[x,y],...] Steinmitten relativ zu o.x/o.y (aus strass_*.json)
   * o.at: Start; o.formen: Dauer bis die Schrift steht; o.halten: Standzeit; o.zerfall: true/false
   * o.mischung: {kristall:0.7, butter:0.2, rosewood:0.1}
   */
  function strass(tl, o) {
    const r = rng(o.seed || 7);
    const g = o.groesse || 13;
    const box = el("div", "fx-strass", o.ziel, { position: "absolute", left: (o.x || 0) + "px", top: (o.y || 0) + "px", width: "0", height: "0" });
    const mix = o.mischung || { kristall: 0.75, butter: 0.17, rosewood: 0.08 };
    const namen = Object.keys(mix);
    const steine = o.punkte.map(([x, y]) => {
      let z = r(), name = namen[0];
      for (const n of namen) { if (z < mix[n]) { name = n; break; } z -= mix[n]; }
      const [hell, mitte, dunkel] = STEINFARBEN[name];
      const s = el("div", "fx-stein", box, {
        position: "absolute", left: (x - g / 2) + "px", top: (y - g / 2) + "px", width: g + "px", height: g + "px",
        borderRadius: "50%",
        background: `radial-gradient(circle at 35% 30%, ${hell} 0 16%, ${mitte} 42%, ${dunkel} 100%)`,
        boxShadow: "0 0 3px rgba(255,255,255,.55), 0 1px 2px rgba(0,0,0,.35)",
      });
      return { s, x, y };
    });
    const minX = Math.min(...o.punkte.map(p => p[0])), maxX = Math.max(...o.punkte.map(p => p[0]));
    const formen = o.formen || 1.4;
    steine.forEach(({ s, x }) => {
      const t0 = o.at + ((x - minX) / (maxX - minX + 1)) * formen * 0.55 + r() * 0.15;
      const ang = r() * Math.PI * 2, dist = 700 + r() * 700;
      tl.fromTo(s, { x: Math.cos(ang) * dist, y: Math.sin(ang) * dist, scale: 0.2, opacity: 0, rotation: r() * 360 },
        { x: 0, y: 0, scale: 1, opacity: 1, rotation: 0, duration: formen * 0.45, ease: "power3.out" }, t0);
    });
    const fertig = o.at + formen;
    // Glanzwelle von links nach rechts
    steine.forEach(({ s, x }) => {
      const t = fertig + 0.1 + ((x - minX) / (maxX - minX + 1)) * 0.6;
      tl.to(s, { scale: 1.35, duration: 0.12, ease: "power1.out" }, t);
      tl.to(s, { scale: 1, duration: 0.2, ease: "power1.in" }, t + 0.12);
    });
    // Glints auf einzelnen Steinen
    const halten = o.halten || 1.5;
    funkeln(tl, { ziel: box, at: fertig, dauer: halten, anzahl: o.glints || 7, seed: (o.seed || 7) + 3,
      punkte: steine.map(t => [t.x, t.y]), groesse: 46, farbe: "#ffffff" });
    if (o.zerfall !== false) {
      const tz = fertig + halten;
      steine.forEach(({ s }) => {
        tl.to(s, { x: (r() - 0.5) * 900, y: 500 + r() * 1100, rotation: r() * 540, opacity: 0, scale: 0.4,
          duration: 0.7 + r() * 0.4, ease: "power2.in" }, tz + r() * 0.25);
      });
    }
    return fertig;
  }

  /* Vierzackige Glanzsterne. Entweder o.punkte (Kandidaten) oder o.bereich {x,y,w,h}. */
  function funkeln(tl, o) {
    const r = rng(o.seed || 11);
    const n = o.anzahl || 8, gr = o.groesse || 60, farbe = o.farbe || "#FFF8CA";
    for (let i = 0; i < n; i++) {
      let x, y;
      if (o.punkte) { const p = o.punkte[Math.floor(r() * o.punkte.length)]; x = p[0]; y = p[1]; }
      else { x = o.bereich.x + r() * o.bereich.w; y = o.bereich.y + r() * o.bereich.h; }
      const g = gr * (0.6 + r() * 0.8);
      const st = el("div", "fx-glint", o.ziel, {
        position: "absolute", left: (x - g / 2) + "px", top: (y - g / 2) + "px", width: g + "px", height: g + "px",
        background: farbe, opacity: "0",
        clipPath: "polygon(50% 0%, 58% 42%, 100% 50%, 58% 58%, 50% 100%, 42% 58%, 0% 50%, 42% 42%)",
        filter: "drop-shadow(0 0 6px rgba(255,255,255,.9))",
      });
      const t = o.at + r() * Math.max(0.01, o.dauer - 0.5);
      tl.fromTo(st, { scale: 0, rotation: -30, opacity: 1 }, { scale: 1, rotation: 15, opacity: 1, duration: 0.18, ease: "back.out(3)" }, t);
      tl.to(st, { scale: 0, rotation: 45, duration: 0.25, ease: "power2.in" }, t + 0.28);
      tl.set(st, { opacity: 0 }, t + 0.53);
    }
  }

  /* Comic-Strahlen (Starburst) um x/y. */
  function strahlen(tl, o) {
    const n = o.anzahl || 18, r1 = o.innen || 150, r2 = o.aussen || 420, farbe = o.farbe || "#FFF8CA";
    const ns = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(ns, "svg");
    const d = r2 * 2.4;
    svg.setAttribute("width", d); svg.setAttribute("height", d); svg.setAttribute("viewBox", `${-d / 2} ${-d / 2} ${d} ${d}`);
    Object.assign(svg.style, { position: "absolute", left: (o.x - d / 2) + "px", top: (o.y - d / 2) + "px", opacity: "0", overflow: "visible" });
    let pfad = "";
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2, b = a + (Math.PI * 2 / n) * 0.42;
      const ra = i % 2 ? r2 : r2 * 0.72;
      const m = (a + b) / 2;
      pfad += `M${Math.cos(a) * r1},${Math.sin(a) * r1} L${Math.cos(m) * ra},${Math.sin(m) * ra} L${Math.cos(b) * r1},${Math.sin(b) * r1} Z `;
    }
    const p = document.createElementNS(ns, "path");
    p.setAttribute("d", pfad); p.setAttribute("fill", farbe);
    if (o.kontur) { p.setAttribute("stroke", o.kontur); p.setAttribute("stroke-width", "6"); p.setAttribute("stroke-linejoin", "round"); }
    svg.appendChild(p);
    o.ziel.appendChild(svg);
    // from mit opacity 0, sonst zeigt fromTo den kleinen Strahlenkranz schon ab Sekunde 0 (gefunden 28.10.2026)
    tl.fromTo(svg, { scale: 0.2, rotation: -20, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: 0.3, ease: "back.out(2)" }, o.at);
    tl.to(svg, { rotation: 25, duration: o.dauer, ease: "none" }, o.at + 0.3);
    tl.to(svg, { scale: 0, opacity: 0, duration: 0.2, ease: "power2.in" }, o.at + o.dauer);
    return svg;
  }

  /* Sticker-Peel. o.szene: Element über der nächsten Szene; o.at, o.dauer.
   * Abgezogen wird von der Ecke unten rechts entlang der Linie x+y=c. Gesteuert
   * über die CSS-Variable --c, weil HyperFrames per Seek rendert und dabei keine
   * onUpdate-Callbacks laufen. Die Lasche ist die Spiegelung des abgezogenen
   * Teils an der Faltlinie: matrix(0,-1,-1,0,c,c) bildet (x,y) auf (c-y, c-x) ab.
   */
  function peel(tl, o) {
    const start = W + H + 10, ende = -40, d = o.dauer || 0.9, ease = o.ease || "power2.in";
    const huelle = el("div", "fx-peel-schatten", o.szene.parentNode, {
      position: "absolute", left: "0", top: "0", width: W + "px", height: H + "px", pointerEvents: "none", overflow: "hidden",
      filter: "drop-shadow(-14px -14px 22px rgba(45,18,13,.35))", zIndex: String((parseInt(getComputedStyle(o.szene).zIndex) || 0) + 1),
    });
    const lasche = el("div", "fx-peel-lasche", huelle, {
      position: "absolute", left: "0", top: "0", width: W + "px", height: H + "px", transformOrigin: "0 0",
      background: o.silhouette ? "none" : (o.rueckseite || "linear-gradient(135deg, #fffaf2 0%, #f6f0ea 45%, #e4d8c8 70%, #fffdf8 100%)"),
      transform: "matrix(0,-1,-1,0,var(--c),var(--c))",
      clipPath: "polygon(calc(var(--c) * 1px + 3000px) -3000px, 6000px -3000px, 6000px 6000px, -3000px 6000px, -3000px calc(var(--c) * 1px + 3000px))",
    });
    // Sticker-Peel: o.silhouette ist der positionierte Halter eines freigestellten Bildes in der Szene.
    // Die Rückseite der Lasche bekommt dessen Umriss in Weiss, damit sich nur der Sticker ablöst.
    if (o.silhouette) {
      const k = o.silhouette.cloneNode(true);
      k.removeAttribute("id");
      k.querySelectorAll("[id]").forEach((e) => e.removeAttribute("id"));
      k.querySelectorAll("img").forEach((i) => { i.style.transform = "none"; i.style.opacity = "1"; i.style.filter = "brightness(0) invert(1)"; });
      lasche.appendChild(k);
    }
    o.szene.style.clipPath = "polygon(-3000px -3000px, calc(var(--c) * 1px + 3000px) -3000px, -3000px calc(var(--c) * 1px + 3000px))";
    for (const e of [o.szene, lasche]) {
      e.style.setProperty("--c", String(start));
      tl.fromTo(e, { "--c": start }, { "--c": ende, duration: d, ease }, o.at);
    }
    tl.fromTo(huelle, { opacity: 1 }, { opacity: 0, duration: 0.01 }, o.at + d + 0.02);
  }

  /* Zerknüllen: Szene schrumpft zur Kugel (o.kugel = Bildpfad), Kugel verschwindet am Ort; mit o.wegfliegen = true fliegt sie weg. */
  function zerknuellen(tl, o) {
    const d = o.dauer || 0.8;
    const cx = o.x || W / 2, cy = o.y || H / 2, kg = o.kugelGroesse || 420;
    const kugel = el("img", "fx-kugel", o.szene.parentNode, {
      position: "absolute", left: (cx - kg / 2) + "px", top: (cy - kg / 2) + "px", width: kg + "px", height: "auto", opacity: "0",
      zIndex: (parseInt(getComputedStyle(o.szene).zIndex) || 0) + 2,
      filter: "drop-shadow(0 18px 24px rgba(0,0,0,.3))",
    });
    kugel.src = o.kugel;
    o.szene.style.transformOrigin = `${cx}px ${cy}px`;
    tl.to(o.szene, { scale: 0.32, rotation: 28, skewX: 8, borderRadius: "45%",
      duration: d * 0.6, ease: "power2.in" }, o.at);
    tl.to(o.szene, { opacity: 0, duration: d * 0.15, ease: "none" }, o.at + d * 0.5);
    tl.fromTo(kugel, { opacity: 0, scale: 0.5, rotation: -40 }, { opacity: 1, scale: 1, rotation: 0, duration: d * 0.2, ease: "back.out(2)" }, o.at + d * 0.5);
    if (o.wegfliegen !== true) {
      // Standard: Kugel bleibt liegen und verschwindet am Ort (Standard). Wegfliegen nur mit wegfliegen: true
      tl.to(kugel, { scale: 0, opacity: 0, duration: 0.22, ease: "back.in(2)" }, o.at + d * 0.95);
      return;
    }
    const zx = o.wegX ?? 900, zy = o.wegY ?? -1400;
    tl.to(kugel, { x: zx * 0.5, y: -260, rotation: 200, duration: d * 0.35, ease: "power2.out" }, o.at + d * 0.75);
    tl.to(kugel, { x: zx, y: zy, rotation: 420, scale: 0.6, duration: d * 0.35, ease: "power2.in" }, o.at + d * 1.1);
  }


  const PALETTE = ["#6B0B0C", "#2D120D", "#FFF8CA", "#CDE3E8", "#F6F0EA", "#e2b857"];

  /* Wackeln: kurze gedämpfte Verschiebung, z. B. der Bühne beim Aufprall. */
  function wackeln(tl, o) {
    const s = o.staerke || 18, t = o.at;
    const folge = [[s, -s * 0.4], [-s * 0.8, s * 0.6], [s * 0.5, -s * 0.3], [-s * 0.25, s * 0.2], [0, 0]];
    folge.forEach(([x, y], i) => tl.to(o.ziel, { x, y, duration: 0.045, ease: "none" }, t + i * 0.045));
  }

  /* Stempel: Element (o.element, schon im DOM, anfangs unsichtbar) knallt aus der Grösse herunter. */
  function stempel(tl, o) {
    const e = o.element, d = o.dauer || 1.5;
    tl.fromTo(e, { opacity: 0, scale: 2.6, rotation: (o.drehung || -8) - 12 },
      { opacity: 1, scale: 1, rotation: o.drehung || -8, duration: 0.18, ease: "power4.in" }, o.at);
    tl.to(e, { scale: 0.94, duration: 0.06, ease: "power1.out" }, o.at + 0.18);
    tl.to(e, { scale: 1, duration: 0.12, ease: "back.out(3)" }, o.at + 0.24);
    if (o.wackeln) wackeln(tl, { ziel: o.wackeln, at: o.at + 0.18, staerke: o.staerke || 16 });
    if (!o.bleiben) tl.to(e, { opacity: 0, scale: 0.6, duration: 0.18, ease: "power2.in" }, o.at + d - 0.18);
  }

  /* Kritzel: SVG-Strich, der sich zeichnet. o.form: "kreis", "unterstrich", "pfeil".
   * o.x, o.y, o.b, o.h: Kasten, um den/unter den gezeichnet wird. */
  function kritzel(tl, o) {
    const r = rng(o.seed || 5), ns = "http://www.w3.org/2000/svg";
    const b = o.b || 400, hh = o.h || 160, farbe = o.farbe || "#6B0B0C", breite = o.breite || 12;
    const svg = document.createElementNS(ns, "svg");
    const pad = 60;
    svg.setAttribute("width", b + 2 * pad); svg.setAttribute("height", hh + 2 * pad);
    Object.assign(svg.style, { position: "absolute", left: (o.x - pad) + "px", top: (o.y - pad) + "px", overflow: "visible" });
    let d;
    const j = () => (r() - 0.5) * 18;
    if (o.form === "unterstrich") {
      d = `M${pad + j()},${pad + hh + 10} C${pad + b * 0.3},${pad + hh + 22 + j()} ${pad + b * 0.7},${pad + hh - 4 + j()} ${pad + b + 20},${pad + hh + 8}`;
    } else if (o.form === "pfeil") {
      const x0 = pad, y0 = pad + hh, x1 = pad + b, y1 = pad;
      d = `M${x0},${y0} C${x0 + b * 0.2},${y0 - hh * 0.9} ${x1 - b * 0.5},${y1 + hh * 0.6} ${x1},${y1} M${x1 - 70},${y1 - 6} L${x1},${y1} L${x1 - 30},${y1 + 62}`;
    } else {
      const cx = pad + b / 2, cy = pad + hh / 2, rx = b / 2 + 24, ry = hh / 2 + 24;
      d = `M${cx - rx * 0.2},${cy - ry * 1.05} C${cx + rx * 1.15},${cy - ry * 1.1} ${cx + rx * 1.1},${cy + ry * 1.1} ${cx},${cy + ry * 1.02} ` +
          `C${cx - rx * 1.15},${cy + ry * 1.05} ${cx - rx * 1.1},${cy - ry * 0.95} ${cx + rx * 0.35},${cy - ry * 1.15}`;
    }
    const pfad = document.createElementNS(ns, "path");
    pfad.setAttribute("d", d); pfad.setAttribute("fill", "none"); pfad.setAttribute("stroke", farbe);
    pfad.setAttribute("stroke-width", breite); pfad.setAttribute("stroke-linecap", "round"); pfad.setAttribute("stroke-linejoin", "round");
    pfad.setAttribute("pathLength", "1000");
    pfad.style.strokeDasharray = "1000"; pfad.style.strokeDashoffset = "1000";
    svg.appendChild(pfad); o.ziel.appendChild(svg);
    tl.fromTo(pfad, { strokeDashoffset: 1000 }, { strokeDashoffset: 0, duration: o.zeichnen || 0.45, ease: "power2.inOut" }, o.at);
    if (o.dauer) tl.to(svg, { opacity: 0, duration: 0.2 }, o.at + o.dauer - 0.2);
    return svg;
  }

  /* Schreiben: Element mit Text (Satisfy) wird von links nach rechts freigelegt. */
  function schreiben(tl, o) {
    const e = o.element;
    tl.fromTo(e, { clipPath: "inset(-20% 100% -20% 0%)", opacity: 1 },
      { clipPath: "inset(-20% 0% -20% 0%)", opacity: 1, duration: o.schreiben || 0.9, ease: "power1.inOut" }, o.at);
    if (o.dauer) tl.to(e, { opacity: 0, duration: 0.25 }, o.at + o.dauer - 0.25);
  }

  /* Konfetti in der Palette. */
  function konfetti(tl, o) {
    const r = rng(o.seed || 9), n = o.anzahl || 70, farben = o.farben || PALETTE;
    for (let i = 0; i < n; i++) {
      const w = 14 + r() * 18, hgt = w * (0.4 + r() * 0.5);
      const k = el("div", "fx-konfetti", o.ziel, {
        position: "absolute", left: (r() * W) + "px", top: "-60px", width: w + "px", height: hgt + "px",
        background: farben[Math.floor(r() * farben.length)], borderRadius: r() < 0.3 ? "50%" : "2px", opacity: "0",
      });
      const t = o.at + r() * 0.5, fall = (o.dauer || 2.2) * (0.7 + r() * 0.5);
      tl.fromTo(k, { y: -40 - r() * 300, x: 0, rotation: r() * 360, opacity: 1 },
        { y: H + 200, x: (r() - 0.5) * 300, rotation: r() * 900, opacity: 1, duration: fall, ease: "power1.in" }, t);
    }
  }

  /* Polaroid: fällt mit Drehung ins Bild, das Foto entwickelt sich aus Creme. o.bild = Pfad. */
  function polaroid(tl, o) {
    const b = o.breite || 520;
    const rahmen = el("div", "fx-polaroid", o.ziel, {
      position: "absolute", left: (o.x - b / 2) + "px", top: (o.y - b * 0.6) + "px", width: b + "px",
      background: "#fffdf8", padding: (b * 0.06) + "px " + (b * 0.06) + "px " + (b * 0.22) + "px",
      boxShadow: "0 24px 50px rgba(45,18,13,.3)", opacity: "0",
    });
    const foto = el("div", "", rahmen, { position: "relative", width: "100%", aspectRatio: "1/1", overflow: "hidden", background: "#2D120D" });
    const img = el("img", "", foto, { position: "absolute", inset: "0", width: "100%", height: "100%", objectFit: "cover", filter: "sepia(1) brightness(1.6) contrast(.4)", opacity: "0" });
    img.src = o.bild;
    if (o.text) el("div", "", rahmen, { position: "absolute", left: "0", right: "0", bottom: (b * 0.05) + "px", textAlign: "center",
      fontFamily: "Satisfy, cursive", fontSize: (b * 0.1) + "px", color: "#6B0B0C" }).textContent = o.text;
    const dreh = o.drehung ?? -6;
    tl.fromTo(rahmen, { opacity: 0, y: -2400, rotation: dreh - 25 }, { opacity: 1, y: 0, rotation: dreh, duration: 0.45, ease: "back.out(1.4)" }, o.at);
    tl.fromTo(img, { opacity: 0, filter: "sepia(1) brightness(1.6) contrast(.4)" },
      { opacity: 1, filter: "sepia(0) brightness(1) contrast(1)", duration: o.entwickeln || 1.6, ease: "power1.out" }, o.at + 0.35);
    if (o.dauer) tl.to(rahmen, { y: 1500, rotation: dreh + 20, duration: 0.35, ease: "power2.in" }, o.at + o.dauer - 0.35);
    return rahmen;
  }

  /* Flip: Karte (o.vorne, o.hinten sind Elemente in einem gemeinsamen Halter o.halter) dreht sich um die Y-Achse. */
  function flip(tl, o) {
    o.halter.style.perspective = "1600px";
    for (const e of [o.vorne, o.hinten]) { e.style.backfaceVisibility = "hidden"; e.style.webkitBackfaceVisibility = "hidden"; }
    tl.fromTo(o.vorne, { rotationY: 0 }, { rotationY: 180, duration: o.drehen || 0.6, ease: "power2.inOut" }, o.at);
    tl.fromTo(o.hinten, { rotationY: -180 }, { rotationY: 0, duration: o.drehen || 0.6, ease: "power2.inOut" }, o.at);
  }

  /* Tape: zwei Washi-Tape-Streifen klatschen auf die Ecken eines Elements (o.x, o.y, o.b, o.h = Kasten). */
  function tape(tl, o) {
    const farbe = o.farbe || "rgba(255,248,202,.85)";
    const streifen = [[o.x - 40, o.y - 10, -38], [o.x + o.b - 130, o.y + o.h - 40, -38]];
    if (o.vier) streifen.push([o.x + o.b - 130, o.y - 10, 38], [o.x - 40, o.y + o.h - 40, 38]);
    streifen.forEach(([x, y, rot], i) => {
      const s = el("div", "fx-tape", o.ziel, {
        position: "absolute", left: x + "px", top: y + "px", width: "170px", height: "52px",
        background: `repeating-linear-gradient(90deg, ${farbe} 0 14px, rgba(255,255,255,.35) 14px 18px)`,
        boxShadow: "0 3px 6px rgba(0,0,0,.15)", opacity: "0",
        clipPath: "polygon(0 8%, 4% 0, 8% 10%, 12% 0, 16% 9%, 100% 0, 96% 92%, 92% 100%, 88% 90%, 84% 100%, 0 100%)",
      });
      tl.fromTo(s, { opacity: 0, scale: 1.8, rotation: rot - 10 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.14, ease: "power3.in" }, o.at + i * 0.12);
      if (o.dauer) tl.to(s, { opacity: 0, duration: 0.15 }, o.at + o.dauer - 0.15);
    });
  }

  /* Sternchen (Asterisk) als SVG, für markenwort. */
  function sternchen(parent, x, y, g, farbe) {
    const ns = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", "-10 -10 20 20"); svg.setAttribute("width", g); svg.setAttribute("height", g);
    Object.assign(svg.style, { position: "absolute", left: (x - g / 2) + "px", top: (y - g / 2) + "px", overflow: "visible", opacity: "0" });
    for (let i = 0; i < 4; i++) {
      const l = document.createElementNS(ns, "line");
      const a = i * Math.PI / 4;
      l.setAttribute("x1", -8 * Math.cos(a)); l.setAttribute("y1", -8 * Math.sin(a));
      l.setAttribute("x2", 8 * Math.cos(a)); l.setAttribute("y2", 8 * Math.sin(a));
      l.setAttribute("stroke", farbe); l.setAttribute("stroke-width", "2.6"); l.setAttribute("stroke-linecap", "round");
      svg.appendChild(l);
    }
    parent.appendChild(svg);
    return svg;
  }

  /* Marken-Wort: dasselbe Wort erscheint bei jeder Nennung gleich, mit Sternchen.
   * o.ziel, o.text, o.x/o.y (Mitte), o.groesse (px), o.farbe, o.schrift, o.sterne (Anzahl), o.sternfarbe, o.at, o.dauer */
  function markenwort(tl, o) {
    const r = rng(o.seed || 11), g = o.groesse || 150, d = o.dauer || 1.6;
    const box = el("div", "fx-markenwort", o.ziel, {
      position: "absolute", left: o.x + "px", top: o.y + "px", width: "0", height: "0",
    });
    const wort = el("div", "", box, {
      position: "absolute", left: "0", top: "0", whiteSpace: "nowrap",
      fontFamily: o.schrift || "Satisfy, cursive", fontSize: g + "px", color: o.farbe || "#FFF8CA", lineHeight: "1",
      textShadow: "0 3px 10px rgba(45,18,13,.35)", opacity: "0",
    });
    wort.textContent = o.text;
    const breite = g * 0.42 * o.text.length;
    const sterne = [];
    for (let i = 0; i < (o.sterne ?? 6); i++) {
      const seite = i % 2 ? 1 : -1;
      const sx = seite * (breite / 2 + 30 + r() * 90), sy = (r() - 0.5) * g * 1.4;
      sterne.push(sternchen(box, sx, sy, 30 + r() * 26, o.sternfarbe || "#E0705F"));
    }
    tl.set(wort, { xPercent: -50, yPercent: -50 }, 0);
    tl.fromTo(wort, { opacity: 0, scale: 0.6, y: 24 }, { opacity: 1, scale: 1, y: 0, duration: 0.32, ease: "back.out(2.2)" }, o.at);
    sterne.forEach((s, i) => {
      const t0 = o.at + 0.08 + i * 0.06;
      tl.fromTo(s, { opacity: 0, scale: 0, rotation: -90 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.28, ease: "back.out(3)" }, t0);
      tl.to(s, { y: 80 + r() * 120, rotation: 120 + r() * 120, opacity: 0, duration: 0.9, ease: "power1.in" }, t0 + 0.45 + r() * 0.3);
    });
    tl.to(wort, { opacity: 0, scale: 0.92, duration: 0.22, ease: "power2.in" }, o.at + d - 0.22);
    return box;
  }

  /* Fächer: Karten (o.bilder, Bildpfade) fliegen als Stapel ein und fächern sich um einen Drehpunkt auf.
   * o.x/o.y Drehpunkt (unterhalb der Karten), o.breite Kartenbreite, o.winkel Spannweite in Grad,
   * o.kartenfarben Hintergrund hinter freigestellten Bildern, o.von [dx,dy] Startversatz, o.at, o.dauer */
  function faecher(tl, o) {
    const b = o.breite || 230, h = b * 1.25, n = o.bilder.length, spann = o.winkel ?? 150, d = o.dauer || 2.6;
    const farben = o.kartenfarben || ["#F6F0EA", "#CDE3E8", "#FFF8CA", "#ffd9d9"];
    const halter = el("div", "fx-faecher", o.ziel, { position: "absolute", left: o.x + "px", top: o.y + "px", width: "0", height: "0" });
    const hebel = o.hebel || h * 0.9;
    const [dx, dy] = o.von || [-380, -260];
    const karten = o.bilder.map((src, i) => {
      const k = el("div", "fx-karte", halter, {
        position: "absolute", left: (-b / 2) + "px", top: (-h - hebel) + "px", width: b + "px", height: h + "px",
        background: "#fffdf8", padding: (b * 0.05) + "px", borderRadius: "10px", opacity: "0",
        boxShadow: "0 14px 30px rgba(45,18,13,.28)", transformOrigin: `50% ${h + hebel}px`,
      });
      const innen = el("div", "", k, { width: "100%", height: "100%", borderRadius: "6px", overflow: "hidden",
        background: farben[i % farben.length], display: "flex", alignItems: "center", justifyContent: "center" });
      const img = el("img", "", innen, { width: o.fuellen ? "100%" : "82%", height: o.fuellen ? "100%" : "auto", objectFit: "cover" });
      img.src = src;
      return k;
    });
    karten.forEach((k, i) => {
      const ziel = n > 1 ? -spann / 2 + spann * i / (n - 1) : 0;
      tl.fromTo(k, { opacity: 0, x: dx, y: dy, scale: 0.55, rotation: -spann / 2 - 20 },
        { opacity: 1, x: 0, y: 0, scale: 1, rotation: -spann / 2, duration: 0.38, ease: "power3.out" }, o.at + i * 0.015);
      tl.to(k, { rotation: ziel, duration: 0.7, ease: "power3.out" }, o.at + 0.42 + i * 0.045);
      tl.to(k, { opacity: 0, y: -120, scale: 0.9, duration: 0.25, ease: "power2.in" }, o.at + d - 0.3 + (n - 1 - i) * 0.02);
    });
    return halter;
  }

  /* Zahl mit Durchstreichen: Zeichen erscheinen nacheinander, danach zieht eine Linie durch.
   * o.text, o.x/o.y Mitte, o.groesse, o.farbe, o.schrift, o.tippen (s für alle Zeichen),
   * o.streichen (Sekunden nach at; false = nicht durchstreichen), o.strichfarbe, o.at, o.dauer */
  function zahl(tl, o) {
    const g = o.groesse || 220, d = o.dauer || 2.4, tippen = o.tippen || 0.6;
    const box = el("div", "fx-zahl", o.ziel, {
      position: "absolute", left: o.x + "px", top: o.y + "px", transform: "translate(-50%,-50%)", whiteSpace: "nowrap",
      fontFamily: o.schrift || "Archivo, sans-serif", fontWeight: o.gewicht || 800, fontSize: g + "px", lineHeight: "1",
      letterSpacing: "-0.02em", color: o.farbe || "#FFF8CA", textShadow: "0 4px 14px rgba(45,18,13,.35)",
    });
    const zeichen = [...o.text].map(c => {
      const s = el("span", "", box, { display: "inline-block", opacity: "0" });
      s.textContent = c === " " ? " " : c;
      return s;
    });
    zeichen.forEach((s, i) => tl.fromTo(s, { opacity: 0, y: g * 0.18 }, { opacity: 1, y: 0, duration: 0.16, ease: "power3.out" },
      o.at + i * tippen / Math.max(1, zeichen.length - 1)));
    if (o.streichen !== false) {
      const strich = el("div", "", box, {
        position: "absolute", left: "-4%", width: "108%", top: "50%", height: Math.max(8, g * 0.07) + "px",
        marginTop: (-Math.max(8, g * 0.07) / 2) + "px", background: o.strichfarbe || "#D9304C", borderRadius: "999px",
        transformOrigin: "0% 50%", transform: "rotate(-4deg) scaleX(0)",
      });
      const ts = o.at + (o.streichen ?? tippen + 0.5);
      tl.fromTo(strich, { scaleX: 0, rotation: -4 }, { scaleX: 1, rotation: -4, duration: 0.32, ease: "power2.inOut" }, ts);
    }
    tl.to(box, { opacity: 0, duration: 0.22, ease: "power2.in" }, o.at + d - 0.22);
    return box;
  }

  /* Auswahl: Varianten (o.bilder) erscheinen nebeneinander, die gewählte (o.wahl, Index) rückt in die Mitte,
   * wird gerahmt, die anderen verschwinden, darüber schreibt sich o.titel.
   * o.y Mitte der Reihe, o.breite Breite einer Variante, o.wahlNach Sekunden nach at, o.farbe Rahmen/Titel, o.at, o.dauer */
  function auswahl(tl, o) {
    const n = o.bilder.length, b = o.breite || 260, h = b * 1.3, abst = o.abstand || 40, d = o.dauer || 3.2;
    const wahl = o.wahl ?? Math.floor(n / 2), wn = o.wahlNach || 1.0, farbe = o.farbe || "#FFF8CA";
    const reihe = el("div", "fx-auswahl", o.ziel, { position: "absolute", left: (W / 2) + "px", top: o.y + "px", width: "0", height: "0" });
    const gesamt = n * b + (n - 1) * abst;
    const karten = o.bilder.map((src, i) => {
      const k = el("div", "", reihe, {
        position: "absolute", left: (-gesamt / 2 + i * (b + abst)) + "px", top: (-h / 2) + "px", width: b + "px", height: h + "px",
        borderRadius: "8px", overflow: "hidden", background: (o.kartenfarben || ["#CDE3E8", "#FFF8CA", "#ffd9d9"])[i % 3],
        boxShadow: "0 12px 26px rgba(45,18,13,.3)", opacity: "0", display: "flex", alignItems: "center", justifyContent: "center",
      });
      const img = el("img", "", k, { width: o.fuellen ? "100%" : "80%", height: o.fuellen ? "100%" : "auto", objectFit: "cover" });
      img.src = src;
      return k;
    });
    karten.forEach((k, i) => tl.fromTo(k, { opacity: 0, scale: 0.7, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, o.at + i * 0.12));
    const tw = o.at + wn, versatz = gesamt / 2 - wahl * (b + abst) - b / 2, gross = o.gross || 1.35;
    karten.forEach((k, i) => {
      if (i === wahl) tl.to(k, { x: versatz, scale: gross, duration: 0.45, ease: "power3.inOut" }, tw);
      else tl.to(k, { opacity: 0, scale: 0.8, x: (i < wahl ? -80 : 80), duration: 0.3, ease: "power2.in" }, tw);
    });
    // Rahmen zeichnet sich um die gewählte Variante
    const ns = "http://www.w3.org/2000/svg", rb = b * gross + 36, rh = h * gross + 36;
    const svg = document.createElementNS(ns, "svg");
    svg.setAttribute("width", rb); svg.setAttribute("height", rh);
    Object.assign(svg.style, { position: "absolute", left: (-rb / 2) + "px", top: (-rh / 2) + "px", overflow: "visible" });
    const rect = document.createElementNS(ns, "rect");
    rect.setAttribute("x", 3); rect.setAttribute("y", 3); rect.setAttribute("width", rb - 6); rect.setAttribute("height", rh - 6);
    rect.setAttribute("rx", 10); rect.setAttribute("fill", "none"); rect.setAttribute("stroke", farbe); rect.setAttribute("stroke-width", 6);
    rect.setAttribute("pathLength", "1000"); rect.style.strokeDasharray = "1000"; rect.style.strokeDashoffset = "1000";
    svg.appendChild(rect); reihe.appendChild(svg);
    tl.fromTo(rect, { strokeDashoffset: 1000 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.inOut" }, tw + 0.4);
    if (o.titel) {
      const titel = el("div", "", reihe, {
        position: "absolute", left: "0", top: (-rh / 2 - (o.titelGroesse || 110) * 1.2) + "px", transform: "translateX(-50%) rotate(-3deg)",
        fontFamily: o.titelSchrift || "Satisfy, cursive", fontSize: (o.titelGroesse || 110) + "px", color: farbe, whiteSpace: "nowrap",
        textShadow: "0 3px 10px rgba(45,18,13,.35)", opacity: "0",
      });
      titel.textContent = o.titel;
      tl.fromTo(titel, { clipPath: "inset(-30% 100% -30% 0%)", opacity: 1 },
        { clipPath: "inset(-30% 0% -30% 0%)", opacity: 1, duration: 0.7, ease: "power1.inOut" }, tw + 0.55);
    }
    tl.to(reihe, { opacity: 0, duration: 0.25, ease: "power2.in" }, o.at + d - 0.25);
    return reihe;
  }

  /* ---- Weitere Effekte aus der Effekte-Galerie (gebaut 28.10.2026) ---- */

  function textBox(parent, o, css) {
    return el("div", "", parent, Object.assign({
      position: "absolute", left: o.x + "px", top: o.y + "px", whiteSpace: "nowrap", lineHeight: "1",
    }, css));
  }
  function ausblenden(tl, e, o, d) { if (d) tl.to(e, { opacity: 0, duration: 0.22, ease: "power2.in" }, o.at + d - 0.22); }

  /* Titel Wort für Wort: Serifenschrift, ein Wort nach dem anderen, einzelne Wörter kursiv.
   * o.text, o.x/o.y Mitte, o.groesse, o.farbe, o.schrift, o.kursiv [Wortnummern ab 0], o.takt (s pro Wort), o.zeiten [s ab at], o.at, o.dauer */
  function titel(tl, o) {
    const g = o.groesse || 120;
    const box = textBox(o.ziel, o, { fontFamily: o.schrift || "'Instrument Serif', serif", fontSize: g + "px",
      color: o.farbe || "#FFF8CA", textShadow: "0 3px 12px rgba(45,18,13,.4)" });
    tl.set(box, { xPercent: -50, yPercent: -50 }, 0);
    const kursiv = new Set(o.kursiv || []);
    o.text.split(" ").forEach((w, i, alle) => {
      const s = el("span", "", box, { display: "inline-block", opacity: "0", fontStyle: kursiv.has(i) ? "italic" : "normal",
        marginRight: i < alle.length - 1 ? (g * 0.24) + "px" : "0" });
      s.textContent = w;
      const t = o.at + (o.zeiten ? o.zeiten[i] : i * (o.takt || 0.22));
      tl.fromTo(s, { opacity: 0, y: g * 0.16 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, t);
    });
    ausblenden(tl, box, o, o.dauer);
    return box;
  }

  /* Wachsmalstift schreibt ein Wort: Stift fährt über die Zeile, Blockbuchstaben erscheinen hinter ihm, danach Unterstrich.
   * o.text, o.x/o.y Mitte, o.groesse, o.farbe, o.schreiben (s), o.unterstrich (true), o.at, o.dauer */
  function stift(tl, o) {
    const g = o.groesse || 150, farbe = o.farbe || "#D9304C", sd = o.schreiben || 1.0;
    const breite = g * 0.8 * o.text.length;
    const box = el("div", "fx-stift", o.ziel, { position: "absolute", left: (o.x - breite / 2) + "px", top: (o.y - g / 2) + "px",
      width: breite + "px", height: g + "px" });
    const wort = el("div", "", box, { position: "absolute", left: "0", top: "0", width: "100%", textAlign: "center",
      fontFamily: "Archivo, sans-serif", fontWeight: 900, fontSize: g + "px", lineHeight: "1", letterSpacing: "0.02em",
      color: farbe, textTransform: "uppercase", whiteSpace: "nowrap",
      textShadow: "1px 1px 0 rgba(0,0,0,.12), -1px 0 0 rgba(255,255,255,.15)", clipPath: "inset(-20% 110% -20% -10%)" });
    wort.textContent = o.text;
    // Stift: Schaft mit Papierhülle und Spitze, schräg gehalten
    const st = el("div", "", box, { position: "absolute", left: "0", top: (-g * 0.9) + "px", width: (g * 0.32) + "px",
      height: (g * 1.5) + "px", transformOrigin: "50% 100%", opacity: "0" });
    el("div", "", st, { position: "absolute", left: "0", right: "0", top: "0", bottom: (g * 0.28) + "px", borderRadius: (g * 0.06) + "px",
      background: `linear-gradient(90deg, ${farbe} 0 18%, #f05a6e 18% 30%, ${farbe} 30% 100%)`, boxShadow: "0 8px 16px rgba(0,0,0,.3)" });
    el("div", "", st, { position: "absolute", left: "0", right: "0", top: (g * 0.25) + "px", height: (g * 0.55) + "px",
      background: "repeating-linear-gradient(0deg, rgba(255,255,255,.18) 0 6px, rgba(0,0,0,.08) 6px 9px)" });
    el("div", "", st, { position: "absolute", left: "0", right: "0", bottom: "0", height: (g * 0.3) + "px", background: farbe,
      clipPath: "polygon(0 0, 100% 0, 58% 100%, 42% 100%)" });
    tl.set(st, { rotation: 32 }, 0);
    tl.fromTo(st, { opacity: 0, x: -g, y: -g * 0.6 }, { opacity: 1, x: 0, y: 0, duration: 0.2, ease: "power2.out" }, o.at);
    tl.fromTo(wort, { clipPath: "inset(-20% 110% -20% -10%)" }, { clipPath: "inset(-20% -10% -20% -10%)", duration: sd, ease: "none" }, o.at + 0.2);
    const schritte = Math.max(4, o.text.length * 2);
    for (let i = 1; i <= schritte; i++) {
      tl.to(st, { x: breite * i / schritte, y: (i % 2 ? -g * 0.18 : g * 0.12), duration: sd / schritte, ease: "sine.inOut" }, o.at + 0.2 + sd * (i - 1) / schritte);
    }
    const te = o.at + 0.2 + sd;
    if (o.unterstrich !== false) {
      const u = el("div", "", box, { position: "absolute", left: "2%", width: "96%", top: (g * 1.02) + "px", height: Math.max(6, g * 0.06) + "px",
        background: farbe, borderRadius: "999px", transformOrigin: "0% 50%", transform: "rotate(-1.5deg) scaleX(0)" });
      tl.to(st, { x: 0, y: g * 0.9, duration: 0.18, ease: "power2.inOut" }, te);
      tl.fromTo(u, { scaleX: 0, rotation: -1.5 }, { scaleX: 1, rotation: -1.5, duration: 0.35, ease: "power2.inOut" }, te + 0.18);
      tl.to(st, { x: breite, duration: 0.35, ease: "power2.inOut" }, te + 0.18);
      tl.to(st, { opacity: 0, x: breite + g, y: -g, duration: 0.25, ease: "power2.in" }, te + 0.6);
    } else {
      tl.to(st, { opacity: 0, x: breite + g, y: -g, duration: 0.25, ease: "power2.in" }, te + 0.05);
    }
    ausblenden(tl, box, o, o.dauer);
    return box;
  }

  /* Handschrift-Titel: Buchstabe für Buchstabe, leicht gedreht, wie mit Marker oder Kreide.
   * o.text, o.x/o.y Mitte, o.groesse, o.farbe, o.schrift, o.versalien, o.schreiben (s), o.at, o.dauer */
  function handschrift(tl, o) {
    const r = rng(o.seed || 21), g = o.groesse || 110;
    const box = textBox(o.ziel, o, { fontFamily: o.schrift || "Satisfy, cursive", fontSize: g + "px", color: o.farbe || "#FFF8CA",
      letterSpacing: o.versalien ? "0.08em" : "0", textTransform: o.versalien ? "uppercase" : "none",
      textShadow: "0 3px 10px rgba(45,18,13,.35)" });
    tl.set(box, { xPercent: -50, yPercent: -50 }, 0);
    const zeichen = [...o.text];
    const sd = o.schreiben || 0.07 * zeichen.length;
    zeichen.forEach((c, i) => {
      const s = el("span", "", box, { display: "inline-block", opacity: "0" });
      s.textContent = c === " " ? " " : c;
      const dreh = (r() - 0.5) * 10;
      tl.fromTo(s, { opacity: 0, scale: 1.4, rotation: dreh * 2 }, { opacity: 1, scale: 1, rotation: dreh, duration: 0.14, ease: "back.out(2)" },
        o.at + sd * i / Math.max(1, zeichen.length - 1));
    });
    ausblenden(tl, box, o, o.dauer);
    return box;
  }

  /* Marker-Label: Markerstrich zieht sich von links hinter ein kurzes Label, dann erscheint der Text.
   * o.text, o.x/o.y Mitte, o.groesse, o.farbe (Text), o.markerfarbe, o.schrift, o.drehung, o.at, o.dauer */
  function marker(tl, o) {
    const g = o.groesse || 70;
    const box = textBox(o.ziel, o, { padding: `${g * 0.12}px ${g * 0.3}px`, fontFamily: o.schrift || "Satisfy, cursive",
      fontSize: g + "px", color: o.farbe || "#2D120D" });
    tl.set(box, { xPercent: -50, yPercent: -50, rotation: o.drehung ?? -3 }, 0);
    const strich = el("div", "", box, { position: "absolute", left: "0", top: "8%", width: "100%", height: "84%",
      background: o.markerfarbe || "#FAE052", borderRadius: `${g * 0.08}px ${g * 0.3}px ${g * 0.12}px ${g * 0.25}px`,
      transformOrigin: "0% 50%", transform: "scaleX(0)", zIndex: "0" });
    const txt = el("span", "", box, { position: "relative", zIndex: "1", opacity: "0" });
    txt.textContent = o.text;
    tl.fromTo(strich, { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power2.out" }, o.at);
    tl.fromTo(txt, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.22, ease: "power2.out" }, o.at + 0.18);
    ausblenden(tl, box, o, o.dauer);
    return box;
  }

  /* Schreibmaschine: Text tippt sich Zeichen für Zeichen, ein Cursor läuft mit.
   * o.text, o.x/o.y Mitte, o.groesse, o.farbe, o.schrift, o.tippen (s), o.at, o.dauer */
  function schreibmaschine(tl, o) {
    const g = o.groesse || 64, zeichen = [...o.text], td = o.tippen || 0.045 * zeichen.length;
    const box = textBox(o.ziel, o, { fontFamily: o.schrift || "Archivo, sans-serif", fontWeight: o.gewicht || 800, fontSize: g + "px",
      color: o.farbe || "#F6F0EA", textShadow: "0 2px 8px rgba(0,0,0,.45)" });
    tl.set(box, { xPercent: -50, yPercent: -50 }, 0);
    const spans = zeichen.map(c => { const s = el("span", "", box, { display: "none" }); s.textContent = c === " " ? " " : c; return s; });
    const cursor = el("span", "", box, { display: "inline-block", width: Math.max(4, g * 0.07) + "px", height: (g * 0.9) + "px",
      marginLeft: (g * 0.06) + "px", verticalAlign: "-0.1em", background: o.farbe || "#F6F0EA", opacity: "0" });
    tl.set(cursor, { opacity: 1 }, o.at);
    spans.forEach((s, i) => tl.set(s, { display: "inline" }, o.at + 0.1 + td * i / Math.max(1, spans.length - 1)));
    const ende = o.at + 0.1 + td, stop = o.at + (o.dauer || td + 1.5) - 0.22;
    for (let t = ende + 0.25, an = false; t < stop; t += 0.4, an = !an) tl.set(cursor, { opacity: an ? 1 : 0 }, t);
    ausblenden(tl, box, o, o.dauer);
    return box;
  }

  function karte(parent, src, b, h, farbe, fuellen, css) {
    const k = el("div", "", parent, Object.assign({ position: "absolute", width: b + "px", height: h + "px", background: "#fffdf8",
      padding: (b * 0.05) + "px", borderRadius: "8px", boxShadow: "0 12px 26px rgba(45,18,13,.3)", opacity: "0" }, css));
    const innen = el("div", "", k, { width: "100%", height: "100%", borderRadius: "5px", overflow: "hidden", background: farbe,
      display: "flex", alignItems: "center", justifyContent: "center" });
    const img = el("img", "", innen, { width: fuellen ? "100%" : "80%", height: fuellen ? "100%" : "auto", objectFit: "cover" });
    img.src = src;
    return k;
  }
  const KARTENFARBEN = ["#F6F0EA", "#CDE3E8", "#FFF8CA", "#ffd9d9"];

  /* Sammelkarten-Stapel: Karten legen sich nacheinander leicht versetzt und gedreht übereinander.
   * o.bilder, o.x/o.y Mitte, o.breite, o.versatz [dx,dy] pro Karte, o.takt, o.kartenfarben, o.fuellen, o.at, o.dauer */
  function stapel(tl, o) {
    const b = o.breite || 260, h = b * 1.35, [vx, vy] = o.versatz || [26, -18], takt = o.takt || 0.22;
    const farben = o.kartenfarben || KARTENFARBEN, n = o.bilder.length;
    const halter = el("div", "fx-stapel", o.ziel, { position: "absolute", left: o.x + "px", top: o.y + "px", width: "0", height: "0" });
    o.bilder.forEach((src, i) => {
      const k = karte(halter, src, b, h, farben[i % farben.length], o.fuellen,
        { left: (-b / 2 + (i - (n - 1) / 2) * vx) + "px", top: (-h / 2 + (i - (n - 1) / 2) * vy) + "px" });
      const dreh = [-7, 5, -3, 6, -5][i % 5];
      tl.fromTo(k, { opacity: 0, y: 260, rotation: dreh * 3, scale: 0.8 }, { opacity: 1, y: 0, rotation: dreh, scale: 1, duration: 0.32, ease: "back.out(1.6)" }, o.at + i * takt);
    });
    ausblenden(tl, halter, o, o.dauer);
    return halter;
  }

  /* Moodboard-Raster: Kacheln setzen sich nacheinander zu einem Raster zusammen.
   * o.bilder, o.x/o.y Mitte, o.spalten, o.breite (Kachel), o.abstand, o.takt, o.fuellen (Standard true), o.at, o.dauer */
  function raster(tl, o) {
    const sp = o.spalten || 2, b = o.breite || 300, ab = o.abstand || 18, takt = o.takt || 0.16, n = o.bilder.length;
    const zeilen = Math.ceil(n / sp), h = o.hoehe || b * 0.8, r = rng(o.seed || 31);
    const gb = sp * b + (sp - 1) * ab, gh = zeilen * h + (zeilen - 1) * ab;
    const halter = el("div", "fx-raster", o.ziel, { position: "absolute", left: (o.x - gb / 2) + "px", top: (o.y - gh / 2) + "px", width: gb + "px", height: gh + "px" });
    o.bilder.forEach((src, i) => {
      const k = el("div", "", halter, { position: "absolute", left: ((i % sp) * (b + ab)) + "px", top: (Math.floor(i / sp) * (h + ab)) + "px",
        width: b + "px", height: h + "px", overflow: "hidden", borderRadius: "4px", background: KARTENFARBEN[i % 4],
        boxShadow: "0 8px 18px rgba(45,18,13,.28)", opacity: "0", display: "flex", alignItems: "center", justifyContent: "center" });
      const img = el("img", "", k, { width: o.fuellen === false ? "75%" : "100%", height: o.fuellen === false ? "auto" : "100%", objectFit: "cover" });
      img.src = src;
      tl.fromTo(k, { opacity: 0, scale: 0.6, rotation: (r() - 0.5) * 12 }, { opacity: 1, scale: 1, rotation: (r() - 0.5) * 3, duration: 0.3, ease: "back.out(1.8)" }, o.at + i * takt);
    });
    ausblenden(tl, halter, o, o.dauer);
    return halter;
  }

  /* Verzweigung: Von einem Ursprung zeichnen sich Linien zu Vorschaubildern, die am Ende aufpoppen.
   * o.x/o.y Ursprung, o.symbol (Bildpfad, optional), o.bilder, o.radius, o.von/o.bis (Winkel in Grad, 0 = rechts, 90 = unten),
   * o.breite (Vorschau), o.farbe (Linie), o.at, o.dauer */
  function verzweigung(tl, o) {
    const n = o.bilder.length, rad = o.radius || 360, b = o.breite || 190, farbe = o.farbe || "#F6F0EA";
    const von = (o.von ?? 20) * Math.PI / 180, bis = (o.bis ?? 160) * Math.PI / 180;
    const halter = el("div", "fx-verzweigung", o.ziel, { position: "absolute", left: o.x + "px", top: o.y + "px", width: "0", height: "0" });
    const ns = "http://www.w3.org/2000/svg", svg = document.createElementNS(ns, "svg");
    Object.assign(svg.style, { position: "absolute", left: "0", top: "0", overflow: "visible" });
    svg.setAttribute("width", "1"); svg.setAttribute("height", "1");
    halter.appendChild(svg);
    const sym = el("div", "", halter, { position: "absolute", left: "-70px", top: "-70px", width: "140px", height: "140px", borderRadius: "50%",
      background: "#2D120D", border: `5px solid ${farbe}`, display: "flex", alignItems: "center", justifyContent: "center", opacity: "0" });
    if (o.symbol) { const im = el("img", "", sym, { width: "70%", height: "auto" }); im.src = o.symbol; }
    tl.fromTo(sym, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, o.at);
    o.bilder.forEach((src, i) => {
      const a = n > 1 ? von + (bis - von) * i / (n - 1) : (von + bis) / 2;
      const zx = Math.cos(a) * rad, zy = Math.sin(a) * rad;
      const l = document.createElementNS(ns, "line");
      l.setAttribute("x1", Math.cos(a) * 75); l.setAttribute("y1", Math.sin(a) * 75); l.setAttribute("x2", zx); l.setAttribute("y2", zy);
      l.setAttribute("stroke", farbe); l.setAttribute("stroke-width", "5"); l.setAttribute("stroke-linecap", "round");
      l.setAttribute("pathLength", "1000"); l.style.strokeDasharray = "1000"; l.style.strokeDashoffset = "1000";
      svg.appendChild(l);
      const t0 = o.at + 0.3 + i * 0.12;
      tl.fromTo(l, { strokeDashoffset: 1000 }, { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, t0);
      const k = karte(halter, src, b, b * 1.25, KARTENFARBEN[i % 4], o.fuellen, { left: (zx - b / 2) + "px", top: (zy - b * 0.625) + "px" });
      tl.fromTo(k, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2)" }, t0 + 0.3);
    });
    ausblenden(tl, halter, o, o.dauer);
    return halter;
  }

  /* Textmarker: Karte mit Textzeilen (oder Screenshot o.bild), ein Textmarker streicht eine Stelle an, optional Kreis.
   * o.x/o.y Mitte, o.breite, o.zeilen [Text], o.bild, o.markieren {zeile, von, bis} (Anteile der Breite), o.kreis {zeile, von, bis},
   * o.markerfarbe, o.at, o.dauer */
  function textmarker(tl, o) {
    const b = o.breite || 760, zh = o.zeilenhoehe || 46, pad = 34;
    const n = o.zeilen ? o.zeilen.length : 0, h = o.hoehe || (n * zh + 2 * pad + 40);
    const k = el("div", "fx-textmarker", o.ziel, { position: "absolute", left: (o.x - b / 2) + "px", top: (o.y - h / 2) + "px", width: b + "px",
      height: h + "px", background: o.hintergrund || "#1f1c1b", borderRadius: "18px", boxShadow: "0 18px 40px rgba(0,0,0,.4)", opacity: "0", overflow: "hidden" });
    if (o.bild) { const im = el("img", "", k, { width: "100%", height: "100%", objectFit: "cover" }); im.src = o.bild; }
    else {
      el("div", "", k, { position: "absolute", left: pad + "px", top: "16px", fontFamily: "Archivo, sans-serif", fontWeight: 800, fontSize: "20px",
        color: "rgba(246,240,234,.5)", letterSpacing: ".06em" }).textContent = o.kopf || "PROMPT";
      o.zeilen.forEach((z, i) => {
        el("div", "", k, { position: "absolute", left: pad + "px", right: pad + "px", top: (pad + 26 + i * zh) + "px", height: zh + "px",
          fontFamily: "Archivo, sans-serif", fontWeight: 800, fontSize: (zh * 0.58) + "px", lineHeight: zh + "px", color: "#F6F0EA",
          whiteSpace: "nowrap", overflow: "hidden" }).textContent = z;
      });
    }
    tl.fromTo(k, { opacity: 0, y: 40, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "power3.out" }, o.at);
    const innen = b - 2 * pad;
    if (o.markieren) {
      const m = o.markieren, von = m.von || 0, bis = m.bis ?? 1, top = pad + 26 + m.zeile * zh;
      const mf = o.markerfarbe || "#FAE052", tn = o.markierenNach || 0.6;
      if (o.bild) {
        const hl = el("div", "", k, { position: "absolute", left: (pad + innen * von) + "px", top: (top + 4) + "px", width: (innen * (bis - von)) + "px",
          height: (zh - 8) + "px", background: mf, mixBlendMode: "multiply", borderRadius: "4px", transformOrigin: "0% 50%", transform: "scaleX(0)" });
        tl.fromTo(hl, { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power2.inOut" }, o.at + tn);
      } else {
        // Kopie der Zeile in dunkler Schrift auf Gelb, von links nach rechts freigelegt
        const hl = el("div", "", k, { position: "absolute", left: pad + "px", top: top + "px", width: innen + "px", height: zh + "px",
          clipPath: `inset(0% ${(1 - von) * 100}% 0% ${von * 100}%)` });
        el("div", "", hl, { position: "absolute", left: "0", top: "4px", width: "100%", height: (zh - 8) + "px", background: mf, borderRadius: "4px" });
        el("div", "", hl, { position: "absolute", left: "0", top: "0", width: "100%", height: zh + "px", fontFamily: "Archivo, sans-serif",
          fontWeight: 800, fontSize: (zh * 0.58) + "px", lineHeight: zh + "px", color: "#1f1c1b", whiteSpace: "nowrap", overflow: "hidden" }).textContent = o.zeilen[m.zeile];
        tl.fromTo(hl, { clipPath: `inset(0% ${(1 - von) * 100}% 0% ${von * 100}%)` },
          { clipPath: `inset(0% ${(1 - bis) * 100}% 0% ${von * 100}%)`, duration: 0.45, ease: "power2.inOut" }, o.at + tn);
      }
    }
    if (o.kreis) {
      const c = o.kreis;
      kritzel(tl, { ziel: k, form: "kreis", x: pad + innen * (c.von || 0), y: pad + 26 + c.zeile * zh, b: innen * ((c.bis ?? 1) - (c.von || 0)), h: zh,
        at: o.at + (o.kreisNach || 1.2), farbe: o.kreisfarbe || "#FAE052", breite: 5, zeichnen: 0.4 });
    }
    ausblenden(tl, k, o, o.dauer);
    return k;
  }

  function zeiger(parent, x, y) {
    const ns = "http://www.w3.org/2000/svg", svg = document.createElementNS(ns, "svg");
    svg.setAttribute("viewBox", "0 0 24 24"); svg.setAttribute("width", "64"); svg.setAttribute("height", "64");
    Object.assign(svg.style, { position: "absolute", left: x + "px", top: y + "px", overflow: "visible", opacity: "0",
      filter: "drop-shadow(0 3px 4px rgba(0,0,0,.4))" });
    const p = document.createElementNS(ns, "path");
    p.setAttribute("d", "M3 2 L3 19 L7.5 14.8 L10.6 21.5 L13.6 20.2 L10.6 13.6 L16.8 13.6 Z");
    p.setAttribute("fill", "#ffffff"); p.setAttribute("stroke", "#111"); p.setAttribute("stroke-width", "1.4"); p.setAttribute("stroke-linejoin", "round");
    svg.appendChild(p); parent.appendChild(svg);
    return svg;
  }
  function klick(tl, parent, x, y, t, farbe) {
    const ring = el("div", "", parent, { position: "absolute", left: (x - 40) + "px", top: (y - 40) + "px", width: "80px", height: "80px",
      borderRadius: "50%", border: `5px solid ${farbe || "#FAE052"}`, opacity: "0" });
    tl.set(ring, { opacity: 0.9, scale: 0.2 }, t);
    tl.to(ring, { opacity: 0, scale: 1.4, duration: 0.45, ease: "power2.out" }, t);
  }

  /* Mauszeiger auf Bedienelement: Element poppt auf, Auswahlrahmen, Zeiger fährt hin und klickt.
   * o.x/o.y Mitte, o.text (Beschriftung) oder o.bild, o.breite, o.auswahl (true), o.at, o.dauer */
  function mauszeiger(tl, o) {
    const b = o.breite || 300, h = o.hoehe || 130;
    const halter = el("div", "fx-mauszeiger", o.ziel, { position: "absolute", left: o.x + "px", top: o.y + "px", width: "0", height: "0" });
    const knopf = el("div", "", halter, { position: "absolute", left: (-b / 2) + "px", top: (-h / 2) + "px", width: b + "px", height: h + "px",
      borderRadius: "22px", background: o.bild ? "transparent" : "rgba(31,28,27,.88)", display: "flex", alignItems: "center", justifyContent: "center",
      fontFamily: "Archivo, sans-serif", fontWeight: 900, fontSize: (h * 0.5) + "px", color: "#F6F0EA", opacity: "0",
      boxShadow: "0 14px 30px rgba(0,0,0,.35)" });
    if (o.bild) { const im = el("img", "", knopf, { width: "100%", height: "100%", objectFit: "contain" }); im.src = o.bild; }
    else knopf.textContent = o.text || "1.1×";
    tl.fromTo(knopf, { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, o.at);
    if (o.auswahl !== false) {
      const sel = el("div", "", halter, { position: "absolute", left: (-b / 2 - 14) + "px", top: (-h / 2 - 14) + "px", width: (b + 28) + "px",
        height: (h + 28) + "px", border: "3px solid #7FB0E8", background: "rgba(127,176,232,.22)", borderRadius: "8px", opacity: "0" });
      [[0, 0], [1, 0], [0, 1], [1, 1]].forEach(([fx, fy]) => el("div", "", sel, { position: "absolute", left: (fx * 100) + "%", top: (fy * 100) + "%",
        width: "14px", height: "14px", marginLeft: "-7px", marginTop: "-7px", background: "#fff", border: "3px solid #7FB0E8", borderRadius: "3px" }));
      tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.15 }, o.at + 0.75);
    }
    const z = zeiger(halter, 260, 220);
    tl.fromTo(z, { opacity: 0, x: 0, y: 0 }, { opacity: 1, duration: 0.15 }, o.at + 0.2);
    tl.to(z, { x: -260 + b * 0.15, y: -220 + h * 0.05, duration: 0.5, ease: "power2.inOut" }, o.at + 0.25);
    tl.to(z, { scale: 0.85, duration: 0.07, ease: "power1.out" }, o.at + 0.78);
    tl.to(z, { scale: 1, duration: 0.1, ease: "power1.out" }, o.at + 0.85);
    tl.to(knopf, { scale: 0.95, duration: 0.07 }, o.at + 0.78);
    tl.to(knopf, { scale: 1, duration: 0.12, ease: "back.out(3)" }, o.at + 0.85);
    klick(tl, halter, b * 0.15, h * 0.05, o.at + 0.8);
    ausblenden(tl, halter, o, o.dauer);
    return halter;
  }

  /* Schnittspur: Karte mit Bildspur und Tonspur, Abspielkopf läuft, Zeiger setzt einen Schnitt, das rechte Stück rückt ab.
   * o.x/o.y Mitte, o.breite, o.bilder (Bildspur, optional), o.schnitt (Anteil 0..1), o.at, o.dauer */
  function zeitleiste(tl, o) {
    const b = o.breite || 820, h = 250, r = rng(o.seed || 41), pad = 22, schnitt = o.schnitt ?? 0.55, d = o.dauer || 3;
    const k = el("div", "fx-zeitleiste", o.ziel, { position: "absolute", left: (o.x - b / 2) + "px", top: (o.y - h / 2) + "px", width: b + "px",
      height: h + "px", background: "#171515", borderRadius: "16px", boxShadow: "0 18px 40px rgba(0,0,0,.45)", opacity: "0", overflow: "hidden" });
    ["Split", "Delete", "Copy"].forEach((t, i) => el("div", "", k, { position: "absolute", left: (pad + i * 92) + "px", top: "14px", width: "82px",
      height: "28px", borderRadius: "6px", background: "#2a2726", color: "#bdb5ae", fontFamily: "Archivo, sans-serif", fontWeight: 800,
      fontSize: "15px", lineHeight: "28px", textAlign: "center" }).textContent = t);
    const spurB = b - 2 * pad, links = el("div", "", k, { position: "absolute", left: pad + "px", top: "58px", width: (spurB * schnitt) + "px", height: "170px", overflow: "hidden" });
    const rechts = el("div", "", k, { position: "absolute", left: (pad + spurB * schnitt) + "px", top: "58px", width: (spurB * (1 - schnitt)) + "px", height: "170px", overflow: "hidden" });
    const bildspur = (ziel, x0, w) => {
      const n = Math.ceil(w / 92);
      for (let i = 0; i < n; i++) {
        const c = el("div", "", ziel, { position: "absolute", left: (i * 92) + "px", top: "0", width: "88px", height: "70px", borderRadius: "4px",
          background: KARTENFARBEN[(i + Math.round(x0 / 92)) % 4], overflow: "hidden" });
        if (o.bilder && o.bilder.length) { const im = el("img", "", c, { width: "100%", height: "100%", objectFit: "cover" }); im.src = o.bilder[(i + Math.round(x0 / 92)) % o.bilder.length]; }
      }
      const balken = Math.floor(w / 9);
      for (let i = 0; i < balken; i++) {
        const hb = 10 + r() * 60;
        el("div", "", ziel, { position: "absolute", left: (i * 9) + "px", top: (130 - hb / 2) + "px", width: "5px", height: hb + "px", background: "#8e877f", borderRadius: "2px" });
      }
    };
    bildspur(links, 0, spurB * schnitt); bildspur(rechts, spurB * schnitt, spurB * (1 - schnitt));
    const kopf = el("div", "", k, { position: "absolute", left: pad + "px", top: "50px", width: "3px", height: "186px", background: "#ffffff" });
    const schnittlinie = el("div", "", k, { position: "absolute", left: (pad + spurB * schnitt - 2) + "px", top: "50px", width: "4px", height: "186px", background: "#D9304C", opacity: "0" });
    tl.fromTo(k, { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, o.at);
    tl.fromTo(kopf, { x: 0 }, { x: spurB * schnitt, duration: 0.9, ease: "power1.inOut" }, o.at + 0.3);
    const z = zeiger(k, 120, 10);
    tl.fromTo(z, { opacity: 0, x: 0, y: 0 }, { opacity: 1, duration: 0.15 }, o.at + 0.6);
    tl.to(z, { x: -120 + pad + spurB * schnitt, y: 40, duration: 0.55, ease: "power2.inOut" }, o.at + 0.65);
    tl.set(schnittlinie, { opacity: 1 }, o.at + 1.25);
    klick(tl, k, pad + spurB * schnitt, 140, o.at + 1.22, "#D9304C");
    tl.to(rechts, { x: 26, duration: 0.3, ease: "back.out(2)" }, o.at + 1.35);
    ausblenden(tl, k, o, d);
    return k;
  }

  /* Wellenform: dunkle Karte, Balken wachsen ein, ein roter Abspielkopf läuft und färbt die gespielten Balken.
   * o.x/o.y Mitte, o.breite, o.balken (Anzahl), o.farbe (gespielt), o.laufen (s), o.at, o.dauer */
  function wellenform(tl, o) {
    const b = o.breite || 760, h = o.hoehe || 200, n = o.balken || 64, r = rng(o.seed || 51), laufen = o.laufen || 1.6;
    const k = el("div", "fx-wellenform", o.ziel, { position: "absolute", left: (o.x - b / 2) + "px", top: (o.y - h / 2) + "px", width: b + "px",
      height: h + "px", background: "#141212", borderRadius: "14px", boxShadow: "0 16px 36px rgba(0,0,0,.45)", opacity: "0" });
    const innen = b - 60, bw = innen / n;
    const balken = [];
    for (let i = 0; i < n; i++) {
      const hoch = (0.15 + 0.85 * Math.abs(Math.sin(i * 0.37) * 0.6 + (r() - 0.5) * 0.8)) * (h - 50);
      const s = el("div", "", k, { position: "absolute", left: (30 + i * bw) + "px", top: ((h - hoch) / 2) + "px", width: Math.max(2, bw * 0.55) + "px",
        height: hoch + "px", background: "#d8d0c8", borderRadius: "3px", transformOrigin: "50% 50%" });
      balken.push(s);
      tl.fromTo(s, { scaleY: 0.05 }, { scaleY: 1, duration: 0.3, ease: "power3.out" }, o.at + 0.1 + i * 0.006);
    }
    const kopf = el("div", "", k, { position: "absolute", left: "30px", top: "16px", width: "3px", height: (h - 32) + "px", background: o.farbe || "#D9304C" });
    tl.fromTo(k, { opacity: 0, scale: 0.96 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power3.out" }, o.at);
    const t0 = o.at + 0.45;
    tl.fromTo(kopf, { x: 0 }, { x: innen, duration: laufen, ease: "none" }, t0);
    balken.forEach((s, i) => tl.set(s, { backgroundColor: o.farbe || "#D9304C" }, t0 + laufen * i / n));
    ausblenden(tl, k, o, o.dauer);
    return k;
  }

  /* Outro-Karte: Fläche, Logo oder Wortmarke poppt, darunter ein Suchfeld, in das sich der Name tippt.
   * o.farbe (Fläche), o.bild (Logo) oder o.titel, o.handle, o.akzent, o.at, o.dauer */
  function outro(tl, o) {
    const flaeche = el("div", "fx-outro", o.ziel, { position: "absolute", left: "0", top: "0", width: W + "px", height: H + "px",
      background: o.farbe || "#2D120D", opacity: "0" });
    tl.fromTo(flaeche, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out" }, o.at);
    let logo;
    if (o.bild) { logo = el("img", "", flaeche, { position: "absolute", left: (W / 2 - 160) + "px", top: (H * 0.4 - 160) + "px", width: "320px", height: "auto", opacity: "0" }); logo.src = o.bild; }
    else {
      logo = el("div", "", flaeche, { position: "absolute", left: "0", width: W + "px", top: (H * 0.4 - 80) + "px", textAlign: "center",
        fontFamily: "Satisfy, cursive", fontSize: "150px", color: o.akzent || "#FFF8CA", opacity: "0" });
      logo.textContent = o.titel || "name";
    }
    tl.fromTo(logo, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, o.at + 0.2);
    const feld = el("div", "", flaeche, { position: "absolute", left: (W / 2 - 300) + "px", top: (H * 0.4 + 140) + "px", width: "600px", height: "86px",
      borderRadius: "43px", background: "#F6F0EA", boxShadow: `0 0 0 6px ${o.akzent || "#FFF8CA"}`, opacity: "0", overflow: "hidden" });
    tl.fromTo(feld, { opacity: 0, scaleX: 0.3 }, { opacity: 1, scaleX: 1, duration: 0.35, ease: "power3.out" }, o.at + 0.5);
    schreibmaschine(tl, { ziel: feld, text: o.handle || "@name", x: 300, y: 43, groesse: 40, farbe: "#2D120D", at: o.at + 0.85, dauer: (o.dauer || 3) - 0.85 });
    if (o.dauer) tl.to(flaeche, { opacity: 0, duration: 0.3 }, o.at + o.dauer - 0.3);
    return flaeche;
  }


  /* ---- Vlog- und Stop-Motion-Effekte ---- */

  function anteil(v, max) { return Math.abs(v) <= 1 ? v * max : v; }

  /* Fenster-Wechsel hinter dem Freisteller (Vlog-Opener).
   * Die Person (Bild mit Alphakanal) bleibt unverändert stehen, in einem Fenster hinter ihr wechseln Hintergründe
   * mit horizontalem Wisch-Streifen (Geisterkopie mit Unschärfe), der letzte bleibt stehen.
   * o.person (optional): Pfad; o.breite: Breite der Person (px oder Anteil); o.x: Mitte (px oder Anteil); o.unten: Unterkante (px oder Anteil)
   * o.bilder: Pfade oder "#farbe", einer pro Hintergrund; o.zeiten: Sekunden ab at für den 2. bis n-ten Hintergrund
   * o.fenster: [x, y, breite, hoehe] (px oder Anteile); o.grund: Hintergrundfarbe; o.at; o.dauer */
  function fensterwechsel(tl, o) {
    let grund, ebenen, geister = true;
    const zeiten = [0].concat(o.zeiten || (o.ebenen || o.bilder).slice(1).map((_, i) => 0.22 * (i + 1)));
    if (o.ebenen) {
      /* Ebenen kommen fertig aus dem HTML (Videos brauchen data-start und data-duration): o.grundId, o.ebenen [ids] */
      grund = document.getElementById(o.grundId);
      ebenen = o.ebenen.map((id) => document.getElementById(id));
      geister = false;
    } else {
      const [fx, fy, fb, fh] = (o.fenster || [0, 0.24, 1, 0.42]).map((v, i) => anteil(v, i % 2 === 0 ? W : H));
      grund = el("div", "fx-fenster", o.ziel, { position: "absolute", left: "0", top: "0", width: W + "px", height: H + "px",
        background: o.grund || "#0B0B0B", opacity: "0", zIndex: String(o.z ?? 10) });
      const box = el("div", "", grund, { position: "absolute", left: fx + "px", top: fy + "px", width: fb + "px", height: fh + "px", overflow: "hidden" });
      const bg = (b) => /^#|^rgb/.test(b) ? b : `#222 url(${b}) center/cover no-repeat`;
      ebenen = o.bilder.map((b, i) => {
        const e = el("div", "", box, { position: "absolute", inset: "0", background: bg(b), opacity: "0", zIndex: String(i + 1) });
        const geist = el("div", "", box, { position: "absolute", inset: "0", background: bg(b), opacity: "0", zIndex: String(i + 1),
          filter: "blur(18px)", transform: "scaleX(1.5)" });
        const t = o.at + zeiten[i];
        tl.fromTo(geist, { opacity: 0.9, x: fb * 0.5 }, { opacity: 0, x: -fb * 0.12, duration: 0.24, ease: "power2.out" }, t);
        return e;
      });
    }
    ebenen.forEach((e, i) => {
      const t = o.at + zeiten[i];
      tl.fromTo(e, { opacity: 0, x: 380 }, { opacity: 1, x: 0, duration: 0.14, ease: "power2.out" }, t);
      if (!geister) {
        /* Wisch-Streifen auf Videoebenen: kurzer horizontaler Unschärfefilter aus dem Seitenfilter #blur-x */
        tl.set(e, { filter: "url(#blur-x)" }, t);
        tl.set(e, { filter: "none" }, t + 0.16);
      }
    });
    tl.fromTo(grund, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "none" }, o.at);
    let person = null;
    if (o.person) {
      const b = anteil(o.breite || 0.46, W), px = anteil(o.x ?? 0.5, W), unten = anteil(o.unten ?? 0.7, H);
      person = el("img", "fx-fenster-person", o.ziel, { position: "absolute", left: (px - b / 2) + "px", width: b + "px", height: "auto",
        bottom: (H - unten) + "px", opacity: "0", zIndex: String(o.zPerson ?? 30) });
      person.src = o.person;
      tl.fromTo(person, { opacity: 0 }, { opacity: 1, duration: 0.12, ease: "none" }, o.at);
    }
    if (o.dauer) {
      tl.to(grund, { opacity: 0, duration: 0.25 }, o.at + o.dauer - 0.25);
      if (person) tl.to(person, { opacity: 0, duration: 0.25 }, o.at + o.dauer - 0.25);
    }
    return grund;
  }

  /* Schrift wechselt mit dem Fenster (Vlog-Opener).
   * Stufen erscheinen hart und verschwinden hart; jede hat eine eigene Schrift. Standard-z liegt hinter dem Freisteller (20 < 30).
   * o.stufen: [{ zeilen: ["vlog"], stil: "serif" | "grotesk", von: s ab at, bis: s ab at, groesse, y: [px oder Anteil pro Zeile], x: Mitte, farbe }]
   * stil "serif": Instrument Serif kursiv; stil "grotesk": Anton, Versalien. o.z: Ebene */
  function schriftwechsel(tl, o) {
    const alle = [];
    o.stufen.forEach((s, k) => {
      const g = s.groesse || (s.stil === "serif" ? 340 : 250);
      const familie = s.stil === "serif" ? "'Instrument Serif', serif" : "Anton, 'Archivo', sans-serif";
      s.zeilen.forEach((z, i) => {
        const e = el("div", "fx-schrift", o.ziel, { position: "absolute", left: "0", width: W + "px", textAlign: "center", whiteSpace: "nowrap",
          lineHeight: "1", fontFamily: familie, fontSize: g + "px", fontStyle: s.stil === "serif" ? "italic" : "normal",
          letterSpacing: s.stil === "serif" ? "-0.01em" : "0.01em", textTransform: s.stil === "serif" ? "none" : "uppercase",
          color: s.farbe || "#ffffff", textShadow: s.stil === "serif" ? "0 0 26px rgba(0,0,0,.55), 0 4px 18px rgba(0,0,0,.45)" : "none",
          top: anteil(s.y[i], H) + "px", opacity: "0", zIndex: String(o.z ?? 20) });
        if (s.x != null) { e.style.left = (anteil(s.x, W) - W / 2) + "px"; }
        e.textContent = z;
        const von = o.at + s.von, bis = o.at + (s.bis ?? o.dauer ?? s.von + 1);
        tl.set(e, { opacity: 1, scale: 1.07, y: 14 }, von);
        tl.to(e, { scale: 1, y: 0, duration: 0.14, ease: "power2.out" }, von);
        tl.set(e, { opacity: 0 }, bis);
        alle.push(e);
      });
    });
    return alle;
  }

  /* Papier-Stop-Motion (Tagesablauf, Rückblick).
   * Eine ausgeschnittene Figur mit weissem Rand wandert in Einzelbildern über eine Papierfläche: die Position springt mit o.fps
   * (Standard 8), dazu ein kleines, festes Wackeln wie von Hand verschoben. Die Bewegung kommt aus Schlüsselbildern o.weg.
   * o.bild: Pfad (Figur mit Alpha); o.breite: Breite der Figur; o.weg: [[t, x, y, drehung, skala], ...] (t in s ab at, x/y als Mitte, px oder Anteil)
   * o.flaeche: [x, y, b, h, farbe] Papierkarte (optional), o.wackeln: px (Standard 3), o.kontur: px weisser Rand (Standard 5), o.fps, o.at, o.dauer */
  function papierfigur(tl, o) {
    const rand = rng(o.seed || 7);
    const fps = o.fps || 8, wackeln = o.wackeln ?? 3, k = o.kontur ?? 5;
    const halter = el("div", "fx-papier", o.ziel, { position: "absolute", left: "0", top: "0", width: W + "px", height: H + "px", opacity: "0", zIndex: String(o.z ?? 12) });
    if (o.flaeche) {
      const [x, y, b, h] = o.flaeche.slice(0, 4).map((v, i) => anteil(v, i % 2 === 0 ? W : H));
      const karte = el("div", "", halter, { position: "absolute", left: x + "px", top: y + "px", width: b + "px", height: h + "px",
        background: o.flaeche[4] || "#F6F0EA", border: "14px solid #fffdf8", boxShadow: "0 18px 40px rgba(0,0,0,.35)", transform: "rotate(-1.2deg)" });
      if (o.flaecheBild) { karte.style.background = `#222 url(${o.flaecheBild}) center/cover no-repeat`; }
    }
    const fb = anteil(o.breite || 0.3, W);
    const fig = el("img", "", halter, { position: "absolute", left: "0", top: "0", width: fb + "px", height: "auto",
      filter: `drop-shadow(${k}px 0 0 #fff) drop-shadow(-${k}px 0 0 #fff) drop-shadow(0 ${k}px 0 #fff) drop-shadow(0 -${k}px 0 #fff) drop-shadow(0 12px 14px rgba(0,0,0,.38))` });
    fig.src = o.bild;
    tl.set(fig, { xPercent: -50, yPercent: -50 }, 0);
    const weg = o.weg.map(([t, x, y, d, s]) => [t, anteil(x, W), anteil(y, H), d || 0, s ?? 1]);
    const ende = o.dauer ?? weg[weg.length - 1][0];
    const schritte = Math.max(1, Math.round(ende * fps));
    for (let n = 0; n <= schritte; n++) {
      const t = Math.min(ende, n / fps);
      let i = 0; while (i < weg.length - 2 && t > weg[i + 1][0]) i++;
      const a = weg[i], b2 = weg[Math.min(i + 1, weg.length - 1)];
      const u = b2[0] === a[0] ? 1 : Math.max(0, Math.min(1, (t - a[0]) / (b2[0] - a[0])));
      const wx = (rand() - 0.5) * 2 * wackeln, wy = (rand() - 0.5) * 2 * wackeln, wd = (rand() - 0.5) * 2;
      tl.set(fig, { x: a[1] + (b2[1] - a[1]) * u + wx, y: a[2] + (b2[2] - a[2]) * u + wy,
        rotation: a[3] + (b2[3] - a[3]) * u + wd, scale: a[4] + (b2[4] - a[4]) * u }, o.at + n / fps);
    }
    tl.set(halter, { opacity: 1 }, o.at);
    if (o.dauer) tl.set(halter, { opacity: 0 }, o.at + o.dauer);
    return halter;
  }

  window.FX = { rng, strass, funkeln, strahlen, peel, zerknuellen, wackeln, stempel, kritzel, schreiben, konfetti, polaroid, flip, tape, markenwort, faecher, zahl, auswahl, titel, stift, handschrift, marker, schreibmaschine, stapel, raster, verzweigung, textmarker, mauszeiger, zeitleiste, wellenform, outro, fensterwechsel, schriftwechsel, papierfigur, W, H };
})();
