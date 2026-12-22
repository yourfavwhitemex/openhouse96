import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { people } from './people.js';
import { props } from './props.js';
const loader = new GLTFLoader();
const R = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true });
R.outputColorSpace = THREE.LinearSRGBColorSpace; R.setPixelRatio(1); R.setClearColor(0, 0);
const L = new THREE.Vector3(-0.55, 0.95, 0.62).normalize();
// ramp shading: hue-shifted steps instead of smooth light
const matC = (hex, flat, emissive) => new THREE.ShaderMaterial({ side: THREE.DoubleSide,
  uniforms: { c: { value: new THREE.Color().setStyle(hex, THREE.LinearSRGBColorSpace) }, L: { value: L }, e: { value: emissive ? 1 : 0 } },
  vertexShader: `varying vec3 n; varying vec3 p; void main(){ n=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); p=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
  fragmentShader: `varying vec3 n; varying vec3 p; uniform vec3 c; uniform vec3 L; uniform float e;
  void main(){ vec3 N=normalize(${flat ? 'cross(dFdx(p),dFdy(p))' : 'n'}); if(!gl_FrontFacing && ${flat ? 'false' : 'true'}) N=-N; float d=dot(N,L);
   float s = e>.5?0.: d>.86?1. : d>.5?.35 : d>.12?-.35 : d>-.3?-1. : -1.35;
   vec3 k=c; if(s>0.) k=mix(c, vec3(1.,.95,.78), s*.26); else k=mix(c*(1.+s*.24), vec3(.20,.10,.34), -s*.17);
   gl_FragColor=vec4(k,1.); }` });
const matN = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { near: { value: 0 }, far: { value: 1 } },
  vertexShader: `varying vec3 p; varying float z; void main(){ vec4 w=modelMatrix*vec4(position,1.); p=w.xyz; vec4 v=viewMatrix*w; z=-v.z; gl_Position=projectionMatrix*v; }`,
  fragmentShader: `varying vec3 p; varying float z; uniform float near; uniform float far; void main(){ vec3 N=normalize(cross(dFdx(p),dFdy(p))); gl_FragColor=vec4(N.xy*.5+.5, (z-near)/(far-near), 1.); }` });
const matS = new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide });
const cache = {};
async function glb(url) { if (!cache[url]) cache[url] = (await loader.loadAsync(url)).scene; return cache[url].clone(true); }
function avgTex(m) { return '#cccccc'; }
function paint(root, map, flat) { root.traverse(o => { if (!o.isMesh) return; const f = m => { if (m.isShaderMaterial) return m; const nm = m.name; let hex = map && (map[nm] ?? map['*']); if (!hex) { const c = m.color.clone(); if (!m.map) c.convertLinearToSRGB(); hex = '#' + new THREE.Color(c.r, c.g, c.b).getHexString(THREE.LinearSRGBColorSpace); } return matC(hex, flat !== false, nm === 'lamp'); }; o.material = Array.isArray(o.material) ? o.material.map(f) : f(o.material); }); }
function texPaint(root) { // KayKit and Kenney "colormap" models: sample the texture at each face, then ramp-shade
  root.traverse(o => { if (!o.isMesh) return; const m = o.material; if (!m.map) return; const img = m.map.image, c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0); const d = g.getImageData(0, 0, c.width, c.height).data;
    let geo = o.geometry.index ? o.geometry.toNonIndexed() : o.geometry.clone(); const uv = geo.attributes.uv, n = uv.count, col = new Float32Array(n * 3);
    for (let i = 0; i < n; i += 3) { const u = (uv.getX(i) + uv.getX(i + 1) + uv.getX(i + 2)) / 3, v = (uv.getY(i) + uv.getY(i + 1) + uv.getY(i + 2)) / 3; const x = Math.min(c.width - 1, Math.max(0, Math.floor((u % 1 + 1) % 1 * c.width))), y = Math.min(c.height - 1, Math.max(0, Math.floor((v % 1 + 1) % 1 * c.height))), q = (y * c.width + x) * 4; for (let k = 0; k < 3; k++) for (let j = 0; j < 3; j++) col[(i + k) * 3 + j] = d[q + j] / 255; }
    geo.setAttribute('vc', new THREE.BufferAttribute(col, 3)); o.geometry = geo; const s = matC('#ffffff', true); s.vertexShader = s.vertexShader.replace('void main(){', 'attribute vec3 vc; varying vec3 cc; void main(){ cc=vc;'); s.fragmentShader = s.fragmentShader.replace('uniform vec3 c;', 'varying vec3 cc;').replaceAll('vec3 k=c;', 'vec3 c=cc; vec3 k=c;'); o.material = s; }); }
async function make(job) {
  const root = new THREE.Group();
  if (job.url) { for (const part of [job, ...(job.with || [])]) { const m = await glb(part.url); const g = new THREE.Group(); g.add(m);
      const b0 = new THREE.Box3().setFromObject(m), c0 = b0.getCenter(new THREE.Vector3()); m.position.sub(new THREE.Vector3(c0.x, b0.min.y, c0.z));
      let tex = false; m.traverse(o => { if (o.isMesh && o.material.map) tex = true; }); if (tex && !part.map) texPaint(m); paint(m, part.map || job.map, true);
      g.rotation.y = (part.rot || 0) * Math.PI / 180; const s = part.scale || 1; if (Array.isArray(s)) g.scale.set(...s); else g.scale.setScalar(s); g.position.set(...(part.at || [0, 0, 0])); root.add(g); } }
  else { const f = props[job.prop] || people[job.prop]; f(root, job, { THREE, matC }); if (job.rot) root.rotation.y = job.rot * Math.PI / 180; }
  root.updateMatrixWorld(true); return root;
}
window.bake = async job => {
  const S = job.px || 48, SS = 4, pitch = (job.pitch ?? 45) * Math.PI / 180, root = await make(job), scene = new THREE.Scene(); scene.add(root);
  const b = new THREE.Box3().setFromObject(root); let W, H, ox, oy;
  const toS = v => [v.x * S, -(v.z * Math.sin(pitch) * -1) * -1 * S * -1 - v.y * Math.cos(pitch) * S]; // x right, y down
  const cs = []; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) cs.push([x * S, z * Math.sin(pitch) * S - y * Math.cos(pitch) * S]);
  // shadow extents
  const k = job.sh ?? .55, shx = k * .8, shz = -k * .35; for (const x of [b.min.x, b.max.x]) for (const z of [b.min.z, b.max.z]) { const y = b.max.y; cs.push([(x + y * shx) * S, (z + y * shz) * Math.sin(pitch) * S]); cs.push([x * S, z * Math.sin(pitch) * S]); }
  if (job.box) { [W, H, ox, oy] = job.box; } else { const x0 = Math.floor(Math.min(...cs.map(c => c[0]))) - 2, x1 = Math.ceil(Math.max(...cs.map(c => c[0]))) + 2, y0 = Math.floor(Math.min(...cs.map(c => c[1]))) - 2, y1 = Math.ceil(Math.max(...cs.map(c => c[1]))) + 2; W = x1 - x0; H = y1 - y0; ox = -x0; oy = -y0; }
  const cam = new THREE.OrthographicCamera(-ox / S, (W - ox) / S, oy / S, -(H - oy) / S, .1, 60); const D = 25; cam.position.set(0, Math.sin(pitch) * D, Math.cos(pitch) * D); cam.lookAt(0, 0, 0); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  R.setSize(W * SS, H * SS, false); const grab = () => { const c = document.createElement('canvas'); c.width = W * SS; c.height = H * SS; c.getContext('2d').drawImage(R.domElement, 0, 0); return c.toDataURL('image/png').split(',')[1]; };
  const out = { W, H, ox, oy }; R.render(scene, cam); out.color = grab();
  matN.uniforms.near.value = D - 6; matN.uniforms.far.value = D + 6; scene.overrideMaterial = matN; R.render(scene, cam); out.nd = grab();
  if (!job.noshadow) { scene.overrideMaterial = matS; const m = new THREE.Matrix4().set(1, shx, 0, 0, 0, 0, 0, 0, 0, shz, 1, 0, 0, 0, 0, 1); root.traverse(o => { if (o.isMesh) { o.matrixAutoUpdate = false; } }); const w = new THREE.Group(); w.matrixAutoUpdate = false; w.matrix.copy(m); w.add(root); scene.add(w); w.updateMatrixWorld(true); R.render(scene, cam); out.shadow = grab(); }
  const an = root.userData.anchors || {}; out.anchors = {}; for (const [n, v] of Object.entries(an)) { const p = v.clone(); out.anchors[n] = [p.x * S + ox, p.z * Math.sin(pitch) * S - p.y * Math.cos(pitch) * S + oy]; }
  out.base = [b.min.x * S, b.max.x * S, b.min.z * Math.sin(pitch) * S, b.max.z * Math.sin(pitch) * S]; return out;
};
window.ready = true;
