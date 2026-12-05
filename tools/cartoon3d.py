# Cartone 3D "Il Garage dei Sorrisi" – stessa regia/audio di cartoon_garage.py, resa 3D con three.js
import sys, math, subprocess, pathlib, hashlib, importlib.util, json, time, http.server, threading, functools
import numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright
T = pathlib.Path(__file__).parent
s_ = importlib.util.spec_from_file_location('cg', T / 'cartoon_garage.py'); CG = importlib.util.module_from_spec(s_); s_.loader.exec_module(CG)
ease, eout, back, env_at, GROUND, W, H, FPS, SR = CG.ease, CG.eout, CG.back, CG.env_at, CG.GROUND, CG.W, CG.H, CG.FPS, CG.SR
OUT = pathlib.Path('/home/claude/smilefix-media/w50v/garage_ep01_3d.mp4')
INK = '#1B2A3A'
X3 = lambda x: (x - 480) * 0.00923 - 0.4
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')

def state(t, tl, V):
    segs = tl['segs']
    blink = lambda ph: 0.05 if (t + ph) % 3.1 < .12 else 1.0
    def talking(who):
        for k, (w, st, L, _) in enumerate(segs):
            if w == who and st <= t <= st + L: return k
    a = {'x': -400, 'y': GROUND, 'eye': blink(0), 'mood': 'smile', 'aL': 140, 'aR': 40, 'wheel': 0}
    f = {'x': 1500, 'y': GROUND, 'eye': blink(1.3), 'mood': 'smile', 'aL': 140, 'aR': 40, 'wheel': 0}
    m = {'x': -500, 'y': GROUND, 'eye': blink(.7), 'mood': 'smile', 'aL': 140, 'aR': 40, 'wheel': 0}
    s0, d0 = tl['auto_in']; k = (t - s0) / d0
    a['x'] = -400 + 880 * eout(k); a['wheel'] = eout(k) * 1500
    if 0 < k < 1: a['rot'] = -3 * math.sin(k * 20) * (1 - k)
    if 1 <= k < 1.4: q = math.sin((k - 1) / .4 * math.pi); a['sx'], a['sy'] = 1 + .12 * q, 1 - .12 * q
    f_in = segs[1][1] - 1.5; kf = (t - f_in) / 1.4
    f['x'] = 1500 - 630 * eout(kf); f['wheel'] = -eout(kf) * 1300
    m_in = segs[3][1] - 1.4; km = (t - m_in) / 1.0
    m['x'] = -500 + 635 * eout(km); m['wheel'] = eout(km) * 2200
    if 0 < km < 1: m['rot'] = 6 * (1 - km)
    if segs[1][1] <= t < segs[2][1] + segs[2][2] + .5:
        a['mood'] = 'wow' if t < segs[2][1] else 'worried'; a['eye'] = 1.15 if t < segs[2][1] else a['eye']; a['look'] = (1, 0)
        if t < segs[1][1] + .6:
            q = (t - segs[1][1]) / .6; a['y'] = GROUND - 90 * math.sin(q * math.pi); a['sy'] = 1 + .15 * math.sin(q * math.pi)
    if t >= segs[3][1] - .2: a['mood'] = 'worried'; a['look'] = (-1, 0)
    if segs[2][1] <= t < segs[2][1] + segs[2][2] + .4: f['mood'] = 'smug'; f['mouth'] = .25 + .25 * abs(math.sin(t * 14)); f['look'] = (-1, 0)
    if t >= segs[3][1]: f['mood'] = 'smug'; f['look'] = (-1, 0)
    if t < segs[1][1] - 1.6 and k > 1.3: a['look'] = (math.sin(t * 1.3), 0)
    for c, who, ph in ((a, 'auto', 0), (f, 'furgone', 1.7), (m, 'moto', 3.1)):
        kk = talking(who)
        if kk is not None:
            amp = env_at(V[kk], segs[kk][1], t)
            c['mouth'] = amp; c['y'] = c.get('y', GROUND) - 10 * abs(math.sin(t * 9)); c['aR'] = 30 - 50 * abs(math.sin(t * 4)); c['aL'] = 150 + 30 * abs(math.sin(t * 3))
            c['sx'] = 1 + .03 * math.sin(t * 18); c['sy'] = 1 - .03 * math.sin(t * 18)
            if who == 'moto': c['aR'] = -25; c['aL'] = 160
        else:
            c['y'] = c.get('y', GROUND) - 4 * abs(math.sin(t * 2.2 + ph))
    tip0_, tipd_ = tl['tip']; end0_ = tl['end'][0]
    if tip0_ + .5 <= t < end0_:
        amp = env_at(V[4], tip0_ + .5, t)
        f['mouth'] = amp; f['mood'] = 'smile'; f['look'] = (0, 0)
        if amp > .02: f['y'] = GROUND - 10 * abs(math.sin(t * 9)); f['aR'] = 30 - 50 * abs(math.sin(t * 4)); f['aL'] = 150 + 30 * abs(math.sin(t * 3))
        a['look'] = (1, 0); m['look'] = (1, 0); a['mood'] = 'smile'; m['mood'] = 'smile'
    # yaw: chi guarda chi
    for c in (a, f, m):
        c['yaw'] = .35 * c.get('look', (0, 0))[0]
    f['yaw'] = f.get('yaw', 0) - .12; m['yaw'] = m.get('yaw', 0) + .15
    # camera
    zoom, cxp = 0.0, 0.0
    for (w, st, L, _) in segs:
        if st - .3 <= t <= st + L + .3:
            tx = {'auto': a['x'], 'furgone': f['x'], 'moto': m['x']}[w]
            z = ease((t - st + .3) / .5) * (1 - ease((t - st - L) / .4)); zoom = z; cxp = X3(tx) * .55 * z
    tip0z = tl['tip'][0]; endz = tl['end'][0]
    if tip0z + .2 <= t < endz:
        z = ease((t - tip0z - .2) / .6) * (1 - ease((t - endz + .4) / .4)); zoom = .6 * z; cxp = X3(f['x']) * .6 * z
    d = 25.5 / (1 + .5 * zoom)
    orbit = (1 - ease(t / 3.4)) * -0.55
    camx = cxp + math.sin(orbit) * d + .4 * math.sin(t * .35)
    cam = {'x': camx, 'y': 5.2 - 1.2 * zoom + (1 - ease(t / 3.4)) * 4, 'z': math.cos(orbit) * d, 'tx': cxp, 'ty': 3.1 - 1.0 * zoom}
    tip0, tipd = tl['tip']; end0, endd = tl['end']
    vis = {'auto': True, 'furgone': -600 < f['x'] < 1700, 'moto': -600 < m['x'] < 1700}
    def C3(c, kind):
        return {'X': X3(c['x']), 'dy': (GROUND - c['y']) / 150, 'rot': c.get('rot', 0), 'sx': c.get('sx', 1), 'sy': c.get('sy', 1), 'wheel': c['wheel'],
                'eye': c['eye'], 'mood': c['mood'], 'look': c.get('look', (0, 0)), 'mouth': c.get('mouth', 0), 'aL': c['aL'], 'aR': c['aR'],
                'yaw': c['yaw'], 'vis': vis[kind]}
    st = {'t': t, 'c': {'auto': C3(a, 'auto'), 'furgone': C3(f, 'furgone'), 'moto': C3(m, 'moto')}, 'cam': cam, 'tags': True,
          'puffs': [{'x': X3(a['x']) - 1.7, 'k': (t - (s0 + d0 - .1)) / .8}, {'x': X3(f['x']) + 1.4, 'k': (t - (f_in + 1.3)) / .8}, {'x': X3(m['x']) - 1.2, 'k': (t - (m_in + .9)) / .8}],
          'sweat': segs[2][1] - .2 <= t <= tip0, 'bang': segs[1][1] <= t <= segs[1][1] + .8, 'bubbles': [], 'html': ''}
    for (w, s1, L, txt) in segs:
        if s1 - .1 <= t <= s1 + L + .6:
            kq = (t - s1 + .1) / max(.5, L * .9); ch = list(txt)
            st['bubbles'].append({'who': w, 'txt': esc(''.join(ch[:int(len(ch) * min(1, kq))])), 's': back(min(1, kq * 4))})
    h = ''
    if t < 3.2:
        q = back(t / .7); fade = 1 - ease((t - 2.6) / .6)
        stars = ''.join(f'<div style="position:absolute;left:{540 + 90*math.cos(t*5+j*2.1) - 25}px;top:{470 + 30*math.sin(t*5+j*2.1)}px;font-size:46px">⭐</div>' for j in range(3))
        h += (f'<div style="position:absolute;inset:0;opacity:{fade}">'
              f'<div style="position:absolute;left:110px;top:550px;width:860px;height:300px;border-radius:40px;background:{INK};transform:scale({q}) rotate({-4 + 4*ease(t/1.2)}deg);text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.25)">'
              f'<div style="font:900 72px Inter;color:#FFE04D;margin-top:40px">IL GARAGE</div><div style="font:900 100px Inter;color:#fff;line-height:1.1">dei Sorrisi</div></div>'
              f'<div style="position:absolute;top:880px;width:100%;text-align:center;font:900 50px Inter;color:#E2483A;opacity:{ease((t-.6)/.5)};text-shadow:0 3px 0 #fff">💥 Gag da garage</div>'
              f'<div style="position:absolute;top:950px;width:100%;text-align:center;font:900 60px Inter;color:{INK};opacity:{ease((t-.8)/.5)};text-shadow:0 3px 0 #fff">{CG.EP_TITLE}</div>{stars}</div>')
    if tip0 <= t < end0:
        q = back((t - tip0) / .6); ty = (t - tip0 - .5) / (tipd - 1.6); ch = list(CG.TIP)
        shown = ''.join(ch[:int(len(ch) * max(0, min(1, ty)))])
        h += (f'<div style="position:absolute;left:70px;top:330px;width:940px;transform:scale({q});transform-origin:50% 50%;box-sizing:border-box;background:#FFE04D;border:8px solid {INK};border-radius:36px;'
              f'padding:34px 40px;font:800 54px/1.2 Inter;color:{INK};box-shadow:12px 12px 0 {INK}">💡 {esc(shown)}&#8203;</div>')
    if t >= end0:
        e = t - end0; st['tags'] = False; st['puffs'] = []; st['sweat'] = False
        for j, (kind, x) in enumerate((('moto', -2.9), ('auto', 0.0), ('furgone', 2.9))):
            c = st['c'][kind]; jp = abs(math.sin(e * 6 + j)) * .7
            c.update({'X': x, 'dy': jp, 'sy': 1 + .08 * math.sin(e * 12 + j), 'sx': 1, 'rot': 0, 'eye': 1, 'mood': 'smile', 'mouth': (env_at(V[5], end0 + .4, t) if kind == 'auto' else .15), 'aL': 200, 'aR': -20,
                      'wheel': e * 300, 'vis': True, 'yaw': .25 * math.sin(e * 3 + j), 'look': (0, 0)})
        st['cam'] = {'x': 0, 'y': 4.2, 'z': 22.5, 'tx': 0, 'ty': 4.2}
        q = back(e / .6); flash = max(0, 1 - e / .35)
        h += (f'<div style="position:absolute;inset:0;background:#fff;opacity:{flash}"></div>'
              f'<div style="position:absolute;left:60px;top:250px;width:960px;padding:40px 0 50px;border-radius:44px;background:rgba(255,246,220,.94);border:8px solid {INK};text-align:center;transform:scale({q})">'
              f'<div style="font:900 92px Inter;color:{INK}">Prima di comprare,</div><div style="display:inline-block;margin-top:14px;padding:4px 36px;border-radius:20px;background:#FFE04D;font:900 104px Inter;color:{INK}">controlla 🔎</div></div>'
              f'<div style="position:absolute;left:90px;top:1580px;width:900px;padding:26px 0;border-radius:36px;background:rgba(255,246,220,.94);border:6px solid {INK};text-align:center;opacity:{ease(e/.6)}">'
              f'<div style="font:900 66px Inter;color:{INK}">smilefixbroker.com</div><div style="font:800 38px Inter;color:{INK};margin-top:6px">Il Garage dei Sorrisi · una gag nuova ogni martedì 😄</div></div>')
    st['html'] = h
    return st

