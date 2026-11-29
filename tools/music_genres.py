# Generi musicali originali (sintesi, nessun brano protetto). Ogni genere ha strumenti propri.
import numpy as np
from scipy import signal
SR = 44100
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda L: np.arange(int(L)) / SR

def lp(x, f, o=2): return signal.lfilter(*signal.butter(o, min(f, SR/2-100) / (SR / 2), 'low'), x)
def hp(x, f, o=2): return signal.lfilter(*signal.butter(o, f / (SR / 2), 'high'), x)
def bp(x, a, b): return signal.lfilter(*signal.butter(2, [a / (SR / 2), b / (SR / 2)], 'band'), x)
def env(L, a=.005, d=.3, s=.0, r=.0):
    t = T(L); e = np.minimum(1, t / max(a, 1e-4)) * (s + (1 - s) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4))); return e

# ---------- strumenti ----------
def kick(rng, punch=1.0, L=.35):
    t = T(L * SR); return np.sin(2*np.pi*np.cumsum(150*punch*np.exp(-t*25)+45)/SR) * np.exp(-t*9)
def snare(rng, L=.22, tone=190):
    t = T(L * SR); n = bp(rng.standard_normal(len(t)), 1500, 7000) * np.exp(-t*18); return n*.8 + np.sin(2*np.pi*tone*t)*np.exp(-t*30)*.5
def hat(rng, L=.05, open_=False):
    t = T((.25 if open_ else L) * SR); return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t*(12 if open_ else 70))
def clap(rng):
    t = T(.2 * SR); n = bp(rng.standard_normal(len(t)), 900, 4000); e = sum(np.exp(-np.maximum(0, t-d)*40)*(t >= d) for d in (0, .01, .02)); return n*e*.6
def b808(f, L, glide_from=None):
    t = T(L * SR); fr = f if glide_from is None else f + (glide_from - f) * np.exp(-t*12)
    x = np.sin(2*np.pi*np.cumsum(fr)/SR) * np.exp(-t*1.8); return np.tanh(x*2.2) * .7
def taiko(rng):
    t = T(.7 * SR); return (np.sin(2*np.pi*np.cumsum(90*np.exp(-t*8)+55)/SR) + lp(rng.standard_normal(len(t)), 600)*.6) * np.exp(-t*6)
def karplus(f, L, rng, bright=.5):
    N = int(SR / f); buf = rng.uniform(-1, 1, N) * (1 - bright * .5); out = np.zeros(int(L * SR))
    for i in range(len(out)):
        out[i] = buf[i % N]; buf[i % N] = .5 * (buf[i % N] + buf[(i + 1) % N]) * .996
    return out
def piano(f, L, vel=1.0):
    t = T(L * SR); x = sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k)) * np.exp(-t*(1.6+k*.9)) / k**1.1 for k in range(1, 8))
    return x * (1 - np.exp(-t*300)) * vel
def rhodes(f, L):
    t = T(L * SR); mod = np.sin(2*np.pi*f*t) * 1.2 * np.exp(-t*3)
    return np.sin(2*np.pi*f*t + mod) * np.exp(-t*1.8) * (1 - np.exp(-t*200)) * (1 + .25*np.sin(2*np.pi*5*t))
def marimba(f, L):
    t = T(L * SR); return (np.sin(2*np.pi*f*t) + .35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*12)) * np.exp(-t*7) * (1 - np.exp(-t*800))
def bell(f, L):
    t = T(L * SR); return (np.sin(2*np.pi*f*t) + .5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*4) + .25*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*8)) * np.exp(-t*2.5)
def strings(f, L, att=.4):
    t = T(L * SR); x = sum(signal.sawtooth(2*np.pi*f*(1+d)*t) for d in (-.006, -.002, .003, .007)) / 4
    return lp(x, 2500) * np.minimum(1, t/att) * np.minimum(1, (L - t) / .25 + .0)
def pad(f, L, att=.6):
    t = T(L * SR); x = sum(signal.sawtooth(2*np.pi*f*(1+d)*t) for d in (-.01, 0, .01)) / 3
    return lp(x, 1400) * np.minimum(1, t/att) * np.clip((L - t) / .3, 0, 1)
