import * as K from './lib.js'; const { THREE } = K;
// grandma's basement: brick wall, wooden desk, warm lamp against the cold glow of the monitor
export function basement(scene, r, cvs, o = {}) {
  K.env(r, scene, o.env ?? .10); scene.background = new THREE.Color('#050406'); scene.fog = new THREE.Fog('#050406', 1.8, 4.5);
  const wd = K.wood(); wd.repeat.set(1.4, .8); const desk = K.box(2.4, .05, o.depth ?? 1.1, .008, K.M('#ffffff', .42, 0, { map: wd, bumpMap: wd, bumpScale: .4 }), 0, -.025, o.depth ? -.55 + o.depth / 2 : 0); scene.add(desk);
  const brick = K.noiseTex(1024, 1024, (g, w, h) => { g.fillStyle = '#2b211c'; g.fillRect(0, 0, w, h); for (let y = 0; y < 16; y++) for (let c = -1; c < 8; c++) { const X = c * 128 + (y % 2) * 64, n = K.hash(y, c); g.fillStyle = `rgb(${96 + 46 * n},${54 + 22 * n},${42 + 16 * n})`; g.fillRect(X + 4, y * 64 + 4, 120, 56); g.fillStyle = `rgba(0,0,0,${.18 * K.hash(c, y)})`; g.fillRect(X + 4, y * 64 + 4 + 40, 120, 16); } });
  brick.repeat.set(2.2, 1.6); const wall = new THREE.Mesh(new THREE.PlaneGeometry(4.4, 3.2), K.M('#ffffff', .95, 0, { map: brick, bumpMap: brick, bumpScale: 2 })); wall.position.set(0, .9, -.62); wall.receiveShadow = true; scene.add(wall);
  const pipe = K.cyl(.035, .035, 5, K.M('#7a6a58', .35, .7), 0, .98, -.56); pipe.rotation.z = Math.PI / 2; scene.add(pipe);
  const crt = K.crt(cvs, o); crt.position.set(o.cx ?? 0, .295, -.18); scene.add(crt);
  const key = new THREE.SpotLight('#ffb066', o.key ?? 9, 5, .62, .8, 1.6); key.position.set(-1.05, 1.35, .75); key.target.position.set(-.05, .05, .05); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0004; key.shadow.normalBias = .01; key.shadow.radius = 5; scene.add(key, key.target);
  const rim = new THREE.SpotLight('#5f86ff', o.rim ?? 6, 5, .7, .9, 1.6); rim.position.set(1.4, 1.2, -.3); rim.target.position.set(.1, .15, 0); scene.add(rim, rim.target);
  const glow = new THREE.PointLight('#5dff96', .5, 1.6, 1.6); glow.position.set(o.cx ?? 0, .28, .12); scene.add(glow);
  return { crt, key, rim, glow };
}
