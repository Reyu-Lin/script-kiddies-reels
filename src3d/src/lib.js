// Shared 3D prop kit: every device is modelled from code and lit by the same physically based renderer.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
export { THREE };
export const W = 1080, H = 1920, FPS = 30;
export const cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), E = t => { t = cl(t); return t * t * (3 - 2 * t); }, mix = (a, b, t) => a + (b - a) * t;
export const hash = (a, b = 0) => { let h = Math.imul(a ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(b + 0x632be5ab, 0xc2b2ae35); h ^= h >>> 15; h = Math.imul(h, 0x2c1b3c6d); h ^= h >>> 12; return (h >>> 0) / 4294967296; };
export function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); return [c, g]; }
export function tex(c, srgb = true) { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
export function noiseTex(w, h, fn, rep = 1) { const [c, g] = canvas(w, h); fn(g, w, h); const t = tex(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; }
export const wood = (base = '#4a2c18', dark = '30,14,5', light = '150,95,50') => noiseTex(1024, 1024, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < 420; i++) { const y = hash(i, 1) * h, a = .04 + .13 * hash(i, 2); g.strokeStyle = hash(i, 3) > .5 ? `rgba(${dark},${a})` : `rgba(${light},${a})`; g.lineWidth = 1 + 5 * hash(i, 4); g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(300, y + 30 * (hash(i, 5) - .5), 700, y - 36 * (hash(i, 6) - .5), w, y + 20 * (hash(i, 7) - .5)); g.stroke(); } });
export const speck = (base, amt = .06) => noiseTex(512, 512, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { g.fillStyle = hash(i, 8) > .5 ? `rgba(0,0,0,${amt})` : `rgba(255,255,255,${amt})`; g.fillRect(hash(i, 1) * w, hash(i, 2) * h, 2, 2); } });
export const M = (color, rough = .6, metal = 0, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, ...o });
export function box(w, h, d, r, mat, x = 0, y = 0, z = 0) { const m = new THREE.Mesh(r ? new RoundedBoxGeometry(w, h, d, 4, r) : new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; return m; }
export function cyl(r1, r2, h, mat, x = 0, y = 0, z = 0, seg = 40) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; return m; }
export function led(color, r = .012) { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 12, 8), new THREE.MeshStandardMaterial({ color: '#200', emissive: color, emissiveIntensity: 0, roughness: .3 })); m.set = v => { m.material.emissiveIntensity = v * 1.9; }; return m; }
export function label(text, w, h, o = {}) { const [c, g] = canvas(1024, Math.round(1024 * h / w)); if (o.bg) { g.fillStyle = o.bg; g.fillRect(0, 0, c.width, c.height); } g.fillStyle = o.color || '#333'; g.font = `700 ${o.px || 90}px "${o.font || 'Outfit'}"`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 512, c.height / 2); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: tex(c), transparent: !o.bg, roughness: .7 })); return m; }

