# Garage dei Sorrisi ep.4 – "Gomme quasi nuove?" (codice DOT) – NUOVA FORMULA + fantasmino "la Fregatura"
import sys, math, subprocess, pathlib, hashlib, importlib.util, time, http.server, threading, functools
import numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright
T = pathlib.Path(__file__).parent
s_ = importlib.util.spec_from_file_location('cg', T / 'cartoon_garage.py'); CG = importlib.util.module_from_spec(s_); s_.loader.exec_module(CG)
ease, eout, back, env_at, W, H, FPS, SR = CG.ease, CG.eout, CG.back, CG.env_at, CG.W, CG.H, CG.FPS, CG.SR
CG.VD = pathlib.Path('/home/claude/smilefix-media/w53v/voice')
CG.PITCH['ghost'] = (1.62, 1.1)
OUT = pathlib.Path('/home/claude/smilefix-media/w53v/garage_ep04_3d.mp4')
INK = '#1B2A3A'
LINES = [
    ('auto', 'e4_p1.wav', "Gomme invernali quasi nuove! Ma… chi sta ridendo nella mia ruota?!"),
    ('ghost', 'e4_p2.wav', "Ih ih ih! Sembro nuova… ma ho già otto inverni sulle spalle!"),
    ('furgone', 'e4_p3.wav', "Leggi il codice DOT sul fianco: le ultime 4 cifre sono settimana e anno!"),
    ('moto', 'e4_p4.wav', "03-18… gomma del 2018! Fregatura scoperta!"),
    ('ghost', 'e4_p5.wav', "Uffa! Sempre questi controlli!"),
]
TITLE = 'Ep. 4 · Gomme quasi nuove?'
TIP = 'Ultime 4 cifre del DOT = settimana e anno di produzione'
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')

def timeline(V):
    t = .35; segs = []
    gaps = [.25, .35, .3, .2, .3]
    for k, (who, f, txt) in enumerate(LINES):
        L = len(V[k]) / SR; segs.append((who, t, L, txt)); t += L + gaps[k]
    end0 = t; endL = len(V[5]) / SR + 1.9
    return {'segs': segs, 'end': (end0, endL)}, end0 + endL

def lerp(a, b, k): return a + (b - a) * k

