import { V, kit } from './shapes.js';
export const people = {};
// a person in 1.85 units (37 px). Faces +z. f: 0 stand, 1 left step, 2 right step
people.person = (root, j, { matC }) => {
  const { ell, box, cyl, limb, tor } = kit(root, matC), p = j.p, f = j.f || 0, b = p.bulk || 1, sk = p.skin, H = p.h || 1;
  const sw = f === 1 ? 1 : f === 2 ? -1 : 0, hip = .84, sh = 1.38, pants = p.bottom, dress = p.style === 'dress' || p.style === 'skirt', shorts = p.style === 'shorts';
  const bob = sw ? -.03 : 0;
  for (const s of [-1, 1]) { const a = sw * s * (j.run ? .42 : .3), hx = s * .1 * b, foot = V(hx, .06, a), knee = V(hx, .44 + (a < 0 ? .03 : 0), a * .5 + .03), top = V(hx * .9, hip + bob, 0);
    const lc = dress ? (p.tights || sk) : pants, lo = dress || shorts ? sk : pants; limb(top, knee, .1 * b, .085 * b, lc); limb(knee, foot.clone().setY(.1), .085 * b, .07 * b, p.boots ? p.shoes : lo); ell(foot.x, .055, a + .04, .075, .055, .125, p.shoes || '#2a1a24'); }
  if (p.wide_leg) for (const s of [-1, 1]) { const a = sw * s * .3; limb(V(s * .1, .8 + bob, 0), V(s * .115, .2, a * .9), .11, .125, pants); }
  if (p.vneck) { box(0, 1.33 + bob, .125, .13, .16, .06, sk, { rot: [0, 0, .785] }); }
  if (dress) cyl(0, hip - .16 + bob, 0, .27 * b, .17 * b, p.style === 'dress' ? .5 : .42, pants);
  // torso
  cyl(0, 1.12 + bob, 0, .165 * b, .2 * b, .56, p.top).scale.z = .72; ell(0, sh + bob, 0, .21 * b, .09, .13 * b, p.top); ell(0, .9 + bob, 0, .18 * b, .12, .14 * b, p.belly ? p.top : (dress ? pants : pants));
  if (p.belly) ell(0, 1.06 + bob, .06, .21 * b, .2, .19 * b, p.top);
  if (p.jacket) { for (const s of [-1, 1]) box(s * .13 * b, 1.14 + bob, .1, .13 * b, .56, .12, p.jacket, { rot: [0, s * .25, 0] }); }
  if (p.tie) box(0, 1.2 + bob, .165 * b, .05, .3, .03, p.tie); if (p.stripe) for (const y of [1.02, 1.16, 1.3]) cyl(0, y + bob, 0, .2 * b, .205 * b, .05, p.stripe).scale.z = .74;
  if (p.apron) box(0, 1.02 + bob, .16 * b, .26, .4, .03, p.apron);
  // arms
  for (const s of [-1, 1]) { const a = -sw * s * .22, S = V(s * .235 * b, sh - .02 + bob, 0); let E = V(s * .275 * b, 1.12 + bob, a * .5 - .01), h = V(s * .26 * b, .88 + bob, a + .05);
    if (j.pose === 'carry') { E = V(s * .33, 1.55 + bob, .02); h = V(s * .2, 1.86 + bob, .02); } if (j.pose === 'cheer') { E = V(s * .36, 1.56, 0); h = V(s * .46, 1.88, .04); } if (j.pose === 'work') { E = V(s * .27, 1.16, .16); h = V(s * .1, 1.12 + s * .05 * (f === 1 ? 1 : -1), .36); } if (p.pose === 'phone' && s > 0) { E = V(.32 * b, 1.18, .12); h = V(.2, 1.52, .1); } if (p.pose === 'hips' && !sw && !j.pose) { E = V(s * .38 * b, 1.12, -.03); h = V(s * .2 * b, .93, .06); } if (p.pose === 'camera') { E = V(s * .3 * b, 1.1, .1); h = V(s * .09, 1.3, .25); }
    limb(S, E, .075 * b, .062 * b, p.sleeve === 'none' ? sk : (p.jacket || p.top)); limb(E, h, .06 * b, .052 * b, p.sleeve === 'long' ? (p.jacket || p.top) : sk); ell(h.x, h.y, h.z, .062, .062, .062, sk);
    if (p.pose === 'phone' && s > 0) box(.23, 1.62, .1, .07, .2, .06, '#2c2c38'); }
  if (p.pose === 'camera') { box(0, 1.33, .29, .2, .14, .1, '#22222c'); cyl(0, 1.33, .37, .05, .05, .1, '#6fb6e8', { rot: [Math.PI / 2, 0, 0] }); }
  if (p.bag) { box(-.3 * b, .92 + bob, .02, .1, .2, .24, p.bag); limb(V(-.28 * b, 1.0, 0), V(.12, sh + .04 + bob, 0), .018, .018, p.bag); }
  // head
  const hy = 1.64 + bob, r = .225; cyl(0, 1.45 + bob, 0, .07, .07, .1, sk); ell(0, hy, .0, r * .92, r * 1.05, r * .95, sk);
  root.userData.anchors = { head: V(0, hy, 0) };
  const hc = p.hair, st = p.hs;
  if (st && st !== 'bald') { ell(0, hy + .06, -.085, r * 1.08, r * 1.02, r * .98, hc); if (st !== 'thin') ell(0, hy + .185, .03, r * .9, r * .36, r * .82, hc);
    if (st === 'long') { ell(0, hy - .12, -.12, r * 1.08, .3, .12, hc); for (const s of [-1, 1]) ell(s * .175, hy - .1, .0, .055, .25, .1, hc); }
    if (st === 'lauren') { ell(0, hy - .2, -.15, .235, .4, .12, hc); for (const s of [-1, 1]) { ell(s * .19, hy - .14, .02, .062, .32, .1, hc); limb(V(s * .2, hy + .08, .08), V(s * .19, hy - .36, .1), .03, .025, p.hl); } limb(V(.06, hy + .1, -.27), V(.08, hy - .5, -.25), .035, .03, p.hl); limb(V(-.08, hy + .1, -.27), V(-.1, hy - .46, -.25), .03, .025, p.hl); }
    if (st === 'bob') for (const s of [-1, 1]) ell(s * .17, hy - .03, .0, .065, .15, .12, hc); if (st === 'bob') ell(0, hy - .03, -.12, .2, .15, .1, hc);
    if (st === 'bun') { ell(0, hy + .27, -.05, .1, .1, .1, hc); } if (st === 'pony') { ell(0, hy + .12, -.24, .07, .08, .08, hc); ell(0, hy - .1, -.28, .06, .2, .06, hc); }
    if (st === 'big') { ell(0, hy + .08, -.12, .32, .29, .24, hc); for (const s of [-1, 1]) ell(s * .23, hy - .08, -.03, .12, .2, .14, hc); } if (st === 'afro') ell(0, hy + .14, -.09, .3, .27, .26, hc);
    if (st === 'spiky') for (let i = -2; i <= 2; i++) add3(i); function add3(i) { cyl(i * .07, hy + .24, .04 - Math.abs(i) * .02, .05, .005, .16, hc, { rot: [0, 0, -i * .16] }); }
    if (st === 'curls') for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; ell(Math.cos(a) * .17, hy + .1 + Math.sin(i * 2) * .02, Math.sin(a) * .15 - .04, .08, .08, .08, hc); } }
  if (st === 'bald' && hc) for (const s of [-1, 1]) ell(s * .17, hy - .01, -.05, .05, .08, .1, hc);
  if (p.beard) { ell(0, hy - .12, .06, .15, .11, .14, p.beard); } if (p.stache) box(0, hy - .055, .19, .16, .045, .04, p.stache);
  if (p.hat === 'cap') { ell(0, hy + .15, -.02, .235, .14, .235, p.hatc); box(0, hy + .15, .25, .28, .03, .2, p.hatc); } if (p.hat === 'sun') { cyl(0, hy + .12, 0, .4, .38, .03, p.hatc); ell(0, hy + .15, 0, .2, .15, .2, p.hatc); cyl(0, hy + .15, 0, .205, .205, .05, p.band || '#c8283c'); }
  if (p.hat === 'cowboy') { const m = cyl(0, hy + .16, 0, .4, .38, .03, p.hatc); m.scale.z = .8; ell(0, hy + .24, 0, .19, .17, .17, p.hatc); cyl(0, hy + .19, 0, .195, .195, .05, p.band || '#5a2a1a'); }
  if (p.hat === 'band') tor(0, hy + .08, -.01, .205, .03, p.hatc); if (p.neck) ell(0, 1.46 + bob, .03, .13, .05, .11, p.neck);
  root.scale.setScalar(H); if (p.wide) root.scale.x *= p.wide;
};
// four-legged friends, facing +z. f: 0 stand, 1/2 run, 3 lie down
people.quad = (root, j, { matC }) => {
  const { ell, box, cyl, limb, tor } = kit(root, matC), p = j.p, f = j.f || 0, L = p.leg || .34, bl = p.len || .36, br = p.r || .17, lie = f === 3, y = lie ? br * .9 : L + br * .6, sw = f === 1 ? 1 : f === 2 ? -1 : 0;
  ell(0, y, 0, br, br * .95, bl, p.c); if (p.belly) ell(0, y - .06, .0, br * .85, br * .75, bl * .9, p.belly); if (p.patch) { ell(.04, y + .05, -.1, br * .95, br * .8, bl * .5, p.patch); } if (p.patch2) ell(-.05, y + .05, .14, br * .85, br * .75, bl * .35, p.patch2);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const t = sw * sx * sz * .2 + (sw ? sz * sw * .08 : 0); if (lie) ell(sx * br * .8, .05, sz * bl * .7 + .1, .05, .05, .12, p.sock || p.c); else { limb(V(sx * br * .62, y - .04, sz * bl * .66), V(sx * br * .62, .05, sz * bl * .66 + t), .06 * (p.lw || 1), .045 * (p.lw || 1), p.legc || p.c); ell(sx * br * .62, .04, sz * bl * .66 + t + .02, .055, .045, .07, p.sock || p.c); } }
  const hy = y + (lie ? .1 : (p.neck ?? .2)), hz = bl + (p.hz ?? .1), hr = p.head || .16; limb(V(0, y + .03, bl * .7), V(0, hy, hz - .04), br * .62, hr * .7, p.c);
  ell(0, hy, hz, hr, hr * .95, hr, p.hc || p.c); ell(0, hy - .05, hz + hr * .85, hr * .5, hr * .42, hr * (p.snout || .6), p.muz || p.c); ell(0, hy - .03, hz + hr * (.9 + (p.snout || .6)), .035, .03, .03, '#2a1626'); root.userData.anchors = { head: V(0, hy, hz) };
  if (p.mask) for (const s of [-1, 1]) ell(s * hr * .5, hy + .02, hz + hr * .7, hr * .38, hr * .3, hr * .3, p.mask);
  for (const s of [-1, 1]) { if (p.ear === 'flop') ell(s * hr * .95, hy + .02, hz - .02, .045, .12, .07, p.earc || p.hc || p.c); if (p.ear === 'point') cyl(s * hr * .62, hy + hr * 1.0, hz - .02, .07, .01, .15, p.earc || p.hc || p.c); if (p.ear === 'side') ell(s * hr * 1.35, hy + .05, hz - .03, .11, .035, .05, p.earc || p.c); }
  if (p.horn) for (const s of [-1, 1]) limb(V(s * .06, hy + hr * .8, hz - .03), V(s * .1, hy + hr * 1.9, hz - .18), .04, .015, p.horn); if (p.goatee) cyl(0, hy - hr * 1.1, hz + hr * .9, .01, .05, .16, p.goatee);
  if (p.collar) tor(0, y + (hy - y) * .55, bl * .85, br * .72, .03, p.collar, { rot: [Math.PI / 2 - .7, 0, 0] });
  const w = (j.f === 1 ? .1 : j.f === 2 ? -.1 : 0); if (p.tail === 'up') limb(V(0, y + .06, -bl * .92), V(w, y + .34, -bl * 1.1), .05, .035, p.tailc || p.c); if (p.tail === 'cat') { limb(V(0, y + .05, -bl * .9), V(w, y + .22, -bl * 1.25), .04, .035, p.c); limb(V(w, y + .22, -bl * 1.25), V(w * 2, y + .46, -bl * 1.15), .035, .03, p.tailc || p.c); } if (p.tail === 'stub') ell(0, y + .1, -bl, .04, .07, .05, p.c);
  if (p.tail === 'ring') for (let i = 0; i < 5; i++) ell(w * i * .3, y + .02 + i * .035, -bl * (.95 + i * .2), .08, .08, .055, i % 2 ? p.mask : p.c);
};
people.gull = (root, j, { matC }) => { const { ell, cyl, box, limb } = kit(root, matC), f = j.f || 0; ell(0, .3, 0, .13, .12, .24, '#fbf6ee'); ell(0, .42, .2, .09, .09, .1, '#fbf6ee'); cyl(0, .4, .34, .035, .005, .14, '#f0a040', { rot: [Math.PI / 2, 0, 0] }); ell(0, .3, -.26, .08, .03, .12, '#4a4a62'); root.userData.anchors = { head: V(0, .42, .2) };
  if (f === 0) { for (const s of [-1, 1]) { ell(s * .12, .33, -.04, .04, .09, .22, '#a9b4c6'); limb(V(s * .05, .2, 0), V(s * .05, .02, .02), .015, .015, '#f0a040'); } } else for (const s of [-1, 1]) { const u = f === 1 ? .28 : -.12; limb(V(s * .1, .34, 0), V(s * .36, .34 + u, -.02), .07, .06, '#a9b4c6'); limb(V(s * .36, .34 + u, -.02), V(s * .62, .34 + u * 1.2, -.1), .055, .02, '#4a4a62'); } };
people.tort = (root, j, { matC }) => { const { ell } = kit(root, matC); ell(0, .16, 0, .24, .18, .28, '#8a6a3a'); };
