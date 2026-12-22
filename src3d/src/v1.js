import * as K from './lib.js'; import { basement } from './desk.js'; const { THREE, W, H, cl, E, mix, hash } = K;
const DUR = 12.2; window.FPS = 30; window.FRAMES = Math.round(DUR * 30);
const PICK = 3.9, DEAD = 7.9, GAME = 9.0;            // grandma lifts the phone / the line drops / the game appears
const [sc, g] = K.canvas(960, 720), r = K.makeRenderer(.98), scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(42, W / H, .05, 20);
const B = basement(scene, r, sc), md = K.modem(), kb = K.keyboard(), ph = K.phone(), mg = K.mug();
md.position.set(-.135, 0, .22); md.rotation.y = .16; kb.position.set(-.02, 0, .46); kb.rotation.y = -.03; ph.position.set(.185, 0, .22); ph.rotation.y = -.42; mg.position.set(-.40, 0, .06);
ph.scale.setScalar(.88); scene.add(md, kb, ph, mg); [['#1d2430', 'bank backup', -.36, .37, .5], ['#7a2020', 'homework', -.345, .385, .1]].forEach(([c, t, x, z, a], i) => { const f = K.floppy(c, t); f.position.set(x, .002 + i * .004, z); f.rotation.y = a; scene.add(f); });
const red = new THREE.PointLight('#ff3a22', 0, .9, 1.6); red.position.set(.24, .20, .36); scene.add(red);
const GL = '#$%&@!?/\\<>[]{}=+*~^01';
function screen(t, f) {
  g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#020a04'; g.fillRect(0, 0, 960, 720); g.textBaseline = 'middle';
  if (t < DEAD) {
    const p = t < 1.3 ? 97 : t < 2.7 ? 98 : 99, bad = cl((t - PICK) / 1.6);
    const s = (str, x, y, px, col, al = 'left') => { let q = str; if (bad > 0) q = [...str].map((c, i) => c !== ' ' && hash(Math.floor(f / 2) * 31 + i, y) < bad * .75 ? GL[Math.floor(hash(f + i, y + 3) * GL.length)] : c).join(''); g.font = `700 ${px}px "JetBrains Mono"`; g.textAlign = al; g.fillStyle = col; g.fillText(q, x + (bad ? (hash(f, y) - .5) * 60 * bad : 0), y); };
    s('COPYING BANK LEDGER', 60, 80, 58, '#7dffa6'); s(p + '%', 480, 300, 300, '#d8ffe4', 'center');
    g.strokeStyle = '#7dffa6'; g.lineWidth = 8; g.strokeRect(60, 480, 840, 84); g.fillStyle = '#46ff7a'; const wv = 824 * (p + (t % 1.35) / 1.35 * .9) / 100; g.fillRect(68, 488, Math.min(824, wv), 68);
    s(t < PICK ? '28.8k   1 second left' : 'line noise   ????????', 60, 640, 48, t < PICK ? '#46c56e' : '#ff6a5a');
    if (bad > 0) for (let i = 0; i < 9 * bad; i++) { const y = hash(f, i) * 720, h = 8 + 50 * hash(f, i + 40); g.drawImage(sc, 0, y, 960, h, (hash(f, i + 80) - .5) * 220 * bad, y, 960, h); }
  } else if (t < GAME) { if (Math.floor((t - DEAD) * 5) % 2 === 0 || t > DEAD + .7) { g.fillStyle = '#ff4334'; g.font = '700 150px "JetBrains Mono"'; g.textAlign = 'center'; g.fillText('NO', 480, 270); g.fillText('CARRIER', 480, 440); } }
  else { K.drawFoot(g, 'pc', 20 + (t - GAME) * 14, 0, 380, 1080, 810, 0, 0, 960, 720); const o = 1 - E((t - GAME) / .25); g.fillStyle = `rgba(200,255,215,${o})`; g.fillRect(0, 0, 960, 720); }
  K.scan(g, 960, 720, .25);
}
const c2 = document.getElementById('c').getContext('2d');
window.draw = f => { const t = f / 30; screen(t, f); B.crt.screen.tex.needsUpdate = true;
  const call = t > PICK && t < DEAD + .4, sh = t > PICK && t < PICK + .5 ? 1 : 0;
  md.leds.forEach((l, i) => l.set(i === 6 || i === 7 ? 1 : t > DEAD ? 0 : (i === 2 || i === 3 || i === 0) ? 1 : hash(Math.floor(f / 2), i) > .4 ? 1 : 0));
  ph.led.set(call ? (Math.floor(t * 6) % 2 ? 1.6 : .2) : 0); red.intensity = call ? (Math.floor(t * 6) % 2 ? .55 : .12) : 0;
  ph.position.x = .185 + sh * (hash(f, 1) - .5) * .006; ph.handset.rotation.z = sh * (hash(f, 2) - .5) * .07; ph.handset.position.y = .125 + sh * .006 * hash(f, 5);
  B.glow.color.set(t < DEAD ? '#5dff96' : t < GAME ? '#ff4030' : '#7dffb0'); B.glow.intensity = (t < DEAD ? .5 + (t > PICK ? .3 * hash(f, 9) : 0) : t < GAME ? .35 : .6);
  const z = E(t / DUR), zz = E((t - GAME + .3) / 3.4), hand = [Math.sin(t * .9) * .004, Math.sin(t * 1.3 + 1) * .003];
  cam.position.set(mix(.06, 0, z) + hand[0], mix(.60, .44, z) + hand[1] - .10 * zz, mix(1.30, 1.16, z) - .30 * zz); cam.lookAt(mix(.01, 0, zz), mix(.255, .30, zz), 0);
  r.render(scene, cam); K.post(c2, r.domElement, f, { vig: .5 });
  K.cap(c2, ["1996. YOU'RE", 'ROBBING A BANK.'], 285, t, 0, 3.75, { px: 124, hi: 2 });
  K.cap(c2, ['GRANDMA, UPSTAIRS:'], 146, t, PICK + .15, DEAD - .05, { px: 60, color: '#ffcc3a' });
  const L = window.GRAN || [[4.15, 5.6, ['"HELLO?"']], [5.6, 7.85, ['"ARE YOU ON THE', 'COMPUTER AGAIN?"']]]; L.forEach(([a, b, s]) => K.cap(c2, s, 308, t, a, b, { px: 104 }));
  K.cap(c2, ['EVERY. TIME.'], 285, t, DEAD + .1, GAME, { px: 130, color: '#ff6a5a' });
  K.cap(c2, ['SO I MADE IT', 'A GAME.'], 285, t, GAME + .1, DUR, { px: 124, hi: 2 }); K.tag(c2, t, GAME + 1.1); };
Promise.all([K.loadFoot('pc', 80), document.fonts.ready]).then(() => window.READY = true);
