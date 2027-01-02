/* Portada: los iconos de las apps flotan, chocan entre ellos y se pueden lanzar o abrir.
   Sin librerías. Los iconos, nombres y enlaces salen de las tarjetas de la página:
   una app nueva en la web aparece aquí sola. */
(() => {
"use strict";
const hero = document.querySelector(".hero"), cv = hero && hero.querySelector("canvas");
const ctx = cv && cv.getContext("2d");
if (!ctx) return;

const TAU = Math.PI * 2, YELLOW = "#eaf100";
const CRUISE = 46, MAX = 1500;            // velocidad de paseo y máxima, px/s
const COLORS = {                          // color de las chispas de cada app
  "studiario": "#5aa9ff", "pdf-simple": "#ff5a52", "img-medidas": "#c77dff",
  "phonevision": "#ff3b30", "pixelapp": "#7be08a", "svg-character": "#ff9a3d" };
// Triángulos del banner original, en su lienzo de 1600 × 900.
const SHAPES = [
  [[508,85],[622,85],[185,672],[35,722]],
  [[1092,85],[978,85],[1410,672],[1565,722]],
  [[575,218],[690,218],[757,196],[793,115],[828,192],[900,218],[1012,218],[1485,856],[1328,805],[795,44],[258,805],[101,856]],
  [[793,196],[1084,699],[502,699]],
  [[793,300],[1000,654],[590,654]] ];

const still = matchMedia("(prefers-reduced-motion: reduce)");
let W = 0, H = 0, dpr = 1, size = 90, lines = null, bits = [], texts = [], sparks = [];
let hover = null, drag = null, visible = true, raf = 0, last = 0;
const mouse = { x: -1e4, y: -1e4, vx: 0, vy: 0, t: 0 };
const rnd = (a, b) => a + Math.random() * (b - a);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

/* ---------- Iconos ---------- */
const apps = [...document.querySelectorAll(".card")].map(card => {
  const img = card.querySelector("img.icon"), a = card.querySelector(".card-head"), h = card.querySelector("h3");
  return img && a && h && { id: card.id, src: [card.querySelector("source")?.getAttribute("srcset"), img.getAttribute("src")].filter(Boolean), href: a.href,
    name: h.textContent.trim().split(":")[0], color: COLORS[card.id] || YELLOW,
    x: 0, y: 0, vx: 0, vy: 0, a: 0, w: 0, h: 0, r: 0, im: 1, ii: 1, ready: false };
}).filter(Boolean);
let bodies = [];

const loadImage = src => new Promise((ok, no) => {
  const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });

// Algunos iconos traen margen transparente: se recorta para que todos midan lo mismo.
function trim(img) {
  const n = 128, c = document.createElement("canvas"); c.width = c.height = n;
  const g = c.getContext("2d", { willReadFrequently: true }); g.drawImage(img, 0, 0, n, n);
  let x0 = n, y0 = n, x1 = 0, y1 = 0;
  try {
    const d = g.getImageData(0, 0, n, n).data;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (d[(y * n + x) * 4 + 3] > 245) {
      x0 = Math.min(x0, x); x1 = Math.max(x1, x + 1); y0 = Math.min(y0, y); y1 = Math.max(y1, y + 1); }
  } catch { x1 = 0; }
  if (x1 <= x0) return [0, 0, img.naturalWidth, img.naturalHeight];
  const k = img.naturalWidth / n, s = Math.min(x1 - x0, y1 - y0);
  return [(x0 + x1 - s) / 2 * k, (y0 + y1 - s) / 2 * k, s * k, s * k];
}
function makeSprite(b) {
  const pad = size * .3, c = document.createElement("canvas");
  c.width = c.height = Math.ceil((size + pad * 2) * dpr);
  const g = c.getContext("2d"); g.scale(dpr, dpr); g.translate(pad, pad);
  g.save(); g.shadowColor = "rgba(0,0,0,.38)"; g.shadowBlur = size * .2 * dpr; g.shadowOffsetY = size * .06 * dpr;
  g.fillStyle = "#333"; box(g, 0, 0, size, size, size * .23); g.fill(); g.restore();
  box(g, 0, 0, size, size, size * .23); g.clip();
  g.imageSmoothingQuality = "high"; g.drawImage(b.img, ...b.crop, 0, 0, size, size);
  b.sprite = c; b.pad = pad;
}
function box(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }

/* ---------- Medidas: lienzo, triángulos y texto ---------- */
function layout() {
  const R = hero.getBoundingClientRect(), oldW = W, oldH = H;
  W = R.width; H = R.height; dpr = Math.min(devicePixelRatio || 1, 2);
  cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
  size = Math.round(clamp(Math.min(W * .065, H * .14), 48, 92));

  // Encaje «cover», como el banner.
  const s = Math.max(W / 1600, H / 900), ox = (W - 1600 * s) / 2, oy = (H - 900 * s) * .55;
  lines = new Path2D(); bits = [];
  for (const shape of SHAPES) {
    const p = shape.map(([x, y]) => [ox + x * s, oy + y * s]);
    p.forEach(([x, y], i) => i ? lines.lineTo(x, y) : lines.moveTo(x, y)); lines.closePath();
    p.forEach(([x, y], i) => {
      const [u, v] = p[(i + 1) % p.length], n = Math.max(1, Math.round(Math.hypot(u - x, v - y) / 14));
      for (let k = 0; k < n; k++) bits.push({ x0: x + (u - x) * k / n, y0: y + (v - y) * k / n,
        x1: x + (u - x) * (k + 1) / n, y1: y + (v - y) * (k + 1) / n, heat: 0, max: 1 });
    });
  }
  lines.width = clamp(14 * s, 6, 16);

  // Zonas de texto: los iconos pasan por detrás; ahí las líneas se encienden menos para que se lea bien.
  texts = [];
  for (const el of hero.querySelectorAll("h1, .lead, .hero-links")) {
    const range = document.createRange(); range.selectNodeContents(el);
    const q = [...range.getClientRects()].filter(r => r.width > 1);
    if (q.length) texts.push({ l: Math.min(...q.map(r => r.left)) - R.left, r: Math.max(...q.map(r => r.right)) - R.left,
      t: Math.min(...q.map(r => r.top)) - R.top, b: Math.max(...q.map(r => r.bottom)) - R.top });
  }
  for (const q of bits) if (toText((q.x0 + q.x1) / 2, (q.y0 + q.y1) / 2) < 8) q.max = .35;
  for (const b of bodies) {
    shape(b); makeSprite(b);
    if (oldW) { b.x *= W / oldW; b.y *= H / oldH; }
  }
  if (oldW && bodies.length) settle();
}
// Distancia de un punto al texto más cercano (0 si está encima).
const toText = (x, y) => texts.reduce((m, q) => Math.min(m, Math.hypot(Math.max(q.l - x, 0, x - q.r), Math.max(q.t - y, 0, y - q.b))), 1e4);
function shape(b) { b.hw = b.hh = size / 2; b.r = size * .23; b.im = 1; b.ii = 6 / (size * size); }

/* ---------- Física: cajas redondeadas ---------- */
// Distancia con signo de un punto a la caja y dirección hacia fuera.
function sdf(b, px, py) {
  const c = Math.cos(b.a), s = Math.sin(b.a), dx = px - b.x, dy = py - b.y;
  const lx = dx * c + dy * s, ly = -dx * s + dy * c, qx = Math.abs(lx) - b.hw + b.r, qy = Math.abs(ly) - b.hh + b.r;
  let d, nx, ny;
  if (qx > 0 && qy > 0) { const m = Math.hypot(qx, qy); d = m - b.r; nx = qx / m; ny = qy / m; }
  else if (qx > qy) { d = qx - b.r; nx = 1; ny = 0; } else { d = qy - b.r; nx = 0; ny = 1; }
  if (lx < 0) nx = -nx; if (ly < 0) ny = -ny;
  return { d, nx: nx * c - ny * s, ny: nx * s + ny * c };
}
// Las esquinas redondeadas de A (cuatro círculos) contra la caja B. Devuelve el contacto más hondo.
function corners(A, B, best, flip) {
  const c = Math.cos(A.a), s = Math.sin(A.a), ex = A.hw - A.r, ey = A.hh - A.r;
  for (let i = 0; i < 4; i++) {
    const lx = i & 1 ? ex : -ex, ly = i & 2 ? ey : -ey, px = A.x + lx * c - ly * s, py = A.y + lx * s + ly * c;
    const q = sdf(B, px, py), depth = A.r - q.d;
    if (depth > best.depth) { best.depth = depth; best.nx = flip ? -q.nx : q.nx; best.ny = flip ? -q.ny : q.ny;
      best.x = px - q.nx * (A.r - depth / 2); best.y = py - q.ny * (A.r - depth / 2); }
  }
}
function collide(A, B) {
  const reach = Math.hypot(A.hw, A.hh) + Math.hypot(B.hw, B.hh);
  if (Math.abs(A.x - B.x) > reach || Math.abs(A.y - B.y) > reach) return;
  const k = { depth: 0 }; corners(A, B, k, false); corners(B, A, k, true);
  if (k.depth > 0) resolve(A, B, k);
}
// n apunta de B hacia A.
function resolve(A, B, k) {
  const { nx, ny } = k, im = A.im + B.im, push = k.depth / im * .8;
  A.x += nx * push * A.im; A.y += ny * push * A.im; B.x -= nx * push * B.im; B.y -= ny * push * B.im;
  const ax = k.x - A.x, ay = k.y - A.y, bx = k.x - B.x, by = k.y - B.y;
  const rvx = A.vx - A.w * ay - B.vx + B.w * by, rvy = A.vy + A.w * ax - B.vy - B.w * bx;
  const vn = rvx * nx + rvy * ny;
  if (vn >= 0) return;
  const an = ax * ny - ay * nx, bn = bx * ny - by * nx;
  const j = -1.94 * vn / (im + an * an * A.ii + bn * bn * B.ii);
  const tx = -ny, ty = nx, at = ax * ty - ay * tx, bt = bx * ty - by * tx;
  const jt = clamp(-(rvx * tx + rvy * ty) / (im + at * at * A.ii + bt * bt * B.ii), -j * .15, j * .15);
  hit(A, j * nx + jt * tx, j * ny + jt * ty, ax, ay); hit(B, -j * nx - jt * tx, -j * ny - jt * ty, bx, by);
  if (-vn > 30) burst(k.x, k.y, A, B, -vn);
}
function hit(b, jx, jy, rx, ry) { b.vx += jx * b.im; b.vy += jy * b.im; b.w += (rx * jy - ry * jx) * b.ii; }

function walls(b) {
  const c = Math.cos(b.a), s = Math.sin(b.a), ex = b.hw - b.r;
  for (const [nx, ny, off] of [[1, 0, 0], [-1, 0, -W], [0, 1, 0], [0, -1, -H]]) {
    const k = { depth: 0, nx, ny };
    for (let i = 0; i < 4; i++) {
      const lx = i & 1 ? ex : -ex, ly = i & 2 ? ex : -ex, px = b.x + lx * c - ly * s, py = b.y + lx * s + ly * c;
      const depth = b.r - (px * nx + py * ny - off);
      if (depth > k.depth) { k.depth = depth; k.x = px - nx * b.r; k.y = py - ny * b.r; }
    }
    if (k.depth > 0) resolve(b, WALL, k);
  }
}
const WALL = { x: 0, y: 0, vx: 0, vy: 0, w: 0, im: 0, ii: 0 };

function step(dt) {
  for (const b of bodies) {
    if (drag && drag.b === b) {
      // Sigue al cursor como con un muelle: así empuja a los demás y conserva el impulso al soltarlo.
      b.vx += ((drag.x - b.x) * 14 - b.vx) * Math.min(1, dt * 22); b.vy += ((drag.y - b.y) * 14 - b.vy) * Math.min(1, dt * 22);
      b.w *= 1 - Math.min(1, dt * 5);
    } else {
      const v = Math.hypot(b.vx, b.vy), goal = b === hover ? 0 : CRUISE;
      if (v < 1 && goal) { const a = rnd(0, TAU); b.vx += Math.cos(a) * 4; b.vy += Math.sin(a) * 4; }
      else if (v > 0) { const k = 1 + (goal - v) / v * Math.min(1, dt * (b === hover ? 5 : .8)); b.vx *= k; b.vy *= k; }
      b.w += (clamp(b.w, -.5, .5) * (b === hover ? 0 : 1) - b.w) * Math.min(1, dt * 1.5);
    }
    const v = Math.hypot(b.vx, b.vy); if (v > MAX) { b.vx *= MAX / v; b.vy *= MAX / v; }
    if (!(drag && drag.b === b)) b.w -= Math.sin(b.a) * 1.1 * dt;   // tiende a ponerse derecho
    b.w = clamp(b.w, -9, 9);
    b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.w * dt;
  }
  for (let n = 0; n < 2; n++) {
    for (let i = 0; i < bodies.length; i++) {
      for (let j = i + 1; j < bodies.length; j++) collide(bodies[i], bodies[j]);
      walls(bodies[i]);
    }
  }
}
// Coloca los iconos sin que se pisen, sin dibujar ni soltar chispas.
function settle() {
  const d = drag, h = hover; drag = hover = null; quiet = true;
  for (let i = 0; i < 240; i++) step(1 / 120);
  quiet = false; drag = d; hover = h;
}
let quiet = false;

function burst(x, y, A, B, v) {
  if (quiet || still.matches) return;
  const n = Math.min(14, 3 + v / 35 | 0);
  for (let i = 0; i < n && sparks.length < 160; i++) {
    const a = rnd(0, TAU), q = rnd(40, 90 + v * .5), o = i % 2 && B.color ? B : A;
    sparks.push({ x, y, vx: Math.cos(a) * q, vy: Math.sin(a) * q, life: 1, k: rnd(1.3, 2.6), r: rnd(1.5, 3.6), c: o.color });
  }
}

/* ---------- Dibujo ---------- */
function draw() {
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
  ctx.lineJoin = ctx.lineCap = "round";
  ctx.strokeStyle = "#000"; ctx.lineWidth = lines.width; ctx.stroke(lines);
  // Tramos encendidos, agrupados por intensidad para dibujar poco.
  for (let g = 1; g <= 5; g++) {
    const p = new Path2D(); let any = false;
    for (const b of bits) if (Math.ceil(b.heat * 5) === g) { p.moveTo(b.x0, b.y0); p.lineTo(b.x1, b.y1); any = true; }
    if (!any) continue;
    ctx.strokeStyle = YELLOW;
    ctx.globalAlpha = g * .035; ctx.lineWidth = lines.width * 2; ctx.stroke(p);
    ctx.globalAlpha = g * .2; ctx.lineWidth = lines.width * .55; ctx.stroke(p);
  }
  ctx.globalAlpha = 1;
  for (const b of bodies) if (b !== hover) icon(b, 1);
  for (const s of sparks) { ctx.globalAlpha = s.life; ctx.fillStyle = s.c; ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, TAU); ctx.fill(); }
  ctx.globalAlpha = 1;
  if (hover) { icon(hover, 1.08); label(hover); }
}
function icon(b, k) {
  const n = (size + b.pad * 2) * k;
  ctx.save(); ctx.translate(b.x, b.y); ctx.rotate(b.a); ctx.drawImage(b.sprite, -n / 2, -n / 2, n, n); ctx.restore();
}
function label(b) {
  ctx.font = "600 15px -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif";
  ctx.textAlign = "center"; ctx.textBaseline = "middle";
  const w = ctx.measureText(b.name).width + 24, x = clamp(b.x, w / 2 + 8, W - w / 2 - 8);
  let y = b.y + size * .78 + 16; if (y > H - 22) y = b.y - size * .78 - 16;
  ctx.fillStyle = "rgba(20,0,35,.88)"; box(ctx, x - w / 2, y - 15, w, 30, 15); ctx.fill();
  ctx.fillStyle = "#fff"; ctx.fillText(b.name, x, y + .5);
}

function frame(t) {
  raf = 0;
  const dt = Math.min(.033, (t - last) / 1000 || .016); last = t;
  const n = Math.ceil(dt / .006); for (let i = 0; i < n; i++) step(dt / n);
  for (const s of sparks) { s.x += s.vx * dt; s.y += s.vy * dt; s.vx *= 1 - 1.6 * dt; s.vy *= 1 - 1.6 * dt; s.life -= s.k * dt; }
  sparks = sparks.filter(s => s.life > 0);
  const near = size * .75 + 14;
  for (const q of bits) {
    q.heat = Math.max(0, q.heat - dt * .9);
    const x = (q.x0 + q.x1) / 2, y = (q.y0 + q.y1) / 2;
    for (const b of bodies) if (Math.abs(b.x - x) < near && Math.abs(b.y - y) < near && sdf(b, x, y).d < lines.width / 2) { q.heat = q.max; break; }
  }
  // Un icono que se aleja del cursor deja de estar señalado, aunque el ratón no se mueva.
  if (!drag) point(mouse.x, mouse.y);
  draw(); run();
}
function run() {
  if (!raf && visible && !document.hidden && !still.matches && bodies.length) raf = requestAnimationFrame(frame);
}
function pause() { cancelAnimationFrame(raf); raf = 0; last = performance.now(); }

/* ---------- Ratón y dedo ---------- */
const at = (x, y) => bodies.findLast(b => sdf(b, x, y).d <= 3);
function point(x, y) {
  const b = at(x, y) || null;
  if (b !== hover) { hover = b; hero.style.cursor = b ? "pointer" : ""; return true; }
}
// Los enlaces y el avatar quedan delante: ahí el cursor no toca los iconos.
const covered = e => !!e.target.closest?.("a, .avatar");
const where = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };

hero.addEventListener("pointermove", e => {
  const [x, y] = where(e), dt = Math.max(8, e.timeStamp - mouse.t) / 1000;
  const vx = (x - mouse.x) / dt, vy = (y - mouse.y) / dt, fresh = mouse.x > -9e3;
  mouse.x = x; mouse.y = y; mouse.t = e.timeStamp;
  if (drag) {
    if (e.pointerId !== drag.id) return;
    drag.x = x + drag.dx; drag.y = y + drag.dy;
    if (Math.hypot(x - drag.x0, y - drag.y0) > 7) drag.moved = true;
    if (still.matches) { if (drag.moved) { drag.b.x = drag.x; drag.b.y = drag.y; settleStill(); } draw(); }
    return;
  }
  if (e.pointerType !== "mouse") return;
  if (covered(e)) mouse.x = mouse.y = -1e4;
  const changed = point(mouse.x, mouse.y), v = Math.hypot(vx, vy);
  // Despacio, el icono se frena para poder abrirlo; deprisa, recibe un empujón.
  if (changed && hover && fresh && v > 500 && !still.matches) {
    const k = Math.min(520, v * .35) / v; hit(hover, vx * k, vy * k, (x - hover.x) * .5, (y - hover.y) * .5);
  }
  if (changed && still.matches) draw();
});
const settleStill = () => { const b = drag.b; b.x = clamp(b.x, size * .7, W - size * .7); b.y = clamp(b.y, size * .7, H - size * .7); };

