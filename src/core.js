/* ---------- screen, sprites, text, input, sound ---------- */
const cv = document.getElementById('g'), ctx = cv.getContext('2d', { alpha: false });
let VW = 240, VH = 420, K = 2, DPR = 1;
const TAU = Math.PI * 2, clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, dist = (a, b, c, d) => Math.hypot(a - c, b - d);
const pick = a => a[Math.random() * a.length | 0], shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0;[a[i], a[j]] = [a[j], a[i]]; } return a; };
const ease = t => t * t * (3 - 2 * t), back = t => { const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
function fit() {
  DPR = window.devicePixelRatio || 1; const bx = document.getElementById('w'), w = bx.clientWidth * DPR, h = bx.clientHeight * DPR, tall = matchMedia('(pointer:coarse)').matches || h > w ? 262 : 350; K = Math.max(1, Math.floor(Math.min(w / 226, h / tall)));
  VW = Math.ceil(w / K); VH = Math.ceil(h / K); cv.width = VW; cv.height = VH; cv.style.width = VW * K / DPR + 'px'; cv.style.height = VH * K / DPR + 'px'; ctx.imageSmoothingEnabled = false;
}
addEventListener('resize', fit); addEventListener('orientationchange', () => setTimeout(fit, 200)); fit();
const img = src => { const i = new Image(); i.src = src; return i; };
const ATLAS = img(DATA.atlas), POSTER = img(DATA.poster), BGS = DATA.houses.map(h => img(h.bg)), TILES = DATA.houses.map(h => img(h.tile)), SPR = DATA.spr;
let flipAtlas = null; // mirrored copy for east-facing sprites
const loaded = Promise.all([ATLAS, POSTER, ...BGS, ...TILES].map(i => i.decode ? i.decode().catch(() => new Promise(r => { if (i.complete) r(); else i.onload = r; })) : new Promise(r => i.onload = r))).then(() => { const c = document.createElement('canvas'); c.width = ATLAS.width; c.height = ATLAS.height; const g = c.getContext('2d'); g.translate(c.width, 0); g.scale(-1, 1); g.drawImage(ATLAS, 0, 0); flipAtlas = c; });
// draw a sprite by its ground anchor
function sp(id, x, y, flip, g = ctx) { const s = SPR[id]; if (!s) return; x = Math.round(x); y = Math.round(y); if (flip) g.drawImage(flipAtlas, ATLAS.width - s[0] - s[2], s[1], s[2], s[3], x - s[4] - s[2], y + s[5], s[2], s[3]); else g.drawImage(ATLAS, s[0], s[1], s[2], s[3], x + s[4], y + s[5], s[2], s[3]); }
function spc(id, x, y, sc = 1, g = ctx) { const s = SPR[id]; if (!s) return; const w = Math.round(s[2] * sc), h = Math.round(s[3] * sc); g.drawImage(ATLAS, s[0], s[1], s[2], s[3], Math.round(x - w / 2), Math.round(y - h / 2), w, h); }
const silC = {}; // solid-colour copy of a sprite, for glows and flashes
function sil(id, col) { const k = id + col; if (silC[k]) return silC[k]; const s = SPR[id], c = document.createElement('canvas'); c.width = s[2] + 2; c.height = s[3] + 2; const g = c.getContext('2d'); for (const [a, b] of [[0, 1], [2, 1], [1, 0], [1, 2]]) g.drawImage(ATLAS, s[0], s[1], s[2], s[3], a, b, s[2], s[3]); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, c.width, c.height); return silC[k] = c; }
function outline(id, x, y, col) { const s = SPR[id]; ctx.drawImage(sil(id, col), Math.round(x) + s[4] - 1, Math.round(y) + s[5] - 1); }
/* bitmap text */
const FI = { f: img(DATA.font.f.src), b: img(DATA.font.b.src) }, tintC = {};
function fontImg(t, col) { const k = t + col; if (tintC[k]) return tintC[k]; const i = FI[t]; if (!i.complete || !i.naturalWidth) return i; const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const g = c.getContext('2d'); g.drawImage(i, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = col; g.fillRect(0, 0, c.width, c.height); return tintC[k] = c; }
const norm = s => String(s).replace(/['‘]/g, '\u2019').replace(/[–—]/g, '-');
function tw(s, b) { const F = DATA.font[b ? 'b' : 'f']; let w = 0; for (const c of norm(s)) w += c === ' ' ? F.sp : (F.m[c] || F.m['?'])[2]; return w; }
function txt(s, x, y, col = '#fff6e2', o = {}) {
  const t = o.b ? 'b' : 'f', F = DATA.font[t], k = o.s || 1; s = norm(s); const w = tw(s, o.b) * k; if (o.a === 'c') x -= w / 2; if (o.a === 'r') x -= w; x = Math.round(x); y = Math.round(y);
  const run = (im, dx, dy) => { let X = x + dx; for (const c of s) { if (c === ' ') { X += F.sp * k; continue; } const m = F.m[c] || F.m['?']; ctx.drawImage(im, m[0], 0, m[1], F.h, X, y + dy, m[1] * k, F.h * k); X += m[2] * k; } };
  if (o.o) { const im = fontImg(t, o.o === true ? '#22122a' : o.o); for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, 1], [1, 1], [0, 2]]) run(im, a * k, b * k); } else if (o.sh !== 0) run(fontImg(t, o.sh || 'rgba(26,12,34,.75)'), 0, k);
  run(fontImg(t, col), 0, 0); return w;
}
function wrap(s, w, b) { const out = []; for (const para of String(s).split('\n')) { let l = ''; for (const q of para.split(' ')) { const t = l ? l + ' ' + q : q; if (tw(t, b) > w && l) { out.push(l); l = q; } else l = t; } out.push(l); } return out; }
function para(s, x, y, w, col, o = {}) { const L = wrap(s, w, o.b); L.forEach((l, i) => txt(l, o.a === 'c' ? x + w / 2 : x, y + i * (o.lh || 11), col, o)); return L.length * (o.lh || 11); }
const R = (x, y, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };
// bevelled pixel panel
function panel(x, y, w, h, c = '#3a2248', hi = '#5e3c70', lo = '#241230', ink = '#160a1e') { x = Math.round(x); y = Math.round(y); w = Math.round(w); h = Math.round(h); R(x + 1, y, w - 2, h, ink); R(x, y + 1, w, h - 2, ink); R(x + 1, y + 1, w - 2, h - 2, lo); R(x + 1, y + 1, w - 3, h - 3, hi); R(x + 2, y + 2, w - 4, h - 4, c); }
function bar(x, y, w, h, t, c, c2, bg = '#241230') { R(x - 1, y - 1, w + 2, h + 2, '#160a1e'); R(x, y, w, h, bg); const f = Math.round(w * clamp(t, 0, 1)); if (f > 0) { R(x, y, f, h, c); R(x, y, f, 1, c2); } }
/* ---------- input: keyboard, mouse and touch ---------- */
const keys = {}, inp = { x: 0, y: 0, a: false, d: false, aHeld: false }, joy = { id: null, x0: 0, y0: 0, x: 0, y: 0 }; let touchy = matchMedia('(pointer:coarse)').matches;
const BTN = []; let sel = 0, kbNav = false; // on-screen buttons for menus, rebuilt every frame
function button(id, x, y, w, h, label, fn, o = {}) { x = Math.round(x); y = Math.round(y); const i = BTN.length; BTN.push({ id, x, y, w, h, fn, off: o.off }); const hot = (kbNav && sel === i) || press === id, c = o.off ? ['#4a4452', '#665f70', '#2e2836'] : o.c || ['#e8384c', '#ff7a80', '#9c1834']; const d = press === id ? 1 : 0; R(x + 1, y + 2, w - 2, h, '#160a1e'); panel(x, y + d, w, h, c[0], c[1], c[2]); if (hot) { R(x - 2, y + 1, 1, h - 2, '#ffd23a'); R(x + w + 1, y + 1, 1, h - 2, '#ffd23a'); R(x + 1, y - 2, w - 2, 1, '#ffd23a'); R(x + 1, y + h + 2, w - 2, 1, '#ffd23a'); } if (label) txt(label, x + w / 2, y + h / 2 - 5 + d, o.off ? '#9a92a4' : o.col || '#fff6e2', { a: 'c', b: 1, s: o.s }); return hot; }
let press = null; const toV = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * DPR / K, (e.clientY - r.top) * DPR / K]; };
const PAD = { a: null, d: null };
function pdown(e) { e.preventDefault(); if (e.pointerType === 'touch') touchy = true; audioOn(); kbNav = false; const [x, y] = toV(e); for (let i = BTN.length - 1; i >= 0; i--) { const b = BTN[i]; if (x >= b.x - 3 && x < b.x + b.w + 3 && y >= b.y - 3 && y < b.y + b.h + 3) { if (!b.off) { press = b.id; joyBtn[e.pointerId] = b.id; } return; } }
  if (!playing()) { tapAny = true; return; }
  if (PAD.a && dist(x, y, PAD.a[0], PAD.a[1]) < PAD.a[2] + 8) { inp.a = true; inp.aHeld = true; joyBtn[e.pointerId] = '@a'; return; } if (PAD.d && dist(x, y, PAD.d[0], PAD.d[1]) < PAD.d[2] + 6) { inp.d = true; joyBtn[e.pointerId] = '@d'; return; }
  if (e.pointerType === 'touch' || touchy) { if (joy.id === null) { joy.id = e.pointerId; joy.x0 = joy.x = x; joy.y0 = joy.y = y; } } else { inp.a = true; } }