def state(t, tl, V):
    segs = tl['segs']; end0, endL = tl['end']
    S0, S1, S2, S3, S4 = [s[1] for s in segs]; E = [s[1] + s[2] for s in segs]
    blink = lambda ph: 0.05 if (t + ph) % 3.1 < .12 else 1.0
    def talking():
        for k, (w, st, L, _) in enumerate(segs):
            if st <= t <= st + L: return k, w
        return None, None
    a = dict(X=0, Z=0, dy=0, eye=blink(0), mood='wow', mouth=0, aL=150, aR=40, wheel=0, yaw=.3, look=(1, 0), vis=True)
    f = dict(X=lerp(9, 3.3, eout((t - (S2 - 1.1)) / 1.0)), Z=-.4, dy=0, eye=blink(1.3), mood='smile', mouth=0, aL=140, aR=40, wheel=0, yaw=-.45, look=(-1, 0), vis=t > S2 - 1.2)
    km = eout((t - (S3 - .9)) / .7)
    m = dict(X=lerp(-8, -2.1, km), Z=.2, dy=0, eye=blink(.7), mood='smile', mouth=0, aL=140, aR=40, wheel=km * 2200, yaw=.45, look=(1, 0), vis=t > S3 - 1.0, rot=6 * (1 - km) if km < 1 else 0)
    # fantasmino: dentro la gomma (X 1.9) → spunta → scappa
    pk = back(min(1, max(0, (t - S1 + .15) / .5)))
    gs = .3 * ease((t - .5) / .4) + .55 * pk
    g = dict(X=1.85 - .5 * pk, Z=1.45, dy=0, eye=blink(2.1), mood='smug', mouth=0, aL=160, aR=20, wheel=0, yaw=-.25, look=(-1, 0), vis=t > .5, S=max(.01, gs), sx=1, sy=1)
    g['dy'] = (1.0 - .95 * gs) + 1.0 * pk + .08 * math.sin(t * 3.2)
    if S2 + .6 <= t < S4 - .1:
        q = ease((t - S2 - .6) / .5); g['X'] = lerp(g['X'], .55, q); g['dy'] = lerp(g['dy'], 1.75, q); g['Z'] = lerp(1.45, .9, q)
    if t >= S3: g['mood'] = 'worried'; g['eye'] = 1.2; g['look'] = (-1, 0)
    if t >= S4 - .1:
        fl = ease((t - S4 + .1) / (E[4] - S4 + .6)); g['X'] = 1.35 + 7 * fl; g['dy'] = 1.15 + 3.2 * fl + .3 * math.sin(t * 9); g['yaw'] = .6
    g['rot'] = 8 * math.sin(t * 4)
    tire = dict(x=1.85, y=.86, z=1.15, ry=-.35, rz=.08 * math.sin(t * 2), s=.75, vis=True)
    if S2 + .8 <= t < S3 + .4:  # gomma ruota verso la camera per leggere il DOT
        q = ease((t - S2 - .8) / .6); tire['ry'] = lerp(-.35, 0, q)
    k_, w_ = talking()
    for c, who in ((a, 'auto'), (f, 'furgone'), (m, 'moto'), (g, 'ghost')):
        if w_ == who:
            amp = env_at(V[k_], segs[k_][1], t); c['mouth'] = amp
            c['dy'] = c['dy'] + .07 * abs(math.sin(t * 9)); c['aR'] = 30 - 50 * abs(math.sin(t * 4)); c['aL'] = 150 + 30 * abs(math.sin(t * 3))
            c['sx'] = 1 + .03 * math.sin(t * 18); c['sy'] = 1 - .03 * math.sin(t * 18)
    if t > E[0]: a['mood'] = 'worried'
    if t > S3: a['mood'] = 'smile'; f['mood'] = 'smug'
    if S1 <= t <= E[1]: a['mood'] = 'worried'; a['eye'] = 1.2
    # ---------- camera (strette)
    shots = [  # (t_inizio, x, y, z, tx, ty)
        (0, .8, 1.7, 8.6, .8, 1.3),              # gancio: Specchietta grande + gomma che ride
        (S1 - .2, 1.5, 1.6, 6.4, 1.6, 1.5),      # fantasmino
        (S2 - .3, 2.4, 2.0, 9.4, 2.4, 1.5),      # Cofanone
        (S2 + 1.0, 1.85, .95, 4.6, 1.85, .86),   # zoom sul DOT
        (S3 - .7, -.7, 2.0, 10.0, -.7, 1.4),     # Sgommina arriva
        (S4 - .2, 2.2, 2.8, 12.5, 2.6, 2.4),     # fuga
        (end0, 0, 2.4, 15.0, 0, 1.8),            # finale tutti
        (end0 + endL - .55, .8, 1.7, 8.6, .8, 1.3),  # ritorno all'inizio (loop)
    ]
    cur = shots[0]; prev = shots[0]
    for i, sh in enumerate(shots):
        if t >= sh[0]: prev = shots[i - 1] if i else sh; cur = sh
    q = ease((t - cur[0]) / .45)
    cx, cy, cz, tx, ty = [lerp(p, c, q) for p, c in zip(prev[1:], cur[1:])]
    cx += .08 * math.sin(t * .9); cy += .05 * math.sin(t * 1.3)
    st = {'t': t, 'c': {'auto': a, 'furgone': f, 'moto': m, 'ghost': g}, 'tire': tire, 'cam': {'x': cx, 'y': cy, 'z': cz, 'tx': tx, 'ty': ty},
          'tags': False, 'puffs': [{'x': m['X'] - 1.2, 'k': (t - (S3 - .25)) / .8}, {'x': f['X'] + 1.3, 'k': (t - (S2 - .2)) / .8}, {'x': 1.95, 'k': (t - (S1 - .1)) / .7}],
          'sweat': S3 <= t < end0, 'bang': S0 + 1.6 <= t <= S0 + 2.4, 'bubbles': [], 'html': ''}
    if t >= end0: st['bang'] = False
    h = ''
    # domanda grande in alto (primi 3 s) poi titolo piccolo nell'angolo
    if t < 3.3:
        qq = back(min(1, t / .35))
        h += (f'<div style="position:absolute;left:60px;top:120px;width:960px;text-align:center;transform:scale({qq}) rotate(-2deg)">'
              f'<span style="display:inline-block;background:#FFE04D;border:8px solid {INK};border-radius:30px;padding:18px 40px;font:900 92px Inter;color:{INK};box-shadow:10px 10px 0 {INK}">Ti è mai successo? 🤔</span></div>')
    elif t < end0:
        h += (f'<div style="position:absolute;left:40px;top:70px;background:{INK};color:#FFE04D;border-radius:18px;padding:10px 22px;font:900 34px Inter">'
              f'🔧 Il Garage dei Sorrisi · {TITLE}</div>')
    # suggerimento durante Cofanone / Sgommina
    if S2 + 1.0 <= t < S4:
        qq = back(min(1, (t - S2 - 1.0) / .4))
        h += (f'<div style="position:absolute;left:70px;top:170px;width:940px;box-sizing:border-box;transform:scale({qq});background:#FFE04D;border:7px solid {INK};border-radius:30px;'
              f'padding:22px 30px;font:900 50px/1.18 Inter;color:{INK};box-shadow:10px 10px 0 {INK};text-align:center">💡 {TIP}</div>')
    # sottotitoli grandi parola per parola
    if k_ is not None:
        who, s1, L, txt = segs[k_]; words = txt.split(); n = len(words)
        kq = (t - s1) / max(.3, L * .92); upto = min(n, int(kq * n) + 1)
        col = {'auto': '#FFB31A', 'furgone': '#52B3E0', 'moto': '#FF6B57', 'ghost': '#E9F3FF'}[who]
        parts = []
        for i, wd in enumerate(words[:upto]):
            big = i == upto - 1
            parts.append(f'<span style="display:inline-block;margin:0 16px;transform:scale({1.12 if big else 1});color:{"#FFE04D" if big else "#fff"}">{esc(wd)}</span>')
        name = {'auto': 'Specchietta', 'furgone': 'Cofanone', 'moto': 'Sgommina', 'ghost': 'la Fregatura 👻'}[who]
        h += (f'<div style="position:absolute;left:40px;top:1330px;width:1000px;text-align:center">'
              f'<div style="display:inline-block;background:{col};border:5px solid {INK};border-radius:22px;padding:4px 22px;font:900 36px Inter;color:{INK};margin-bottom:12px">{name}</div>'
              f'<div style="font:900 74px/1.18 Inter;-webkit-text-stroke:3px {INK};paint-order:stroke fill;text-shadow:0 6px 0 {INK}">{"".join(parts)}</div></div>')
    if t >= end0:
        e = t - end0; st['tags'] = False; st['puffs'] = []
        for j, (kind, x) in enumerate((('moto', -2.35), ('auto', 0.0), ('furgone', 2.45))):
            c = st['c'][kind]; jp = abs(math.sin(e * 6 + j)) * .7
            c.update({'X': x, 'Z': 0, 'dy': jp, 'sy': 1 + .08 * math.sin(e * 12 + j), 'sx': 1, 'rot': 0, 'eye': 1, 'mood': 'smile',
                      'mouth': (env_at(V[5], end0 + .3, t) if kind == 'auto' else .15), 'aL': 200, 'aR': -20, 'wheel': e * 300, 'vis': True, 'yaw': .25 * math.sin(e * 3 + j), 'look': (0, 0)})
        g['vis'] = False; st['tire']['vis'] = False
        if t >= end0 + endL - .55:  # loop: torna la scena iniziale
            for kind in ('moto', 'furgone'): st['c'][kind]['vis'] = False
            a.update(X=0, Z=0, dy=0, mood='wow', yaw=.3, look=(1, 0), mouth=0); st['tire']['vis'] = True; g.update(vis=True, X=1.85, S=.3, dy=.72, mood='smug')
        else:
            qq = back(e / .5); flash = max(0, 1 - e / .3)
            h += (f'<div style="position:absolute;inset:0;background:#fff;opacity:{flash}"></div>'
                  f'<div style="position:absolute;left:60px;top:240px;width:960px;padding:36px 0 46px;border-radius:44px;background:rgba(255,246,220,.95);border:8px solid {INK};text-align:center;transform:scale({qq})">'
                  f'<div style="font:900 90px Inter;color:{INK}">Prima di comprare,</div><div style="display:inline-block;margin-top:14px;padding:4px 36px;border-radius:20px;background:#FFE04D;font:900 104px Inter;color:{INK}">controlla 🔎</div></div>'
                  f'<div style="position:absolute;left:90px;top:1560px;width:900px;padding:22px 0;border-radius:36px;background:rgba(255,246,220,.95);border:6px solid {INK};text-align:center;opacity:{ease(e/.5)}">'
                  f'<div style="font:900 62px Inter;color:{INK}">smilefixbroker.com</div><div style="font:800 36px Inter;color:{INK};margin-top:6px">E tu, hai mai letto il DOT delle tue gomme? 👇</div></div>')
    st['html'] = h
    return st