hero.addEventListener("pointerdown", e => {
  if (e.button || drag || covered(e)) return;
  const [x, y] = where(e), b = at(x, y);
  if (!b) return;
  e.preventDefault(); hover = b; mouse.x = x; mouse.y = y; mouse.t = e.timeStamp;
  drag = { b, id: e.pointerId, x0: x, y0: y, dx: b.x - x, dy: b.y - y, x: b.x, y: b.y, moved: false };
  try { hero.setPointerCapture(e.pointerId); } catch {}
  if (still.matches) draw();
});
function release(e, open) {
  if (!drag || e.pointerId !== drag.id) return;
  const { b, moved } = drag; drag = null;
  if (e.pointerType !== "mouse") { mouse.x = mouse.y = -1e4; hover = null; }
  if (open && !moved) {
    if (e.metaKey || e.ctrlKey || e.shiftKey) window.open(b.href, "_blank", "noopener"); else location.href = b.href;
  } else if (still.matches) { settle(); draw(); }
}
hero.addEventListener("pointerup", e => release(e, true));
hero.addEventListener("pointercancel", e => release(e, false));
hero.addEventListener("pointerleave", () => { if (drag) return; mouse.x = mouse.y = -1e4; if (point(-1e4, -1e4) && still.matches) draw(); });