def slap(f, L):
    t = T(L * SR); x = signal.square(2*np.pi*f*t) * .5 + signal.sawtooth(2*np.pi*f*t) * .5
    cut = 400 + 3500 * np.exp(-t*25); y = np.zeros_like(x); a = 0.0
    for i in range(len(x)):  # filtro one-pole con cutoff variabile (attacco "schioccato")
        k = 1 - np.exp(-2*np.pi*cut[i]/SR); a += k * (x[i] - a); y[i] = a
    return y * np.exp(-t*5)
def brass(f, L):
    t = T(L * SR); x = sum(signal.sawtooth(2*np.pi*f*(1+d)*t) for d in (-.004, .004)) / 2
    return lp(x, 3000) * env(len(t), .02, .25, .5) * np.clip((L - t) / .05, 0, 1)
def guitar_chop(f, L, rng):
    return hp(karplus(f, L, rng, .9), 300) * np.exp(-T(L*SR)*14)
def arp_saw(f, L):
    t = T(L * SR); return lp(signal.sawtooth(2*np.pi*f*t), 2200) * np.exp(-t*6)
def whistle(f, L):
    t = T(L * SR); vib = 1 + .006*np.sin(2*np.pi*5.5*t); return np.sin(2*np.pi*np.cumsum(f*vib)/SR) * np.minimum(1, t/.04) * np.clip((L-t)/.08, 0, 1)
