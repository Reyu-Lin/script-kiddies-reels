import sys; from snd import *; which = sys.argv[1]
if which == 'v1':
    m = Mix(12.2); P, D, G = 3.9, 7.9, 9.0
    m.put(modem(P), 0, .15, -.45); m.put(tone([60, 120], D), 0, .05); m.put(nz(D, 2000, 9000), 0, .012)
    for t in [.1, .22, .31, .47, .58, .66, .83, .95, 1.62, 1.74, 1.9, 2.02, 2.95, 3.08, 3.2, 3.28, 3.41]: m.put(key(), t, .5, .1)
    for t, f in [(0, 660), (1.3, 740), (2.7, 880)]: m.put(tone([f, f * 2], .12, 12), t, .35)
    m.put(click(), P, 1, .5); m.put(bell(), P + .02, .45, .5); m.put(static(.25) * ex(.25, 9), P, .4)
    for i in range(26):
        t = P + .1 + i * .15; k = .35 if (4.1 < t < 5.0 or 5.55 < t < 7.6) else 1; m.put(modem(.09 + .05 * rng.random()) * (1 if rng.random() > .35 else 0), t, .17 * k, -.45); m.put(static(.05), t + .05, .10 * k)
    m.voice(wah([(.24, 330, 300), (.52, 300, 520)]), 4.18, .85); m.voice(wah([(.15, 350, 340), (.14, 330, 330), (.16, 380, 360), (.11, 320, 310), (.19, 430, 400), (.20, 470, 430), (.15, 380, 350), (.14, 340, 350), (.46, 380, 620)]), 5.62, 1.0)
    m.put(thud(60, .8, 6), D, 1.1, 0, .5); m.put(tone([180, 183], .75), D + .06, .22); m.put(click(), D, .8)
    m.put(riser(.35), G - .35, .3); m.put(thud(52, .9, 5), G, 1.1, 0, .4); m.put(static(.3) * ex(.3, 10), G, .25); m.music('tension', G, 12, .55); m.put(thud(80, .4, 9), G + 1.1, .5)
if which == 'v2':
    m = Mix(12.0); J = 7.2; m.put(static(1.5) * np.linspace(1, .12, int(1.5 * SR)), 0, .26); m.put(static(J - 1.5), 1.5, .022); m.put(tone([60, 120], J), 0, .05)
    s = tt(J); f = np.where(np.sin(s * 7.5) > 0, 660, 520); f = np.convolve(f, np.ones(2500) / 2500, 'same'); w = band(np.sin(PI2 * np.cumsum(f) / SR) + .4 * np.sin(PI2 * np.cumsum(2 * f) / SR), 300, 2200); m.put(edge(w, .4, .15), 0, .085, -.5, .9)
    for k in range(3): 
        t = .3 + k * .25
        while t < J - .5:
            sy = [(.10 + .12 * rng.random(), p := 150 + 90 * rng.random() + 70 * k, p * (.85 + .3 * rng.random())) for _ in range(int(rng.integers(4, 9)))]; q = wah(sy); q = q[:int((J - t) * SR)]; m.put(q, t, .085, (k - 1) * .8, .35); t += len(q) / SR + .15 + .3 * rng.random()
    for i in range(15):
        a = 1.3 + rng.random() * 5.6; m.put(static(.09), a, .16, rng.random() * 1.8 - .9); m.put(click(), a, .3, rng.random() * 1.8 - .9)
        m.put(thud(120, .12, 26), .15 + rng.random() * 1.1, .4, rng.random() * 1.8 - .9)
    for t in (0, 3.3): m.put(thud(65, .6, 7), t, .8)
    m.put(riser(1.0), J - 1.0, .5)
    for i in range(3):
        for j in range(5): t = J + (abs(i - 1) + abs(j - 2)) * .13; m.put(thud(150 - 14 * j, .16, 20), t, .5, (i - 1) * .8); m.put(static(.10), t - .04, .13, (i - 1) * .8)
    m.put(thud(48, 1.2, 4), J, 1.2, 0, .5); m.music('tension', J, 12, .6); m.put(thud(80, .4, 9), J + 2.4, .5)
    v = load('out/tv_vo.mp3'); v = v / np.abs(v).max()
    for x0, x1, t in [(0, 2.60, .15), (2.88, 4.84, 3.42), (5.07, 6.07, 7.66), (6.32, 9.34, 8.86)]: seg = v[int(x0 * SR):int(x1 * SR)]; m.voice(edge(seg, .01, .05), t, 1.05)
    e = np.zeros(m.N)
    for x0, x1, t in [(0, 2.60, .15), (2.88, 4.84, 3.42), (5.07, 6.07, 7.66), (6.32, 9.34, 8.86)]: e[int(t * SR):int((t + x1 - x0) * SR)] = 1
    q = int(.16 * SR); e = np.convolve(e, np.ones(q) / q, 'same')[:, None]; m.dry *= 1 - .74 * e; m.wet *= 1 - .74 * e; m.mu *= 1 - .35 * e; m.vo *= 1.12
    if len(sys.argv) > 3: m.vo *= 0 if sys.argv[3] == 'bed' else 1; m.dry *= 0 if sys.argv[3] == 'vo' else 1; m.wet *= 0 if sys.argv[3] == 'vo' else 1; m.mu *= 0 if sys.argv[3] == 'vo' else 1