def build_audio(V, tl, total):
    N = int(total * SR); segs = tl['segs']; SFX = CG.SFX; end0 = tl['end'][0]
    mu = CG.MG.render('tropical', total + .05, seed=int(hashlib.sha256(b'garage_ep04_gomme').hexdigest(), 16) % 2**31, key=2, drop_at=.35)[:N]
    if len(mu) < N: mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))
    mu = mu / (np.max(np.abs(mu)) + 1e-9) * .36
    voc = [(s[1], V[k]) for k, s in enumerate(segs)] + [(end0 + .3, V[5])]
    env = np.ones(N)
    for s1, x in voc: o = int(s1 * SR); env[max(0, o - 5000):min(N, o + len(x) + 7000)] = .3
    env = np.convolve(env, np.ones(2205) / 2205, 'same'); mu *= env[:, None]
    def add(s1, x, g):
        o = int(s1 * SR); e = min(N, o + len(x));
        if e > o: mu[o:e] += (x[:e - o] * g)[:, None] if x.ndim == 1 else x[:e - o] * g
    for s1, x in voc: add(s1, x, .95)
    S0, S1, S2, S3, S4 = [s[1] for s in segs]
    add(.05, SFX['boing'](), .3); add(S0 + 1.6, SFX['pop'](), .3); add(S1 - .15, SFX['boing'](), .4)
    add(S2 - 1.1, SFX['whoosh'](), .22); add(S2 + 1.0, SFX['ding'](), .22); add(S3 - .9, SFX['whoosh'](), .3); add(S3 - .3, SFX['skid'](), .28)
    add(S4 - .1, SFX['whoosh'](), .35); add(end0, SFX['ding'](), .25)
    J = CG.jingle(); add(N - len(J) - int(.65 * SR), J, .55)
    mu[:int(.03 * SR)] *= np.linspace(0, 1, int(.03 * SR))[:, None]
    mu /= max(1, np.max(np.abs(mu)) / .95)
    wav = OUT.with_suffix('.wav'); sf.write(wav, mu, SR); return wav