def crackle(N, rng):
    x = np.zeros(N); idx = rng.integers(0, N, N // 900); x[idx] = rng.uniform(-1, 1, len(idx)); return lp(x, 4000) * .5 + lp(rng.standard_normal(N), 900) * .015

CH = {'maj': [0, 4, 7], 'min': [0, 3, 7], 'maj7': [0, 4, 7, 11], 'min7': [0, 3, 7, 10], 'sus': [0, 5, 7], 'dom7': [0, 4, 7, 10]}

def render_dry(genre, seconds, seed=0, key=0, drop_at=.45, _chords=None):
    rng = np.random.default_rng(seed); N = int(seconds * SR); m = np.zeros(N)
    def add(t0, sig, g=1.0):
        s = int(t0 * SR)
        if s >= N or s < 0: return
        e = min(N, s + len(sig)); m[s:e] += g * sig[:e - s]
    G = GENRES[genre]; bpm = G['bpm']; b = 60 / bpm; bar = 4 * b; k0 = G['key'] + key
    prog = G['prog']; t0 = drop_at
    if drop_at > 0:  # riser verso il gancio
        n = int(drop_at * SR); r = rng.standard_normal(n) * np.linspace(0, 1, n) ** 2; add(0, hp(r, 2000), .2)
    nbars = int((seconds - t0) / bar) + 1
    for bi in range(nbars):
        st = t0 + bi * bar; root, q = prog[bi % len(prog)]; chord = [k0 + root + i for i in CH[q]]
        G['fn'](add, rng, st, b, bar, chord, k0 + root, bi)
        if _chords is not None: _chords.append((st, bar, chord, k0 + root))
    if 'tex' in G: m += G['tex'](N, rng)
    m = lp(m, 15000); return m / (np.max(np.abs(m)) + 1e-9)

# ---------- generi ----------
def g_lofi(add, rng, st, b, bar, ch, r, bi):
    sw = b * .18
    for i in range(4):
        if i in (0, 2) or (i == 3 and bi % 2): add(st + i*b + (sw if i == 3 else 0), lp(kick(rng, .7), 900), .8)
        if i in (1, 3): add(st + i*b, lp(snare(rng), 3500), .45)
        for h in (0, 1): add(st + i*b + h*b/2 + (sw if h else 0), lp(hat(rng), 6000), .12)
    for k, n in enumerate(ch): add(st + k*.03, rhodes(mtof(n + 12), bar*.95), .22)
    add(st, np.sin(2*np.pi*mtof(r - 12)*T(bar*SR)) * np.exp(-T(bar*SR)*1.2), .5)
    mel = [7, 4, 2, 0, 2, 4, 9, 7]
    for j in range(4): add(st + j*b + (sw if j % 2 else 0), piano(mtof(r + 24 + mel[(bi*4+j) % 8]), b*1.6, .8), .22)
def g_funk(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, kick(rng), .9); add(st + i*b + b/2, hat(rng, open_=True), .18)
        if i in (1, 3): add(st + i*b, clap(rng), .5); add(st + i*b, snare(rng), .3)
    for pos, o in ((0, 0), (.5, 12), (1.5, 0), (2, 12), (2.75, 0), (3.5, 12)): add(st + pos*b, slap(mtof(r - 12 + o), b*.45), .55)
    for pos in (.5, 1.5, 2.5, 3.5): add(st + pos*b, sum(guitar_chop(mtof(n + 12), b*.3, rng) for n in ch) / 3, .35)
    if bi % 2 == 1:
        for pos in (0, .5, 2.5): add(st + pos*b, sum(brass(mtof(n + 12), b*.4) for n in ch) / 3, .35)
def g_epic(add, rng, st, b, bar, ch, r, bi):
    for pos in (0, 1.5, 2, 3, 3.5): add(st + pos*b, taiko(rng), .8 if pos in (0, 2) else .5)
    for n in ch: add(st, strings(mtof(n), bar, .5), .25); add(st, strings(mtof(n + 12), bar, .5), .12)
    for j in range(8): add(st + j*b/2, strings(mtof(ch[j % len(ch)] + 24), b/2*.9, .02) * np.exp(-T(b/2*.9*SR)*6), .2)
    add(st, pad(mtof(r - 12), bar), .35)
    if bi % 2: add(st + 3*b, hp(rng.standard_normal(int(b*SR)) * np.linspace(0, 1, int(b*SR))**2, 3000), .15)
def g_dembow(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, kick(rng, 1.2), .85)
        add(st + i*b + .75*b, snare(rng, tone=230), .4); add(st + i*b + 1.5*b if i in (0, 2) else st + i*b + .5*b, snare(rng, tone=230), .35 if i in (0, 2) else 0)
        for h in range(2): add(st + i*b + h*b/2, hat(rng), .12)
    add(st, b808(mtof(r - 24), bar*.9), .6)
    mel = [0, 3, 7, 10, 7, 3, 5, 7]
    for j in range(8): add(st + j*b/2 + (.0 if j % 3 else .0), marimba(mtof(r + 24 + [0, 2, 3, 5, 7, 8, 10][mel[(j + bi) % 8] % 7]), b*.6), .3)
def g_synthwave(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, kick(rng), .85)
        if i in (1, 3):  # rullante "gated" anni 80
            s = snare(rng, .4); s = s * (T(len(s)) < .18); add(st + i*b, s + hp(rng.standard_normal(len(s)), 2000)*np.exp(-T(len(s))*6)*(T(len(s)) < .18)*.5, .5)
        for h in range(2): add(st + i*b + h*b/2, hat(rng), .1)
    for n in ch: add(st, pad(mtof(n + 12), bar, .3), .18)
    for j in range(16): add(st + j*b/4, arp_saw(mtof(ch[j % len(ch)] + 24 + (12 if j % 8 > 5 else 0)), b/4), .18)
    for pos in range(8): add(st + pos*b/2, np.tanh(signal.sawtooth(2*np.pi*mtof(r - 12)*T(b/2*SR))*2) * np.exp(-T(b/2*SR)*5), .3)
def g_acoustic(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, lp(kick(rng, .8), 1500), .6)
        if i in (1, 3): add(st + i*b, clap(rng), .45)
    for pos, dn in ((0, 1), (1, 1), (1.5, 0), (2.5, 0), (3, 1), (3.5, 0)):  # strumming
        notes = ch + [ch[0] + 12]; seq = notes if dn else notes[::-1]
        for k, n in enumerate(seq): add(st + pos*b + k*.012, karplus(mtof(n + 12), b*1.2, rng, .6), .14)
    add(st, karplus(mtof(r - 12), bar*.5, rng, .3), .4); add(st + 2*b, karplus(mtof(r - 5), bar*.5, rng, .3), .35)
    if bi % 2 == 1:
        mel = [7, 9, 7, 4, 2, 4, 0]
        for j, d in enumerate(mel): add(st + j*b/2, whistle(mtof(r + 24 + d), b/2*.9), .18)
def g_trap(add, rng, st, b, bar, ch, r, bi):
    hb = b  # mezza velocità percepita
    add(st, kick(rng, 1.1), .9); add(st + 2.5*b, kick(rng, 1.1), .7)
    add(st + 2*b, clap(rng), .55); add(st + 2*b, snare(rng), .35)
    for j in range(16):
        add(st + j*b/4, hat(rng), .12 if j % 2 else .16)
        if j in (13, 14, 15) and bi % 2: [add(st + j*b/4 + q*b/12, hat(rng), .1) for q in range(3)]
    add(st, b808(mtof(r - 24), bar*.6, glide_from=mtof(r - 17)), .7); add(st + 2.5*b, b808(mtof(r - 21), b*1.2), .55)
    mel = [12, 10, 7, 3, 7, 10, 8, 7]
    for j in range(8): add(st + j*b/2, bell(mtof(r + 24 + mel[(j + bi*2) % 8] - 12), b*1.2), .16)
def g_tropical(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, lp(kick(rng, .9), 2000), .75); add(st + i*b + b/2, hat(rng), .12)
        if i in (1, 3): add(st + i*b, clap(rng), .3)
    for pos in (0, .75, 1.5, 2, 2.75, 3.5): add(st + pos*b, sum(marimba(mtof(n + 12), b*.5) for n in ch) / 3, .3)
    add(st, np.sin(2*np.pi*mtof(r - 12)*T(bar*SR)) * np.exp(-T(bar*SR)*1.5), .45)
    mel = [7, 4, 7, 9, 7, 4, 2, 0]
    for j in range(8):
        f = mtof(r + 24 + mel[(j + bi) % 8]); w = whistle(f, b*.5) * .8 + bell(f, b*.5) * .3; add(st + j*b/2, w, .15)

GENRES = {
 'lofi':      dict(bpm=84,  key=50, prog=[(0, 'maj7'), (9, 'min7'), (5, 'maj7'), (7, 'dom7')], fn=g_lofi, tex=lambda N, rng: crackle(N, rng),
                   desc="Lo-fi con pianoforte e piano elettrico, fruscio da vinile: rilassato e 'da fidarsi'"),
 'funk':      dict(bpm=116, key=52, prog=[(0, 'min7'), (5, 'dom7'), (0, 'min7'), (7, 'dom7')], fn=g_funk,
                   desc="Funk/disco: basso slap, chitarra ritmica, fiati: allegro e coinvolgente"),
 'epico':     dict(bpm=92,  key=50, prog=[(0, 'min'), (8, 'maj'), (3, 'maj'), (10, 'maj')], fn=g_epic,
                   desc="Cinematico epico: tamburi taiko e archi: tensione e attesa, da 'grande occasione'"),
 'dembow':    dict(bpm=96,  key=55, prog=[(0, 'min'), (8, 'maj'), (3, 'maj'), (10, 'maj')], fn=g_dembow,
                   desc="Reggaeton/latino: ritmo dembow, marimba e basso 808: estivo e ballabile"),
 'synthwave': dict(bpm=112, key=50, prog=[(0, 'min'), (8, 'maj'), (5, 'min'), (10, 'maj')], fn=g_synthwave,
                   desc="Synthwave anni '80: arpeggi, rullante gated, pad: notturno, da 'auto e strada'"),
 'acustico':  dict(bpm=112, key=55, prog=[(0, 'maj'), (7, 'maj'), (9, 'min'), (5, 'maj')], fn=g_acoustic,
                   desc="Pop acustico: chitarra pizzicata, battimani, fischio: positivo e umano"),
 'trap':      dict(bpm=140, key=49, prog=[(0, 'min'), (8, 'maj'), (5, 'min'), (7, 'maj')], fn=g_trap,
                   desc="Trap: 808 profondo, charleston veloci, campanella: moderno e d'impatto"),
 'tropical':  dict(bpm=110, key=53, prog=[(0, 'maj'), (7, 'maj'), (9, 'min'), (5, 'maj')], fn=g_tropical,
                   desc="Tropical house: marimba, fischio e cassa morbida: solare e leggero"),
}

# ---------- chitarre e batteria "vere" per pop / rock / metal ----------
def crash(rng):
    t = T(1.4 * SR); return hp(rng.standard_normal(len(t)), 4000) * np.exp(-t*2.5)
def dist_guitar(freqs, L, rng, gain=8.0, mute=False):
    x = sum(karplus(f, L, rng, .95) for f in freqs) / len(freqs)
    if mute: x = x * np.exp(-T(len(x))*18)
    y = np.tanh(hp(x, 90) * gain)                       # distorsione
    y = lp(y, 3800 if not mute else 2600, 4)            # cassa dell'amplificatore
    return y * np.clip((L - T(len(y))) / .03, 0, 1)
def power(r): return [mtof(r), mtof(r + 7), mtof(r + 12)]

def g_pop(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, kick(rng), .85); add(st + i*b + b/2, hat(rng), .14)
        if i in (1, 3): add(st + i*b, clap(rng), .5); add(st + i*b, snare(rng), .25)
    for pos in (0, 1.5, 2.5): add(st + pos*b, sum(piano(mtof(n + 12), b*1.4) for n in ch) / 3, .35)
    add(st, pad(mtof(r - 12), bar, .1), .3)
    for pos in (0, .75, 1.5, 2, 3): add(st + pos*b, lp(signal.sawtooth(2*np.pi*mtof(r - 12)*T(b*.4*SR)), 600)*np.exp(-T(b*.4*SR)*6), .5)
    mel = [4, 7, 9, 7, 4, 2, 4, 0]
    for j in range(8):
        f = mtof(r + 24 + mel[(j + bi*3) % 8]); t = T(b*.45*SR)
        add(st + j*b/2, lp(signal.square(2*np.pi*f*t)*.4 + np.sin(2*np.pi*f*t), 3500) * np.exp(-t*3), .14)
    if bi % 4 == 0: add(st, crash(rng), .2)
def g_rock(add, rng, st, b, bar, ch, r, bi):
    for i in range(4):
        add(st + i*b, kick(rng, 1.1), .9 if i in (0, 2) else .0)
        if i == 2: add(st + i*b + b/2, kick(rng, 1.1), .7)
        if i in (1, 3): add(st + i*b, snare(rng, .3, 200), .75)
        for h in range(2): add(st + i*b + h*b/2, hat(rng, open_=(h == 1 and i == 3)), .14)
    if bi % 2 == 0: add(st, crash(rng), .3)
    rr = r - 12
    for pos, L in ((0, 1.5), (1.5, .5), (2, 1), (3, .5), (3.5, .5)):
        add(st + pos*b, dist_guitar(power(rr if pos < 3 else rr + (5 if bi % 2 else 3)), b*L, rng), .42)
    add(st, lp(signal.sawtooth(2*np.pi*mtof(rr - 12)*T(bar*SR)), 500) * .6, .45)
def g_metal(add, rng, st, b, bar, ch, r, bi):
    for j in range(16):  # doppia cassa
        add(st + j*b/4, kick(rng, 1.4, .18), .75)
    for i in range(4):
        if i in (1, 3): add(st + i*b, snare(rng, .3, 210), .8)
        add(st + i*b, hp(rng.standard_normal(int(.12*SR)), 5000)*np.exp(-T(.12*SR)*20), .2)
    if bi % 2 == 0: add(st, crash(rng), .35)
    rr = r - 17
    riff = [(0, 0, 1), (.5, 0, 1), (1, 0, 1), (1.5, 1, 0), (2, 0, 1), (2.5, 0, 1), (3, 3, 0), (3.5, 5, 0)]
    for pos, off, mute in riff:
        add(st + pos*b, dist_guitar(power(rr + off), b*(.45 if mute else .5), rng, 14, bool(mute)), .45)
    add(st, lp(signal.sawtooth(2*np.pi*mtof(rr - 12)*T(bar*SR)), 400) * .5, .4)
GENRES.update({
 'pop':   dict(bpm=118, key=52, prog=[(0, 'maj'), (7, 'maj'), (9, 'min'), (5, 'maj')], fn=g_pop,
              desc="Pop radiofonico: pianoforte, synth lead orecchiabile, battimani: positivo e da cantare"),
 'rock':  dict(bpm=124, key=52, prog=[(0, 'maj'), (5, 'maj'), (7, 'maj'), (5, 'maj')], fn=g_rock,
              desc="Rock: chitarre elettriche distorte (power chord), basso, batteria con piatti: grinta e sicurezza"),
 'metal': dict(bpm=150, key=52, prog=[(0, 'min'), (0, 'min'), (1, 'maj'), (3, 'maj')], fn=g_metal,
              desc="Metal: riff stoppati, doppia cassa, chitarre molto distorte: massima energia, d'impatto"),
})

# ---------- COLONNA SONORA (Enea 29/11): ogni genere con suono cinematografico ----------
def boom(rng, L=2.2):
    t = T(L * SR); sub = np.sin(2*np.pi*np.cumsum(70*np.exp(-t*3)+28)/SR) * np.exp(-t*1.6)
    body = lp(rng.standard_normal(len(t)), 300) * np.exp(-t*5)
    return np.tanh((sub + body*.8) * 1.6)
def braam(f, L):
    t = T(L * SR); x = sum(signal.sawtooth(2*np.pi*f*m*(1+d)*t) for m in (.5, 1, 1.5) for d in (-.004, .004)) / 6
    return np.tanh(lp(x, 900) * 2.5) * np.minimum(1, t/.05) * np.exp(-t*.9)
def shimmer(rng, L):
    t = T(L * SR); return hp(rng.standard_normal(len(t)), 6000) * np.minimum(1, t/L) ** 3
def reverb_ir(rng, sec=2.8):
    t = T(sec * SR); ir = rng.standard_normal(len(t)) * np.exp(-t * 6.9 / sec); ir = lp(ir, 6000); ir[0] = 1.0
    return ir / np.sqrt(np.sum(ir**2))
def render(genre, seconds, seed=0, key=0, drop_at=.45, cinematic=True):
    chords = []; dry = render_dry(genre, seconds, seed, key, drop_at, chords)
    if not cinematic: return dry
    rng = np.random.default_rng(seed + 7); N = len(dry); bed = np.zeros(N); hits = np.zeros(N)
    def put(buf, t0, sig, g=1.0):
        s0 = int(t0 * SR)
        if 0 <= s0 < N: e = min(N, s0 + len(sig)); buf[s0:e] += g * sig[:e - s0]
    for i, (st, bar, chord, root) in enumerate(chords):  # archi d'orchestra e ottoni bassi che seguono gli accordi
        for n in chord: put(bed, st, strings(mtof(n), bar + .3, .6), .16); put(bed, st, strings(mtof(n + 12), bar + .3, .8), .08)
        put(bed, st, strings(mtof(root - 12), bar + .3, .5), .22)
        if i % 4 == 0: put(hits, st, boom(rng), .9); put(hits, st, braam(mtof(root - 12), 2.0), .35)
    put(hits, drop_at, boom(rng, 2.6), 1.0)                       # colpo da trailer sul gancio
    put(hits, max(0, drop_at - .45), shimmer(rng, .45), .25)
    if N > 3 * SR: put(hits, N / SR - 3.4, shimmer(rng, 1.2) + hp_rise_(rng, 1.2), .35)   # salita prima della CTA
    mix = dry * .62 + bed * .9 + hits * .55
    ir = reverb_ir(rng); wetL = signal.fftconvolve(mix, ir)[:N]; ir2 = reverb_ir(np.random.default_rng(seed + 99)); wetR = signal.fftconvolve(mix, ir2)[:N]
    d = int(.012 * SR); L_ = mix + wetL * .45; R_ = np.concatenate([np.zeros(d), mix[:-d]]) * .15 + mix * .85 + wetR * .45
    out = np.stack([L_, R_], 1); out = lp(out.T, 16000).T
    return out / (np.max(np.abs(out)) + 1e-9)
def hp_rise_(rng, L):
    n = int(L * SR); r = rng.standard_normal(n) * np.linspace(0, 1, n) ** 2; return hp(r, 2500)
