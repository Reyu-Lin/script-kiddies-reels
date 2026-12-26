// node film.mjs <name> still 10,40 | node film.mjs <name> video <from> <to> <out.mp4>
import { chromium } from 'playwright-core'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { spawn, execSync } from 'child_process';
const [name, mode, a, b, out] = process.argv.slice(2), root = process.cwd();
execSync(`npx esbuild src/${name}.js --bundle --format=iife --outfile=dist/${name}.js --log-level=error`);
const html = `<!doctype html><meta charset=utf-8><body style="margin:0;background:#000"><canvas id=gl width=1080 height=1920 style="display:none"></canvas><canvas id=c width=1080 height=1920></canvas><script src="/dist/${name}.js"></script>`;
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') { r.setHeader('content-type', 'text/html'); return r.end(html); } const p = path.join(root, u); if (!p.startsWith(root) || !fs.existsSync(p)) { r.statusCode = 404; return r.end(); } r.end(fs.readFileSync(p)); }).listen(0, '127.0.0.1');
await new Promise(k => srv.once('listening', k));
const br = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }).catch(() => chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }));
const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } }); pg.on('pageerror', e => console.log('ERR', e.message)); pg.on('console', m => { if (m.type() === 'error' || /respuesta/.test(m.text())) console.log('CON', m.text()); });
await pg.goto(`http://127.0.0.1:${srv.address().port}/`); await pg.waitForFunction(() => window.READY, null, { timeout: 120000 });
const grab = f => pg.evaluate(i => { window.draw(i); return document.getElementById('c').toDataURL('image/jpeg', .94); }, f).then(s => Buffer.from(s.split(',')[1], 'base64'));
const N = await pg.evaluate(() => window.FRAMES);
if (mode === 'meta') { fs.writeFileSync('out/'+name+'.json', JSON.stringify(await pg.evaluate(() => window.META))); console.log(name, N); await br.close(); srv.close(); process.exit(0); }
if (mode === 'still') { for (const f of a.split(',').map(Number)) { const t = Date.now(); fs.writeFileSync(`stills/${name}-${String(f).padStart(4, '0')}.jpg`, await grab(f)); console.log(f, Date.now() - t, 'ms of', N); } }
else { const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'mjpeg', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out + '.tmp.mp4']); const end = Math.min(N, +b); for (let f = +a; f < end; f++) { if (!ff.stdin.write(await grab(f))) await new Promise(k => ff.stdin.once('drain', k)); } ff.stdin.end(); await new Promise(k => ff.on('close', k)); fs.renameSync(out + '.tmp.mp4', out); console.log('done', a, end); }
await br.close(); srv.close();