if which == 'v3':
    m = Mix(12.4); O, SH = 6.75, 9.0; m.music('sotano1', 0, 6, .34, O); m.put(tone([60, 120], 12.3), 0, .03)
    for t in [.12, 1.95, 3.75, 5.45, 9.75]: m.put(buzz(), t, .75, 0, .2); [m.put(tone([2950, 5900], .07), t + d, .16) for d in (0, .11, .22)]
    for i, t in enumerate([5.75, 6.02, 6.28, 6.52]): m.put(thud(95, .22, 16), t, .45 + .18 * i, .7, .8)
    k = tt(.5); m.put(edge(band(np.sign(np.sin(PI2 * np.cumsum(np.linspace(190, 330, len(k)) * (1 + .1 * np.sin(PI2 * 23 * k))) / SR)), 300, 2600), .05, .1), O - .12, .16, .7, .7); m.put(click(), O - .12, .9, .1)
    t = O + .02
    while t < SH - .85: m.put(key(), t, .62, .05); t += .045 + .05 * rng.random()
    m.voice(wah([(.42, 260, 330), (.30, 330, 250)], False), 7.95, .8); [m.put(tone([1250, 2110, 3400], .3, 18), SH - .55 + d, .22, .7) for d in (0, .16)]
    m.put(thud(70, .5, 9), SH, 1.2, .7, .8); m.put(nz(.06, 200, 3000) * ex(.06, 60), SH, .8, .7, .8); m.put(thud(110, .3, 12), SH + .25, .5); m.music('tension', SH + .25, 12, .55); m.put(thud(80, .4, 9), SH + 1.0, .5)
if which == 'v4':
    T = 12; L = int(T * SR); t = np.arange(L) / SR; sh = np.zeros(L)            # Shepard riser: climbs for ever and meets itself at the loop
    for k in range(9): o = k + t / T; f = 27.5 * 2 ** o; a = np.exp(-.5 * ((o - 4.2) / 1.5) ** 2); sh += a * np.sin(PI2 * (27.5 * T / np.log(2) * (2 ** o - 2 ** k)))
    m = Mix(T); m.put(sh / 4, 0, .16, 0, .2); bp = [0, 0, 3, 3, 5, 5, 7, 3]; ar = [0, 7, 12, 15, 12, 7, 19, 15]
    for b in range(24):
        q = b * .5; m.put(thud(52, .30, 11), q, .95, 0, .05); r0 = 55 * 2 ** (bp[(b // 3) % 8] / 12)
        for h in range(4):
            s = q + h * .125; m.put(nz(.03, 6000, 12000) * ex(.03, 120), s, .12 if h % 2 else .06, .3); d = .11; x = tt(d); n = r0 * 4 * 2 ** (ar[(b * 4 + h) % 8] / 12); sq = band(np.sign(np.sin(PI2 * n * x)), 200, 4200) * ex(d, 16); m.put(edge(sq), s, .13, -.4 + .8 * (h % 2), .6)
        x = tt(.40); m.put(edge(band(np.sign(np.sin(PI2 * r0 * x)), 40, 700) * ex(.40, 5)), q + .25 * (b % 2 == 1), .34, 0, .03)
        if b % 2: m.put(nz(.14, 900, 6000) * ex(.14, 26), q, .34, 0, .5)
    for a in [0, 1.5, 2.75, 4.7, 6.7, 8.2, 10]: m.put(thud(74, .3, 10), a, .45); m.put(key(), a, .7)
m.save(f'out/{which}{sys.argv[3] if len(sys.argv) > 3 else ""}.wav'); 
if len(sys.argv) == 3: finish([f'out/{which}a.mp4', f'out/{which}b.mp4'], f'out/{which}.wav', f'out/{which}_final.mp4')
print(which, 'ok')
