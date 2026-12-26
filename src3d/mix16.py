import sys, json; from snd import *; n = sys.argv[1]; J = json.load(open(f'out/{n}.json')); m = Mix(J['dur']); T = J['dur']; A = 440 * 2 ** (np.array([0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24]) / 12)
def sq(f, d, k): t = tt(d); return edge(band(np.sign(np.sin(PI2 * f * t)), 100, 5000) * np.exp(-t * k))
def note(i): return A[int(i) % 5] * 2 ** (int(i) // 5)
def snd(k, a, dur):
    if k == 'beep': return tone([1050, 2100], .12, 6)
    if k == 'tick': return click() if a is None else click()
    if k == 'thud': return thud(80, .4, 9)
    if k == 'boom': return thud(50, 1., 5) + .15 * np.pad(nz(.3, 200, 3000) * ex(.3, 14), (0, int(1. * SR) - int(.3 * SR)))
    if k == 'printer': d = dur or .3; return nz(d, 600, 5000) * (np.sin(PI2 * 38 * tt(d)) > 0)
    if k == 'tone': return tone([note(0) * 2 ** (a / 12), 2 * note(0) * 2 ** (a / 12)], .42, 4)
    if k == 'spark': return nz(.16, 2000, 11000) * ex(.16, 18) * (rng.random(int(.16 * SR)) > .5)
    if k == 'dots': d = dur; t = tt(d); return edge((nz(d, 900, 7000) * (.35 + .65 * (np.sin(PI2 * 96 * t) > .2)) + .5 * np.sign(np.sin(PI2 * 192 * t)) * .5 + .3 * np.sin(PI2 * 480 * t)) * (.85 + .15 * np.sin(PI2 * 11 * t)), .006, .02) * .6
    if k == 'feed': return (nz(.07, 300, 3000) * ex(.07, 40) + thud(130, .07, 30)[:int(.07 * SR)])
    if k == 'rip': d = .38; return nz(d, 700, 9000) * np.linspace(.4, 1, int(d * SR)) * (.5 + .5 * rng.random(int(d * SR)))
    if k == 'key': return key()
    if k == 'click': return click() if a is None else click() + .25 * np.pad(tone([note(a)], .015), (0, max(0, int(.018 * SR) - int(.015 * SR))))
    if k == 'bop': return tone([330 * 2 ** (a / 12 * 2)], .16, 22) + .4 * thud(150, .16, 25)
    if k == 'bell': return bell()
    if k == 'ding': return bell(1.4)
    if k == 'aww': d = .9; f = np.linspace(330, 215, int(d * SR)); return edge(sum(np.sin(PI2 * np.cumsum(f * r) / SR) for r in (1, 1.26, 1.5)) / 3 + .3 * band(rng.standard_normal(int(d * SR)), 300, 1200), .08, .3)
    if k == 'crowd': d = 2.2; s = nz(d, 500, 3500); return s * np.clip(tt(d) / .1, 0, 1) * ex(d, 1.5) * (.7 + .3 * np.sin(PI2 * 5 * tt(d)))
    if k == 'riser': return riser(dur or .6)
    if k == 'peg': return tone([note(a) * 1.0, note(a) * 2.76], .14, 30)
    if k == 'brick': f = 300 * 2 ** ([0, 2, 4, 7, 9][int(a) % 5] / 12 + int(a) // 5 * .5); return sq(f, .07, 45)
    if k == 'cash': return np.pad(click(), (0, int(.6 * SR) - len(click()))) + .8 * tone([2093, 3136, 4186], .6, 8)
    if k == 'coins': d = dur; o = np.zeros(int(d * SR)); p = 0
    if k == 'coins':
        while p < d - .1: c = tone([2600 + 1800 * rng.random(), 5200], .08, 45); i = int(p * SR); o[i:i + len(c)] += c * .5; p += .12 * (1 - .8 * p / d) * (.5 + rng.random())
        return o
    if k == 'buzzer': return edge(band(np.sign(np.sin(PI2 * 140 * tt(.6))) + np.sign(np.sin(PI2 * 147 * tt(.6))), 100, 3000)) * .6
    if k == 'pop': return tone([420 * 2 ** ((a or 0) / 12)], .09, 35) + .3 * thud(180, .09, 35)
    if k == 'hdd': return (nz(.03, 400, 3500) * ex(.03, 90) + .6 * thud(240 + 40 * (a or 0), .03, 80))
    if k == 'siren': d = 3.2; t = tt(d); return edge(band(np.sin(PI2 * np.cumsum(850 + 260 * np.sin(PI2 * 1.6 * t)) / SR), 300, 3000), .1, .6)
    if k == 'alarm': d = 2.9; t = tt(d); return edge(band(np.sign(np.sin(PI2 * np.where(t % .4 < .2, 880, 660) * t)), 300, 3500), .01, .5) * .5
    if k == 'slide': d = max(.08, dur or .3); t = np.linspace(0, 1, int(d * SR)); return nz(d, 500, 4500) * np.sin(np.pi * t) ** 1.2
    if k == 'whoosh': d = .4; t = np.linspace(0, 1, int(d * SR)); return nz(d, 200, 2500) * np.sin(np.pi * t) ** 2
    if k == 'tock': return thud(420 + 260 * rng.random(), .06, 70) + .7 * nz(.06, 1500, 7000) * ex(.06, 120)
    if k == 'crton': return .5 * tone([11000], .5, 4) + static(.5) * ex(.5, 9)
    raise KeyError(k)
b = J.get('bed')
if b in ('hum', 'drone', 'fan'): m.put(tone([60, 120], T), 0, .06)
if b == 'drone': t = tt(T); m.put(edge(sum(np.sin(PI2 * f * t + 1.5 * np.sin(PI2 * .2 * t)) for f in (110, 164.8, 220)) / 3, .5, .5), 0, .22)
if b == 'fan': m.put(edge(nz(T, 100, 900), .1, .3), 0, .05)
if b == 'crowd': m.put(edge(nz(T, 250, 1400) * (.7 + .3 * np.sin(PI2 * .9 * tt(T))), .1, .3), 0, .14)
for e in J['ev']:
    t, k, g = e[:3]; pan = e[3] if len(e) > 3 and e[3] is not None else 0; a = e[4] if len(e) > 4 else None
    if g and t < T: m.put(snd(k, a, a), t, g * .6, float(np.clip(pan, -1, 1)))
for q in ('music', 'music2'):
    if q in J: m.music(J[q][0], J[q][1], J[q][2], J[q][3], J[q][4] if len(J[q]) > 4 else None)
e = np.zeros(m.N); VC = {}
for z in J['vo']:
    x0, x1, t = z[:3]; k = z[3] if len(z) > 3 else n
    if k not in VC: v = load(f'vo/{k}.mp3'); VC[k] = v / np.abs(v).max()
    seg = VC[k][int(x0 * SR):int((x1 + .04) * SR)]; m.voice(edge(seg, .008, .05), t, 1.1); e[int(t * SR):int((t + x1 - x0) * SR)] = 1
q = int(.14 * SR); e = np.convolve(e, np.ones(q) / q, 'same')[:, None]; m.dry *= 1 - .42 * e; m.wet *= 1 - .5 * e; m.mu *= 1 - .4 * e
sp = e[:, 0] > .9; r = lambda s: 20 * np.log10(np.sqrt(np.mean(band(s, 300, 3400)[sp] ** 2)) + 1e-9); print(n, 'voz-fondo dB', round(r(m.vo) - r((m.dry + m.mu).mean(1) * .45), 1))
m.save(f'out/{n}.wav'); 
if len(sys.argv) < 3: finish([f'out/{n}a.mp4', f'out/{n}b.mp4'], f'out/{n}.wav', f'out/{n}_final.mp4')
