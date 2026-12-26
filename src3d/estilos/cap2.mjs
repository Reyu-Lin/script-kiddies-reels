import { chromium } from 'playwright-core'; import fs from 'fs';
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const pg = await br.newPage({ viewport: { width: 1280, height: 800 } }); pg.on('pageerror', e => console.log('ERR', e.message));
await pg.goto('file:///home/claude/la-secta/index-en.html'); await pg.waitForTimeout(2500);
const out = await pg.evaluate(async () => { const o = {}; window.requestAnimationFrame = () => 0; await new Promise(k => setTimeout(k, 200)); const S = GameState; Tuto.isOpen = () => true; Tuto.target = () => null; Engine.isHeld = () => false; S.meta.isPaused = false; S.meta.energyOn = false; S.meta.sectName = 'Null Saints'; S.history.reports = []; S.activeAttacks = [];
  const f0 = S.team[0], cv = document.getElementById('cv'), lab = [];
  const go = (lv, n, st, heat, skip) => { S.hq.level = lv === 4 ? 3 : lv; S.hq.reno = lv === 4; S.hq.maxHackers = n; S.resources.policeHeat = heat || 0; S.team = Array.from({ length: n }, (_, i) => ({ ...f0, id: 'h' + i, name: 'x', desk: i, spriteVariant: i % 4, look: i === 1 || i === 4 ? 'hk2' : null, status: st && st[i] ? st[i] : 'WORKING' })); setLevel(lv); if (skip != null) { ITEMS = LV.items.filter((_, i) => i !== skip); } };
  const snap = (nm, t) => { Scene.draw(t, 0); o[nm] = cv.toDataURL('image/png'); };
  for (const lv of [1, 2, 3, 4]) { go(lv, Math.min(6, LEVELS[lv - 1].desks.length)); Scene.draw(0, 0); await new Promise(k => setTimeout(k, 400)); }
  for (const lv of [1, 2, 3, 4]) { go(lv, lv === 1 ? 1 : Math.min(6, LEVELS[lv - 1].desks.length)); for (let i = 0; i < 9; i++) snap(`L${lv}_${i}`, 1800 * 5 + i * 200 + 10); }
  for (const lv of [2, 3]) { const n = LEVELS[lv - 1].desks.length; go(lv, n, null, 90); for (let i = 0; i < 18; i++) snap(`H${lv}_${i}`, 9010 + i * 200); }
  go(3, 6, { 3: 'X' }); for (let i = 0; i < 9; i++) snap(`M3_${i}`, 9010 + i * 200);
  { const keep = LEVELS[1].items; go(2, 4); const d = LV.desks[1], pc = d.pc; ITEMS = keep.filter((_, i) => i !== 8); for (let i = 0; i < 9; i++) snap(`T2_${i}`, 9010 + i * 200); ITEMS = keep; }
  const face = {}; for (const k of [0, 1, 2, 3]) { const c = Scene.hk[k][0]; o['F' + k] = c.toDataURL('image/png'); } o.F4 = Scene.hk2[0].toDataURL('image/png'); o.info = JSON.stringify({ al: DATA.ALIASES, nm: DATA.NAMES, opA: DATA.OP_A, opB: DATA.OP_B, vec: Object.values(DATA.VECTORS || {}).map(v => v.name), tg: Object.values(DATA.TARGETS).map(v => v.name) }); return o; });
fs.writeFileSync('gi.json', out.info); delete out.info; for (const k in out) fs.writeFileSync(`art/room/${k}.png`, Buffer.from(out[k].split(',')[1], 'base64')); console.log(Object.keys(out).length); await br.close();
