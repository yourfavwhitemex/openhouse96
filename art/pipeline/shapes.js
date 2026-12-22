import * as THREE from 'three';
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export function kit(root, matC) {
  const add = (g, c, o = {}) => { const m = new THREE.Mesh(g, matC(c, !!o.flat, o.glow)); if (o.at) m.position.set(...o.at); if (o.rot) m.rotation.set(...o.rot); (o.to || root).add(m); return m; };
  const ell = (x, y, z, rx, ry, rz, c, o = {}) => { const m = add(new THREE.SphereGeometry(1, 20, 14), c, { ...o, at: [x, y, z] }); m.scale.set(rx, ry, rz); return m; };
  const box = (x, y, z, w, h, d, c, o = {}) => add(new THREE.BoxGeometry(w, h, d), c, { flat: true, ...o, at: [x, y, z] });
  const cyl = (x, y, z, r0, r1, h, c, o = {}) => add(new THREE.CylinderGeometry(r1, r0, h, o.seg || 18), c, { ...o, at: [x, y, z] });
  const tor = (x, y, z, r, t, c, o = {}) => add(new THREE.TorusGeometry(r, t, 10, 26), c, { rot: [Math.PI / 2, 0, 0], ...o, at: [x, y, z] });
  function limb(a, b, r0, r1, c, o = {}) { const d = b.clone().sub(a), l = d.length(), m = add(new THREE.CylinderGeometry(r1, r0, l, 12), c, o); m.position.copy(a).addScaledVector(d, .5); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); ell(a.x, a.y, a.z, r0, r0, r0, c, o); ell(b.x, b.y, b.z, r1, r1, r1, c, o); return m; }
  return { add, ell, box, cyl, tor, limb };
}
