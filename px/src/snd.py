# Stereo sound bench: synthesised effects placed in a small basement reverb, music ducked under the voice.
import numpy as np, subprocess, wave, os
SR = 44100; rng = np.random.default_rng(5); PI2 = 2 * np.pi
def tt(d): return np.arange(int(d * SR)) / SR
def load(p, ss=0):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(a, np.int16).astype(np.float64) / 32768
def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); F *= np.clip((f - lo * .7) / (lo * .3 + 1), 0, 1) * np.clip((hi * 1.3 - f) / (hi * .3), 0, 1); return np.fft.irfft(F, len(x))
def nz(d, lo, hi): s = band(rng.standard_normal(int(d * SR)), lo, hi); return s / (np.abs(s).max() + 1e-9)
def ex(d, k): return np.exp(-tt(d) * k)
def edge(s, a=.004, r=.02): n = len(s); i = np.arange(n) / SR; return s * np.clip(i / a, 0, 1) * np.clip((n / SR - i) / r, 0, 1)
def tone(fs, d, k=0): t = tt(d); s = sum(np.sin(PI2 * f * t) for f in fs) / len(fs); return edge(s * (np.exp(-t * k) if k else 1))
def thud(f=70, d=.6, k=7): t = tt(d); return np.sin(PI2 * (f * t + f * .5 / 12 * (1 - np.exp(-12 * t)))) * np.exp(-t * k)
def click(): return nz(.018, 1200, 7000) * ex(.018, 220) + .5 * np.pad(thud(210, .015, 60), (0, int(.018 * SR) - int(.015 * SR)))
def key(): return nz(.04, 1400, 6500) * ex(.04, 130) * (.6 + .4 * rng.random()) + .35 * thud(170, .04, 60)
def riser(d): n = int(d * SR); w = nz(d, 200, 5000); return w * np.linspace(0, 1, n) ** 3
def modem(d):  # data burst: scrambled carriers plus hiss, like a V.34 line in use
    t = tt(d); s = nz(d, 500, 3200) * .55; sym = np.repeat(rng.choice([1200, 1800, 2400], int(d * 60) + 1), SR // 60)[:len(t)]; s = s + .35 * np.sin(PI2 * np.cumsum(np.resize(sym, len(t))) / SR); return edge(s / 1.2, .02, .03)
def bell(d=.9): return (tone([1480], d, 5) + .6 * tone([1865], d, 6) + .3 * tone([3020], d, 9)) / 1.6
class Mix:
    def __init__(s, T): s.T = T; s.N = int(T * SR); s.dry = np.zeros((s.N, 2)); s.wet = np.zeros((s.N, 2)); s.vo = np.zeros(s.N); s.mu = np.zeros((s.N, 2))
    def put(s, x, t, g=1., pan=0., rev=.25):
        i = int(t * SR); x = x[max(0, -i):]; i = max(i, 0); j = min(s.N, i + len(x)); 
        if j <= i: return
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4); st = np.stack([x[:j - i] * l, x[:j - i] * r], 1) * g * 1.2; s.dry[i:j] += st; s.wet[i:j] += st * rev
    def voice(s, x, t, g=1.): x = x / (np.abs(x).max() + 1e-9) * .8 * g; i = int(t * SR); j = min(s.N, i + len(x)); s.vo[i:j] += x[:j - i]
    def music(s, name, t0, ss, g=.3, t1=None):
        m = load(f'/home/claude/la-secta/musica/{name}.mp3', ss); i = int(t0 * SR); n = min(s.N - i, len(m)); m = m[:n] / (np.abs(m[:n]).max() + 1e-9); k = np.arange(n) / SR; e = np.clip(k / .15, 0, 1) * np.clip(((t1 or s.T) - t0 - k) / .3, 0, 1); s.mu[i:i + n] += (m * e * g)[:, None]
    def save(s, p):
        n = int(.55 * SR); ir = np.stack([band(rng.standard_normal(n), 150, 5000) * ex(.55, 9) for _ in range(2)], 1)[:n]; ir /= np.sqrt((ir ** 2).sum(0)); L = s.N + n; w = np.stack([np.fft.irfft(np.fft.rfft(s.wet[:, c], L) * np.fft.rfft(ir[:, c], L), L)[:s.N] for c in (0, 1)], 1)
        q = int(.12 * SR); env = np.convolve(np.abs(s.vo), np.ones(q) / q, 'same'); d = (1 - .62 * np.clip(env / .05, 0, 1))[:, None]
        o = np.tanh(1.05 * ((s.dry + .9 * w) * (.45 + .55 * d) + s.mu * d + s.vo[:, None])); k = np.arange(s.N) / SR; o *= np.clip((s.T - k) / .06, 0, 1)[:, None]
        with wave.open(p, 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((o * 31000).astype(np.int16).tobytes())
def finish(parts, wav, out):
    open('out/l.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'out/l.txt', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '224k', '-ar', '44100', '-af', 'loudnorm=I=-14:TP=-1.5', '-movflags', '+faststart', '-shortest', out], check=True)
def wah(syl, phone=True):  # cartoon adult: a muted trombone speaking in syllables (dur, pitch start, pitch end)
    out = []
    for d, a, b in syl:
        n = int(d * SR); t = np.arange(n) / SR; f = np.linspace(a, b, n) * (1 + .018 * np.sin(PI2 * 6.2 * t)); ph = np.cumsum(f) / SR; s = sum(np.sin(PI2 * k * ph) / k ** .75 for k in range(1, 16))
        lo, mid, hi = band(s, 150, 500), band(s, 500, 1050), band(s, 1100, 2400); w = np.sin(np.pi * np.clip(t / d, 0, 1)) ** .8; o = lo * (1 - .45 * w) + mid * (.25 + 1.3 * w) + hi * .7 * w ** 2; e = np.clip(t / .025, 0, 1) * np.clip((d - t) / .05, 0, 1) * (.45 + .55 * w); out += [o * e, np.zeros(int(.022 * SR))]
    x = np.concatenate(out); x = band(x, 330, 3200) if phone else x; return np.tanh(1.6 * x / (np.abs(x).max() + 1e-9))
def buzz(d=.85):  # pager motor rattling on wood
    t = tt(d); g = ((t % .43) < .34).astype(float); g = np.convolve(g, np.ones(400) / 400, 'same'); return (np.sign(np.sin(PI2 * 148 * t)) * .35 + nz(d, 90, 900) * (.5 + .5 * np.sin(PI2 * 74 * t)) * .8) * g
def static(d): return nz(d, 900, 9000)