def main():
    V = [CG.cartoon_voice(fl, w) for w, fl, _ in LINES] + [CG.cartoon_voice('end.wav', 'auto')]
    tl, total = timeline(V); print('durata', round(total, 1))
    only = [float(x) for x in sys.argv[1:]]
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8766), functools.partial(http.server.SimpleHTTPRequestHandler, directory='/home/claude/three3d'))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    wav = None if only else build_audio(V, tl, total)
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = b.new_page(viewport={'width': W, 'height': H}); pg.on('pageerror', lambda e: print('PE', e))
        pg.goto('http://127.0.0.1:8766/scene4.html'); pg.wait_for_function('window.ready === true', timeout=60000); pg.wait_for_timeout(500)
        if only:
            for x in only:
                pg.evaluate('s => setState(s)', state(x, tl, V)); open(f'/tmp/c4_{x:.1f}.jpg', 'wb').write(pg.screenshot(type='jpeg', quality=85))
        else:
            ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-', '-i', str(wav),
                                   '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '160k', '-shortest',
                                   '-movflags', '+faststart', str(OUT)], stdin=subprocess.PIPE)
            t0 = time.time(); n = int(total * FPS)
            for fi in range(n):
                pg.evaluate('s => setState(s)', state(fi / FPS, tl, V)); ff.stdin.write(pg.screenshot(type='jpeg', quality=88))
                if fi % 120 == 0: print(fi, n, f'{time.time()-t0:.0f}s', flush=True)
            ff.stdin.close(); ff.wait(); wav.unlink()
        b.close()
    srv.shutdown(); print(OUT, f'{total:.1f}s')

if __name__ == '__main__':
    main()