/* ---------- Arranque ---------- */
Promise.all(apps.map(async b => { try { b.img = await b.src.reduce((p, u) => p.catch(() => loadImage(u)), Promise.reject()); b.crop = trim(b.img); return b; } catch { return null; } }))
.then(list => {
  layout();
  bodies = list.filter(Boolean);
  bodies.forEach((b, i) => {
    shape(b); makeSprite(b);
    b.x = W * (i + .5) / bodies.length; b.y = H * (i % 2 ? .2 : .5);
    b.a = rnd(-.3, .3); b.w = rnd(-.4, .4);
    const a = rnd(0, TAU); b.vx = Math.cos(a) * CRUISE; b.vy = Math.sin(a) * CRUISE;
  });
  settle(); draw(); cv.classList.add("on"); last = performance.now(); run();
  new ResizeObserver(() => { const r = hero.getBoundingClientRect(); if (Math.abs(r.width - W) > .5 || Math.abs(r.height - H) > .5) { layout(); draw(); } }).observe(hero);
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; visible ? run() : pause(); }).observe(hero);
  document.addEventListener("visibilitychange", () => document.hidden ? pause() : run());
  still.addEventListener("change", () => { if (still.matches) { pause(); sparks = []; bits.forEach(b => b.heat = 0); draw(); } else run(); });
});
if (location.hash === "#prueba-portada") window.portada = { get bodies() { return bodies; }, get texts() { return texts; }, get sparks() { return sparks; }, get bits() { return bits; }, get size() { return size; }, get running() { return !!raf; }, get hover() { return hover; } };
})();