// curved CRT glass whose picture is a live 2D canvas
export function screenMesh(w, h, bulge, cvs) {
  const g = new THREE.PlaneGeometry(w, h, 32, 24), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const u = p.getX(i) / (w / 2), v = p.getY(i) / (h / 2); p.setZ(i, bulge * (1 - .5 * (u * u + v * v))); } g.computeVertexNormals();
  const t = tex(cvs), m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: '#000', emissive: '#fff', emissiveMap: t, emissiveIntensity: 1.15, roughness: .95, metalness: 0, envMapIntensity: 0 })); m.tex = t; return m;
}
export function crt(cvs, o = {}) { // about 0.46 m wide, screen 4:3
  const g = new THREE.Group(), pl = M(o.color || '#cfc6ae', .55, 0, { map: speck('#ffffff', .05) }), dk = M('#15140f', .5);
  const s = .40, sh = s * .75;
  g.add(box(.50, .055, .10, .02, pl, 0, sh / 2 + .042, 0), box(.50, .10, .10, .02, pl, 0, -sh / 2 - .064, 0), box(.055, sh + .10, .10, .02, pl, -s / 2 - .024, 0, 0), box(.055, sh + .10, .10, .02, pl, s / 2 + .024, 0, 0));
  g.add(box(.47, .40, .16, .03, pl, 0, -.02, -.11)); const back = new THREE.Mesh(new THREE.CylinderGeometry(.14, .30, .24, 4, 1), pl); back.rotation.set(-Math.PI / 2, Math.PI / 4, 0); back.position.set(0, -.02, -.29); back.castShadow = true; g.add(back);
  for (const [bw, bh, bx, by] of [[s + .01, .012, 0, sh / 2 + .010], [s + .01, .012, 0, -sh / 2 - .010], [.012, sh + .02, -s / 2, 0], [.012, sh + .02, s / 2, 0]]) g.add(box(bw, bh, .03, .004, dk, bx, by, .022));
  const sc = screenMesh(s, sh, .022, cvs); sc.position.z = .014; g.add(sc); g.screen = sc;
  for (let i = 0; i < 4; i++) g.add(box(.022, .012, .01, .003, M('#a79e86', .5), .06 + i * .03, -sh / 2 - .075, .052));
  const l = led('#4dff7a', .006); l.position.set(.205, -sh / 2 - .075, .052); l.set(1); g.add(l);
  const lb = label(o.brand || 'BASEMENT 14S', .13, .02, { color: '#6b634e', px: 100 }); lb.position.set(-.16, -sh / 2 - .075, .0515); g.add(lb);
  g.add(cyl(.10, .13, .03, pl, 0, -.262, -.08), box(.30, .02, .26, .01, pl, 0, -.285, -.08)); g.baseY = .295; return g;
}
export function keyboard() { const g = new THREE.Group(), pl = M('#cfc6ae', .6), k1 = M('#e6dfca', .55), k2 = M('#a9a18b', .55); const b = box(.46, .028, .17, .01, pl, 0, .014, 0); g.add(b);
  const kg = new RoundedBoxGeometry(.0195, .014, .0195, 2, .003); g.keys = [];
  for (let r = 0; r < 5; r++) for (let c = 0; c < 20; c++) { if (r === 4 && c > 3 && c < 10) continue; const m = new THREE.Mesh(kg, (c === 0 || c > 14 || r === 0) ? k2 : k1); m.position.set(-.213 + c * .0224, .033, -.058 + r * .0265); m.castShadow = m.receiveShadow = true; g.add(m); g.keys.push(m); }
  g.add(box(.13, .014, .0195, .003, k1, -.213 + 6.5 * .0224, .033, -.058 + 4 * .0265)); g.rotation.x = .07; return g; }
export function modem() { const g = new THREE.Group(), b = M('#2a2a2c', .45); g.add(box(.26, .045, .16, .008, b, 0, .0225, 0), box(.25, .032, .004, .002, M('#3d0c0c', .15), 0, .0225, .081)); g.leds = [];
  ['HS', 'AA', 'CD', 'OH', 'RD', 'SD', 'TR', 'MR'].forEach((n, i) => { const l = led('#ff3322', .0052); l.position.set(-.10 + i * .0285, .019, .084); g.add(l); g.leds.push(l); const t = label(n, .02, .01, { color: '#d9b8b8', px: 380 }); t.position.set(-.10 + i * .0285, .0315, .0835); g.add(t); }); return g; }
export function phone(color = '#8e2020') { const g = new THREE.Group(), m = M(color, .28, 0), dk = M('#e9e2d0', .4); 
  const body = box(.20, .07, .22, .03, m, 0, .035, 0); body.rotation.x = .10; g.add(body); for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const k = box(.026, .012, .02, .004, dk, -.036 + c * .036, .078 - .0 + (1.5 - r) * .0027, .0 + r * .027); g.add(k); }
  for (const s of [-1, 1]) g.add(box(.03, .035, .05, .01, m, s * .07, .09, -.07)); const hs = new THREE.Group(); hs.add(box(.25, .028, .042, .013, m, 0, .03, 0), box(.06, .045, .06, .02, m, -.10, .006, 0), box(.06, .045, .06, .02, m, .10, .006, 0)); hs.position.set(0, .125, -.07); g.add(hs); g.handset = hs;
  const l = led('#ff3322', .007); l.position.set(.075, .083, .06); g.add(l); g.led = l; return g; }