def build_audio(V, tl, total):
    N = int(total * SR); segs = tl['segs']; SFX = CG.SFX
    mu = CG.MG.render('funk', total + .05, seed=int(hashlib.sha256(b'cartone1').hexdigest(), 16) % 2**31, key=0, drop_at=.4)[:N]
    if len(mu) < N: mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))
    mu = mu / (np.max(np.abs(mu)) + 1e-9) * .38
    voc = [(segs[k][1], V[k]) for k in range(4)] + [(tl['tip'][0] + .5, V[4]), (tl['end'][0] + .4, V[5])]
    env = np.ones(N)
    for s1, x in voc: o = int(s1 * SR); env[max(0, o - 6000):min(N, o + len(x) + 9000)] = .28
    env = np.convolve(env, np.ones(2205) / 2205, 'same'); mu *= env[:, None]
    def add(s1, x, g):
        o = int(s1 * SR); e = min(N, o + len(x)); mu[o:e] += (x[:e - o] * g)[:, None] if x.ndim == 1 else x[:e - o] * g
    for s1, x in voc: add(s1, x, .95)
    s0, d0 = tl['auto_in']
    add(.2, SFX['ding'](), .3); add(s0 + .1, SFX['whoosh'](), .25); add(s0 + d0 - .15, SFX['skid'](), .25); add(s0 + d0 + .1, SFX['horn'](), .22)
    add(segs[1][1] - 1.5, SFX['whoosh'](), .22); add(segs[1][1] - .2, SFX['skid'](), .2); add(segs[1][1] + .05, SFX['boing'](), .35)
    add(segs[3][1] - 1.4, SFX['whoosh'](), .3); add(segs[3][1] - .45, SFX['skid'](), .3)
    for k in range(4): add(segs[k][1] - .05, SFX['pop'](), .25)
    add(tl['tip'][0], SFX['ding'](), .25)
    J = CG.jingle(); add(N - len(J) - int(.25 * SR), J, .55)
    mu[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; mu[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
    mu /= max(1, np.max(np.abs(mu)) / .95)
    wav = OUT.with_suffix('.wav'); sf.write(wav, mu, SR); return wav

def main():
    V = [CG.cartoon_voice(f, w) for w, f, _ in CG.LINES] + [CG.cartoon_voice(CG.TIP_WAV, 'furgone'), CG.cartoon_voice('end.wav', 'auto')]
    tl, total = CG.build_timeline(V)
    only = [float(x) for x in sys.argv[1:]]
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8765), functools.partial(http.server.SimpleHTTPRequestHandler, directory='/home/claude/three3d'))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    wav = None if only else build_audio(V, tl, total)
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = b.new_page(viewport={'width': W, 'height': H}); pg.on('pageerror', lambda e: print('PE', e))
        pg.goto('http://127.0.0.1:8765/scene.html'); pg.wait_for_function('window.ready === true', timeout=60000); pg.wait_for_timeout(500)
        if only:
            for x in only:
                pg.evaluate('s => setState(s)', state(x, tl, V)); open(f'/tmp/c3_{x:.1f}.jpg', 'wb').write(pg.screenshot(type='jpeg', quality=88))
        else:
            ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-', '-i', str(wav),
                                   '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '160k', '-shortest',
                                   '-movflags', '+faststart', str(OUT)], stdin=subprocess.PIPE)
            t0 = time.time(); n = int(total * FPS)
            for fi in range(n):
                pg.evaluate('s => setState(s)', state(fi / FPS, tl, V)); ff.stdin.write(pg.screenshot(type='jpeg', quality=90))
                if fi % 100 == 0: print(fi, n, f'{time.time()-t0:.0f}s', flush=True)
            ff.stdin.close(); ff.wait(); wav.unlink()
        b.close()
    srv.shutdown(); print(OUT, f'{total:.1f}s')

if __name__ == '__main__':
    main()