const joyBtn = {}; let tapAny = false;
function pmove(e) { if (e.pointerId === joy.id) { const [x, y] = toV(e); joy.x = x; joy.y = y; const d = dist(x, y, joy.x0, joy.y0), m = 26; if (d > m) { joy.x0 += (x - joy.x0) * (1 - m / d); joy.y0 += (y - joy.y0) * (1 - m / d); } } }
function pup(e) { const b = joyBtn[e.pointerId]; delete joyBtn[e.pointerId]; if (e.pointerId === joy.id) joy.id = null; if (b === '@a') inp.aHeld = false; else if (b && b !== '@d') { const [x, y] = toV(e), q = BTN.find(q => q.id === b); press = null; if (q && !q.off && x >= q.x - 8 && x < q.x + q.w + 8 && y >= q.y - 8 && y < q.y + q.h + 8 && e.type === 'pointerup') { sfx('click'); q.fn(); } } }
cv.addEventListener('pointerdown', pdown); addEventListener('pointermove', pmove); addEventListener('pointerup', pup); addEventListener('pointercancel', pup); addEventListener('contextmenu', e => e.preventDefault());
addEventListener('keydown', e => { const k = e.key.length === 1 ? e.key.toLowerCase() : e.key; if ([' ', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Tab'].includes(k)) e.preventDefault(); if (e.repeat) return; audioOn(); keys[k] = true; touchy = false;
  if (k === 'm') { toggleMute(); return; } if ((k === 'Escape' || k === 'p') && typeof togglePause === 'function') { togglePause(); return; }
  const live = BTN.map((b, i) => b.off ? -1 : i).filter(i => i >= 0);
  if (live.length && !playing()) { const at = Math.max(0, live.indexOf(sel)); if (['ArrowDown', 's', 'ArrowRight', 'd', 'Tab'].includes(k)) { sel = live[(at + (kbNav ? 1 : 0)) % live.length]; kbNav = true; sfx('sel'); return; } if (['ArrowUp', 'w', 'ArrowLeft', 'a'].includes(k)) { sel = live[(at + live.length - 1) % live.length]; kbNav = true; sfx('sel'); return; } if (k >= '1' && k <= '9') { const b = BTN[live[+k - 1]]; if (b) { sfx('click'); b.fn(); } return; } if (k === ' ' || k === 'Enter') { const b = BTN[live.includes(sel) ? sel : live[0]]; sfx('click'); b.fn(); return; } }
  if (k === ' ' || k === 'Enter' || k === 'e') { inp.a = true; inp.aHeld = true; tapAny = true; } if (k === 'Shift') inp.d = true; });
addEventListener('keyup', e => { const k = e.key.length === 1 ? e.key.toLowerCase() : e.key; keys[k] = false; if (k === ' ' || k === 'Enter' || k === 'e') inp.aHeld = false; }); addEventListener('blur', () => { for (const k in keys) keys[k] = false; joy.id = null; inp.aHeld = false; if (typeof autoPause === 'function') autoPause(); });
function readMove() { let x = (keys.d || keys.ArrowRight ? 1 : 0) - (keys.a || keys.ArrowLeft ? 1 : 0), y = (keys.s || keys.ArrowDown ? 1 : 0) - (keys.w || keys.ArrowUp ? 1 : 0); if (joy.id !== null) { const dx = joy.x - joy.x0, dy = joy.y - joy.y0, d = Math.hypot(dx, dy); if (d > 5) { const m = Math.min(1, d / 18); x = dx / d * m; y = dy / d * m; } } else if (x && y) { x *= .7071; y *= .7071; } if (BOT.on) { x = BOT.x; y = BOT.y; } inp.x = x; inp.y = y; }
const BOT = { on: false, x: 0, y: 0 };
/* ---------- sound ---------- */
let AC = null, master, musG, sfxG, muted = store('mute', 0), buf = {}, mus = null, musName = null, wantMus = null;
function store(k, d) { try { const v = localStorage.getItem('oh96v2_' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } } function save(k, v) { try { localStorage.setItem('oh96v2_' + k, JSON.stringify(v)); } catch (e) { } }
function audioOn() { if (AC) { if (AC.state === 'suspended') AC.resume(); return; } const A = window.AudioContext || window.webkitAudioContext; if (!A) return; try { AC = new A(); } catch (e) { return; } master = AC.createGain(); master.gain.value = muted ? 0 : 1; master.connect(AC.destination); musG = AC.createGain(); musG.gain.value = .5; musG.connect(master); sfxG = AC.createGain(); sfxG.gain.value = .6; sfxG.connect(master);
  for (const k in SND) { const b = atob(SND[k]), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); try { const p = AC.decodeAudioData(u.buffer, d => { buf[k] = d; if (k === wantMus) music(k); }, () => { }); if (p && p.catch) p.catch(() => { }); } catch (e) { } } }
function sfx(n, vol = 1, rate = 1) { if (!AC || !buf[n] || muted) return; const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = buf[n]; s.playbackRate.value = rate; g.gain.value = vol; s.connect(g); g.connect(sfxG); s.start(); }
function music(n) { wantMus = n; if (!AC) return; if (musName === n && mus) return; if (mus) { const m = mus; m.g.gain.setTargetAtTime(0, AC.currentTime, .2); setTimeout(() => { try { m.s.stop(); } catch (e) { } }, 900); mus = null; musName = null; } if (!n || !buf[n]) return; const s = AC.createBufferSource(), g = AC.createGain(), d = buf[n].getChannelData(0); let i = 0; while (i < 4000 && Math.abs(d[i]) < 1e-3) i++; s.buffer = buf[n]; s.loop = true; s.loopStart = i / buf[n].sampleRate; s.loopEnd = buf[n].duration - .03; g.gain.value = 1; s.connect(g); g.connect(musG); s.start(0, s.loopStart); mus = { s, g }; musName = n; }
function musRate(r) { if (mus) mus.s.playbackRate.setTargetAtTime(r, AC.currentTime, .1); }
let sprayN = null; function spray(v) { if (!AC || !buf.spray) return; if (v > 0 && !sprayN) { const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = buf.spray; s.loop = true; g.gain.value = 0; s.connect(g); g.connect(sfxG); s.start(); sprayN = { s, g }; } if (sprayN) { sprayN.g.gain.setTargetAtTime(v, AC.currentTime, .15); } }
function toggleMute() { muted = muted ? 0 : 1; save('mute', muted); if (master) master.gain.value = muted ? 0 : 1; }