export function mug(c = '#3b6e8f') { const g = new THREE.Group(), m = M(c, .25); g.add(cyl(.042, .038, .095, m, 0, .0475, 0)); const i = cyl(.037, .037, .002, M('#1d0f07', .1), 0, .0955, 0); g.add(i); const h = new THREE.Mesh(new THREE.TorusGeometry(.028, .007, 12, 28), m); h.position.set(.047, .05, 0); h.castShadow = true; g.add(h); return g; }
export function floppy(c, t) { const g = new THREE.Group(); g.add(box(.09, .0035, .094, .001, M(c, .5)), box(.05, .0042, .028, .0005, M('#b9bcc0', .3, .9), .006, 0, -.032)); const l = label(t, .07, .045, { bg: '#f4f0e2', color: '#2846a8', px: 170, font: 'Nothing You Could Do' }); l.rotation.x = -Math.PI / 2; l.position.set(0, .0022, .022); g.add(l); return g; }
export function makeRenderer(exposure = 1.0) {
  const r = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true }); r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = exposure; return r;
}
export function env(r, scene, k = .25) { const p = new THREE.PMREMGenerator(r); scene.environment = p.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = k; }
// footage frames decoded ahead of time, drawn cropped into any canvas
export const foot = {}; export async function loadFoot(name, n) { foot[name] = await Promise.all(Array.from({ length: n }, (_, i) => new Promise((ok, no) => { const m = new Image(); m.onload = () => ok(m); m.onerror = no; m.src = `foot/${name}/${String(i).padStart(4, '0')}.jpg`; }))); }
export function drawFoot(g, name, i, sx, sy, sw, sh, dx, dy, dw, dh) { const a = foot[name], m = a[cl(Math.floor(i), 0, a.length - 1)]; g.drawImage(m, sx, sy, sw, sh, dx, dy, dw, dh); }
export function scan(g, w, h, a = .22) { g.fillStyle = `rgba(0,0,0,${a})`; for (let y = 0; y < h; y += 4) g.fillRect(0, y, w, 1.6); }
// final 2D pass: bloom, grain, vignette and captions over the 3D picture
const [bl, bg] = canvas(W / 8, H / 8);
const GR = [0, 1, 2, 3].map(k => { const [c, g] = canvas(270, 480), d = g.createImageData(270, 480); for (let i = 0; i < 270 * 480; i++) { const v = hash(i, k) * 255; d.data[4 * i] = d.data[4 * i + 1] = d.data[4 * i + 2] = v; d.data[4 * i + 3] = 255; } g.putImageData(d, 0, 0); return c; });
export function post(x, glc, f, o = {}) {
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = 'source-over'; x.filter = 'none'; x.drawImage(glc, 0, 0);
  bg.filter = 'brightness(.75) contrast(1.9) blur(5px)'; bg.drawImage(glc, 0, 0, W / 8, H / 8); x.globalCompositeOperation = 'screen'; x.globalAlpha = o.bloom ?? .42; x.imageSmoothingEnabled = true; x.drawImage(bl, 0, 0, W, H);
  x.globalCompositeOperation = 'overlay'; x.globalAlpha = .09; x.drawImage(GR[Math.floor(f / 2) % 4], 0, 0, W, H); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
  const v = x.createRadialGradient(W / 2, H * .5, H * .3, W / 2, H * .5, H * .72); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${o.vig ?? .55})`); x.fillStyle = v; x.fillRect(0, 0, W, H);
}
export function cap(x, lines, y, t, t0, t1, o = {}) { if (t < t0 || t > t1) return; const px = o.px || 92, k = E((t - t0) / .12), z = 1.08 - .08 * k; x.save(); x.translate(W / 2, y); x.scale(z, z); x.globalAlpha = k; x.font = `700 ${px}px "Big Shoulders"`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
  lines.forEach((s, i) => { const yy = (i - (lines.length - 1) / 2) * px * 1.08; x.lineWidth = px * .16; x.strokeStyle = 'rgba(0,0,0,.92)'; x.strokeText(s, 0, yy); x.fillStyle = (o.hi && o.hi === i + 1) ? '#ffcc3a' : (o.color || '#fff'); x.fillText(s, 0, yy); }); x.restore(); }
export function tag(x, t, t0, t1 = 1e9) { const k = E((t - t0) / .3) * E((t1 - t) / .3); if (k <= 0) return; x.save(); x.globalAlpha = k; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round'; x.font = '700 104px "Big Shoulders"'; x.lineWidth = 18; x.strokeStyle = 'rgba(0,0,0,.9)'; x.strokeText('SCRIPT KIDDIES', W / 2, 1420); x.fillStyle = '#ffcc3a'; x.fillText('SCRIPT KIDDIES', W / 2, 1420); x.font = '700 46px "Outfit"'; x.lineWidth = 11; x.strokeText('Full game and free demo on itch.io', W / 2, 1506); x.fillStyle = '#fff'; x.fillText('Full game and free demo on itch.io', W / 2, 1506); x.restore(); }
