# Prova "cartone animato" (episodio 1: km scalati) – scena continua, personaggi animati, lip-sync, effetti.
import sys, math, subprocess, pathlib, hashlib, importlib.util
import numpy as np, soundfile as sf
from playwright.sync_api import sync_playwright
T = pathlib.Path(__file__).parent
def load(n):
    s = importlib.util.spec_from_file_location(n, T / f'{n}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
MG = load('music_genres')
VD = pathlib.Path('/home/claude/smilefix-media/w50v/voice')
OUT = pathlib.Path('/home/claude/smilefix-media/w50v/garage_ep01.mp4')
W, H, FPS, SR = 1080, 1920, 24, 44100
INK = '#1B2A3A'
GROUND = 1600
S = 1.3

# ---------------------------------------------------------------- audio voci
PITCH = {'moto': (1.33, 1.06), 'auto': (1.2, 1.03), 'furgone': (0.86, 0.97)}
def cartoon_voice(f, who):
    pt, tp = PITCH[who]; tmp = VD / f'_x_{f}'
    subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-i', str(VD / f), '-af',
                    f'aresample=44100,rubberband=pitch={pt}:tempo={tp}:formant=shifted,highpass=f=90,acompressor=threshold=-18dB:ratio=3,loudnorm=I=-16:TP=-1.5',
                    '-ac', '1', '-ar', str(SR), str(tmp)], check=True)
    x, _ = sf.read(tmp); tmp.unlink(); return x

# ---------------------------------------------------------------- disegno personaggi
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def eout(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3
def back(x): x = max(0., min(1., x)); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def eyes(cx, cy, r, open_, look, mood):
    o = ''
    for sd in (-1, 1):
        x = cx + sd * r * 1.25
        o += f'<ellipse cx="{x}" cy="{cy}" rx="{r*.82}" ry="{r}" fill="#fff" stroke="{INK}" stroke-width="5"/>'
        if open_ > .15:
            py = cy + look[1] * r * .3
            o += (f'<ellipse cx="{x + look[0]*r*.32}" cy="{py}" rx="{r*.42}" ry="{r*.52*open_}" fill="{INK}"/>'
                  f'<circle cx="{x + look[0]*r*.32 + r*.14}" cy="{py - r*.2}" r="{r*.14}" fill="#fff"/>')
        # palpebra
        lid = (1 - open_) * 2 * r
        if lid > 1:
            o += f'<path d="M{x-r*.86} {cy-r} h{r*1.72} v{lid} h{-r*1.72}z" fill="var(--skin)" stroke="{INK}" stroke-width="4"/>'
        # sopracciglia
        if mood == 'worried':
            o += f'<path d="M{x - r*.7} {cy - r*1.35 + sd*-8} L{x + r*.7} {cy - r*1.35 + sd*8}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        elif mood == 'wow':
            o += f'<path d="M{x - r*.7} {cy - r*1.6} q{r*.7} {-r*.5} {r*1.4} 0" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
        elif mood == 'smug':
            o += f'<path d="M{x - r*.7} {cy - r*1.25} L{x + r*.7} {cy - r*1.35}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    return o

def mouth(cx, cy, w, open_, mood):
    if mood == 'worried' and open_ < .25:
        return f'<path d="M{cx-w} {cy+6} q{w/2} {-14} {w} 0 q{w/2} {14} {w} 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    h = 6 + open_ * w * 1.1
    if open_ < .08:
        return f'<path d="M{cx-w} {cy} q{w} {w*.7} {w*2} 0" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return (f'<path d="M{cx-w} {cy} q{w} {h*1.4} {w*2} 0 q{-w} {-h*.25} {-w*2} 0z" fill="#7A1F2B" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="{cy + h*.75}" rx="{w*.5}" ry="{h*.25}" fill="#F27A7A"/>')

def glove(x, y, r=17):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="5"/><path d="M{x-6} {y-4} v8 M{x+2} {y-5} v8" stroke="{INK}" stroke-width="3"/>'

def arm(x0, y0, ang, L=80):
    a = math.radians(ang); x1, y1 = x0 + math.cos(a) * L, y0 + math.sin(a) * L
    mx, my = (x0 + x1) / 2 - math.sin(a) * 14, (y0 + y1) / 2 + math.cos(a) * 14
    return f'<path d="M{x0} {y0} Q{mx} {my} {x1} {y1}" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>' + glove(x1, y1)

def wheel(x, y, r, rot):
    sp = ''.join(f'<line x1="0" y1="0" x2="{r*.55*math.cos(math.radians(rot+k*72))}" y2="{r*.55*math.sin(math.radians(rot+k*72))}" stroke="#8A97A6" stroke-width="5"/>' for k in range(5))
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="#22313F" stroke="{INK}" stroke-width="5"/>'
            f'<circle r="{r*.6}" fill="#C9D3DD"/>{sp}<circle r="{r*.16}" fill="#22313F"/></g>')

def char_svg(kind, st):
    """st: dict x,y,sx,sy,rot,face(open,look,mood,mouth),armsL,armsR,wheel"""
    e = st.get('eye', 1.0); lk = st.get('look', (0, 0)); md = st.get('mood', 'smile'); mo = st.get('mouth', 0)
    aL, aR = st.get('aL', 120), st.get('aR', 60); wr = st.get('wheel', 0); flip = st.get('flip', 1)
    if kind == 'auto':
        skin = '#FFC22E'
        body = (f'<path d="M-150 -60 q0 -70 60 -82 l40 -8 q30 -62 95 -62 q65 0 95 62 l20 6 q60 14 60 84 v16 q0 26 -26 26 h-318 q-26 0 -26 -26z" fill="url(#gY)" stroke="{INK}" stroke-width="7"/>'
                f'<path d="M-40 -152 q24 -48 70 -48 q46 0 70 48z" fill="#BFE6FA" stroke="{INK}" stroke-width="6"/>'
                f'<path d="M-20 -160 q12 -22 30 -26" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
                f'<ellipse cx="-60" cy="-120" rx="60" ry="14" fill="#fff" opacity=".35"/>'
                f'<circle cx="150" cy="-70" r="14" fill="#FFF6C9" stroke="{INK}" stroke-width="5"/>')
        face = eyes(20, -98, 26, e, lk, md) + mouth(20, -58, 26, mo, md)
        arms = arm(-150, -70, aL) + arm(170, -70, aR)
        wh = wheel(-95, -22, 40, wr) + wheel(110, -22, 40, wr)
    elif kind == 'furgone':
        skin = '#4FB0E0'
        body = (f'<rect x="-130" y="-330" width="260" height="290" rx="40" fill="url(#gB)" stroke="{INK}" stroke-width="7"/>'
                f'<rect x="-100" y="-305" width="200" height="70" rx="18" fill="#BFE6FA" stroke="{INK}" stroke-width="6"/>'
                f'<path d="M-80 -292 l30 -0" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
                f'<rect x="-130" y="-120" width="260" height="22" fill="#2F86B3" opacity=".6"/>'
                f'<ellipse cx="-70" cy="-215" rx="40" ry="12" fill="#fff" opacity=".3"/>')
        face = eyes(0, -190, 30, e, lk, md) + mouth(0, -140, 30, mo, md)
        arms = arm(-130, -150, aL, 90) + arm(130, -150, aR, 90)
        wh = wheel(-80, -30, 42, wr) + wheel(80, -30, 42, wr)
    else:  # moto: casco-testa su scooter
        skin = '#fff'
        body = (f'<path d="M-120 -70 q20 -60 90 -60 h60 q40 0 60 -60 l20 0 q-10 70 -40 110 q-20 20 -60 20 h-110z" fill="url(#gR)" stroke="{INK}" stroke-width="7"/>'
                f'<rect x="-30" y="-150" width="60" height="18" rx="8" fill="#22313F"/>'
                f'<path d="M-70 -330 q0 -95 70 -95 q70 0 70 95z" fill="url(#gR)" stroke="{INK}" stroke-width="7"/>'
                f'<rect x="-70" y="-345" width="140" height="26" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                f'<path d="M-62 -319 h124 q0 76 -62 76 q-62 0 -62 -76z" fill="#FFE8DE" stroke="{INK}" stroke-width="6"/>'
                f'<rect x="-8" y="-245" width="16" height="100" fill="{INK}"/>'
                f'<ellipse cx="-30" cy="-395" rx="22" ry="10" fill="#fff" opacity=".5"/>')
        face = eyes(0, -292, 20, e, lk, md) + mouth(0, -262, 18, mo, md)
        arms = arm(-60, -300, aL, 70) + arm(60, -300, aR, 70)
        wh = wheel(-110, -34, 36, wr) + wheel(110, -34, 36, wr)
    sc = st.get('S', S)
    tr = f'translate({st["x"]},{st["y"]}) scale({sc*flip*st.get("sx",1)},{sc*st.get("sy",1)}) rotate({st.get("rot",0)})'
    shadow = f'<ellipse cx="{st["x"]}" cy="{GROUND+8}" rx="{150*st.get("sh",1)*st.get('S', S)}" ry="22" fill="#000" opacity=".18"/>'
    inner = f'<g transform="scale({flip},1)">{face}</g>' if flip == -1 else face
    return shadow + f'<g transform="{tr}" style="--skin:{skin}">{wh}{body}{arms}{inner}</g>'

DEFS = f"""<defs>
<linearGradient id="gY" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD860"/><stop offset="1" stop-color="#F2A00C"/></linearGradient>
<linearGradient id="gB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#78C8F0"/><stop offset="1" stop-color="#2F8EC4"/></linearGradient>
<linearGradient id="gR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8A78"/><stop offset="1" stop-color="#E2483A"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7EC8F2"/><stop offset=".7" stop-color="#CDEEFF"/><stop offset="1" stop-color="#FFF4D6"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#FFF7C2"/><stop offset=".6" stop-color="#FFE066"/><stop offset="1" stop-color="#FFE066" stop-opacity="0"/></radialGradient>
</defs>"""

def cloud(x, y, s):
    return f'<g transform="translate({x},{y}) scale({s})" opacity=".95"><ellipse cx="0" cy="0" rx="90" ry="40" fill="#fff"/><ellipse cx="-55" cy="10" rx="55" ry="32" fill="#fff"/><ellipse cx="60" cy="12" rx="60" ry="30" fill="#fff"/><ellipse cx="10" cy="-28" rx="50" ry="38" fill="#fff"/></g>'

def background(t, cam_x):
    sx = -cam_x
    c = ''.join(cloud((x - t * v) % 1600 - 260 + sx * .1, y, s) for x, y, s, v in [(200, 260, 1.1, 18), (900, 380, .8, 12), (1400, 200, 1.3, 22), (600, 520, .6, 9)])
    hills = (f'<path d="M{-900+sx*.3} 1250 Q{150+sx*.3} 980 {600+sx*.3} 1220 T{1500+sx*.3} 1180 T{2400+sx*.3} 1200 V1700 H{-900+sx*.3}z" fill="#8FD18A"/>'
             f'<path d="M{-900+sx*.5} 1330 Q{300+sx*.5} 1120 {800+sx*.5} 1320 T{1700+sx*.5} 1290 T{2600+sx*.5} 1300 V1700 H{-900+sx*.5}z" fill="#6BBE6A"/>')
    trees = ''.join(f'<g transform="translate({x+sx*.6},{1330})"><rect x="-8" y="-10" width="16" height="60" fill="#8A5A3B"/><circle cx="0" cy="-40" r="46" fill="#4FA35A"/><circle cx="-22" cy="-55" r="14" fill="#7CCB73" opacity=".7"/></g>' for x in (-200, 160, 520, 980, 1340, 1700))
    road = (f'<rect x="-400" y="{GROUND-30}" width="2400" height="430" fill="#5B6470"/>'
            f'<rect x="-400" y="{GROUND-38}" width="2400" height="14" fill="#E9E2CF"/>'
            + ''.join(f'<rect x="{(x + sx) % 2400 - 400}" y="{GROUND+150}" width="120" height="16" rx="8" fill="#F4F1E6"/>' for x in range(0, 2400, 240)))
    sign = (f'<g transform="translate({880+sx*.8},{GROUND-40})"><rect x="-8" y="-260" width="16" height="260" fill="#8A97A6"/>'
            f'<rect x="-120" y="-330" width="240" height="90" rx="14" fill="#2E8B57" stroke="{INK}" stroke-width="6"/>'
            f'<text x="0" y="-275" text-anchor="middle" font-size="40" font-weight="900" fill="#fff" font-family="Inter">AUTO USATE</text></g>')
    sun = f'<circle cx="{860+sx*.05}" cy="300" r="180" fill="url(#sun)"/><circle cx="{860+sx*.05}" cy="300" r="80" fill="#FFE066"/>'
    return f'<rect x="-700" y="-400" width="{W+1400}" height="{H+800}" fill="url(#sky)"/>{sun}{c}{hills}{trees}{sign}{road}'

def bubble(x, y, txt, k, who_x, w=920):
    if k <= 0: return ''
    s = back(min(1, k * 4))
    chars = list(txt); n = int(len(chars) * min(1, k)); shown = ''.join(chars[:n])
    bx = max(40, min(W - w - 40, x - w / 2))
    tx = max(bx + 60, min(bx + w - 60, who_x))
    return (f'<g transform="translate({tx},{y+170}) scale({s}) translate({-tx},{-(y+170)})">'
            f'<foreignObject x="{bx}" y="{y}" width="{w}" height="230"><div xmlns="http://www.w3.org/1999/xhtml" style="background:#fff;border:7px solid {INK};border-radius:44px;padding:26px 34px;font:800 58px Inter,sans-serif;color:{INK};line-height:1.15;box-shadow:10px 10px 0 rgba(27,42,58,.25)">{shown}&#8203;</div></foreignObject>'
            f'<path d="M{tx-26} {y+205} L{tx} {y+290} L{tx+30} {y+205}z" fill="#fff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="{tx-24}" y="{y+193}" width="50" height="16" fill="#fff"/></g>')

def puff(x, y, k):
    if not (0 < k < 1): return ''
    return ''.join(f'<circle cx="{x + dx * (20 + 90*k)}" cy="{y - 20 - 40*k*abs(dx)}" r="{24 + 30*k}" fill="#E8E2D6" opacity="{.85*(1-k)}"/>' for dx in (-1, -.4, .3, 1))

def stars(x, y, t):
    return ''.join(f'<text x="{x + 90*math.cos(t*5+k*2.1)}" y="{y + 30*math.sin(t*5+k*2.1)}" font-size="46" text-anchor="middle">⭐</text>' for k in range(3))

def speed_lines(x, y, k):
    if k <= 0: return ''
    return ''.join(f'<rect x="{x - 260 - j*30}" y="{y - 240 + j*55}" width="{180 - j*20}" height="10" rx="5" fill="#fff" opacity="{.8*k}"/>' for j in range(5))

def sweat(x, y, t):
    return ''.join(f'<path d="M{x+dx} {y + ((t*260 + dx*3) % 120)} q-14 24 0 32 q14 -8 0 -32z" fill="#7CC6F2" stroke="{INK}" stroke-width="3"/>' for dx in (0, 46))

# ---------------------------------------------------------------- copione
LINES = [  # (chi, file, testo)
    ('auto', 's1_p1.wav', "Ho solo 40.000 km. Praticamente nuova! 😎"),
    ('furgone', 's1_p2.wav', "Strano… all'ultima revisione ne avevi 140.000!"),
    ('auto', 's1_p3.wav', "Ehm… ho fatto una dieta? 😅"),
    ('moto', 's1_p4.wav', "Targa sul Portale dell'Automobilista: la dieta è finita!"),
]
EP_TITLE = 'Episodio 1 · Km scalati?'
TIP_WAV = 's1_tip.wav'
MORALE = "Il contachilometri può dimenticare… la revisione no! 😉"
TIP = "Con la sola targa, sul Portale dell'Automobilista vedi i km registrati a ogni revisione. Gratis, dal divano."

def build_timeline(V):
    tl = {'intro': (0, 3.2)}; t = 3.2
    tl['auto_in'] = (t, 1.6); t += 1.6
    segs = []
    for k, (who, f, txt) in enumerate(LINES):
        pre = {0: .2, 1: 1.7, 2: .5, 3: 1.6}[k]          # tempo per entrate (furgone, moto)
        st = t + pre; L = len(V[k]) / SR
        segs.append((who, st, L, txt)); t = st + L + .7
    tl['segs'] = segs
    tl['tip'] = (t, len(V[4]) / SR + 1.6); t += len(V[4]) / SR + 1.6
    tl['end'] = (t, 3.6); t += 3.6
    return tl, t

def env_at(x, t0, t):
    i = int((t - t0) * SR); w = int(SR / FPS)
    if i < 0 or i >= len(x): return 0
    seg = x[i:i + w]; return float(min(1, np.sqrt(np.mean(seg ** 2)) * 7)) if len(seg) else 0

def frame(t, tl, V):
    segs = tl['segs']; html = []
    blink = lambda ph: 0.05 if (t + ph) % 3.1 < .12 else 1.0
    # camera
    zoom, cx, cy = 1.0, 0, 0
    def talking(who):
        for k, (w, st, L, _) in enumerate(segs):
            if w == who and st <= t <= st + L: return k
        return None
    # --- stato personaggi
    a = {'x': -400, 'y': GROUND, 'eye': blink(0), 'mood': 'smile', 'aL': 140, 'aR': 40, 'wheel': 0}
    f = {'x': 1500, 'y': GROUND, 'eye': blink(1.3), 'mood': 'smile', 'aL': 130, 'aR': 50, 'wheel': 0, 'flip': -1}
    m = {'x': -500, 'y': GROUND, 'eye': blink(.7), 'mood': 'smile', 'aL': 150, 'aR': 30, 'wheel': 0}
    s0, d0 = tl['auto_in']
    k = (t - s0) / d0
    a['x'] = -400 + (480 + 400) * eout(k); a['wheel'] = eout(k) * 900
    if 0 < k < 1: a['rot'] = -3 * math.sin(k * 20) * (1 - k)
    if 1 <= k < 1.4:  # frenata: squash
        q = math.sin((k - 1) / .4 * math.pi); a['sx'], a['sy'] = 1 + .12 * q, 1 - .12 * q
    f_in = segs[1][1] - 1.5
    kf = (t - f_in) / 1.4
    f['x'] = 1500 - (1500 - 870) * eout(kf); f['wheel'] = -eout(kf) * 800
    m_in = segs[3][1] - 1.4
    km = (t - m_in) / 1.0
    m['x'] = -500 + (500 + 135) * eout(km); m['wheel'] = eout(km) * 1400
    if 0 < km < 1: m['rot'] = 4 * (1 - km)
    # reazioni
    if segs[1][1] <= t < segs[2][1] + segs[2][2] + .5:
        a['mood'] = 'wow' if t < segs[2][1] else 'worried'; a['eye'] = 1.15 if t < segs[2][1] else a['eye']
        a['look'] = (1, 0)
        if t < segs[1][1] + .6:
            q = (t - segs[1][1]) / .6; a['y'] = GROUND - 90 * math.sin(q * math.pi); a['sy'] = 1 + .15 * math.sin(q * math.pi)
    if t >= segs[3][1] - .2: a['mood'] = 'worried'; a['look'] = (-1, 0)
    if segs[2][1] <= t < segs[2][1] + segs[2][2] + .4:
        f['mood'] = 'smug'; f['mouth'] = .25 + .25 * abs(math.sin(t * 14)); f['look'] = (-1, 0)  # risatina
    if t >= segs[3][1]: f['mood'] = 'smug'; f['look'] = (-1, 0)
    for c, who in ((a, 'auto'), (f, 'furgone'), (m, 'moto')):
        kk = talking(who)
        if kk is not None:
            st = segs[kk][1]; amp = env_at(V[kk], st, t)
            c['mouth'] = amp; c['y'] = c.get('y', GROUND) - 10 * abs(math.sin(t * 9)); c['aR'] = 30 - 40 * abs(math.sin(t * 4))
            c['sx'] = 1 + .03 * math.sin(t * 18); c['sy'] = 1 - .03 * math.sin(t * 18)
            if who == 'moto': c['aR'] = -20  # indica
        else:
            c['y'] = c.get('y', GROUND) - 4 * abs(math.sin(t * 2.2 + hash(who) % 5))
    # camera: zoom su chi parla
    for k2, (w, st, L, _) in enumerate(segs):
        if st - .3 <= t <= st + L + .3:
            tx = {'auto': a['x'], 'furgone': f['x'], 'moto': m['x']}[w]
            z = ease((t - st + .3) / .5) * (1 - ease((t - st - L) / .4))
            zoom = 1 + .18 * z; cx = (tx - W / 2) * .5 * z
    tip0, tipd = tl['tip']; end0, endd = tl['end']
    # --- scena
    html.append(f'<g transform="translate({W/2},{H*0.62}) scale({zoom}) translate({-W/2 - cx},{-H*0.62})">')
    html.append(background(t, cx))
    html.append(puff(a['x'] - 160, GROUND, (t - (s0 + d0 - .1)) / .8))
    html.append(puff(f['x'] + 150, GROUND, (t - (f_in + 1.3)) / .8))
    html.append(puff(m['x'] - 130, GROUND, (t - (m_in + .9)) / .8))
    html.append(speed_lines(m['x'], GROUND, 1 - km if 0 < km < 1 else 0))
    for c, kind in ((f, 'furgone'), (m, 'moto'), (a, 'auto')):
        if -600 < c['x'] < 1700:
            html.append(char_svg(kind, c))
            nm, col = {'auto': ('Specchietta', '#FFB31A'), 'furgone': ('Cofanone', '#52B3E0'), 'moto': ('Sgommina', '#FF6B57')}[kind]
            html.append(f'<g transform="translate({c["x"]},{GROUND + 70})"><rect x="-130" y="-34" width="260" height="60" rx="30" fill="{col}" stroke="{INK}" stroke-width="5"/><text y="12" text-anchor="middle" font-size="36" font-weight="900" fill="{INK}" font-family="Inter">{nm}</text></g>')
    if segs[2][1] - .2 <= t <= tip0: html.append(sweat(a['x'] + 90, a['y'] - 330, t))
    if segs[1][1] <= t <= segs[1][1] + .8: html.append(f'<text x="{a["x"]}" y="{a["y"]-330}" font-size="150" font-weight="900" text-anchor="middle" fill="#E2483A" stroke="{INK}" stroke-width="5">!</text>')
    html.append('</g>')
    # fumetti (fuori dalla camera, sempre leggibili)
    for k2, (w, st, L, txt) in enumerate(segs):
        if st - .1 <= t <= st + L + .6:
            wx = {'auto': a['x'], 'furgone': f['x'], 'moto': m['x']}[w]
            html.append(bubble(wx, 330, txt, (t - st + .1) / max(.5, L * .9), wx))
    # titoli
    if t < 3.2:
        q = back(t / .7); fade = 1 - ease((t - 2.6) / .6)
        html.append(f'<g opacity="{fade}"><rect width="{W}" height="{H}" fill="#FFF6DC" opacity=".55"/>'
                    f'<g transform="translate({W/2},700) scale({q}) rotate({-4 + 4*ease(t/1.2)})"><rect x="-430" y="-150" width="860" height="300" rx="40" fill="{INK}"/>'
                    f'<text y="-40" text-anchor="middle" font-size="72" font-weight="900" fill="#FFE04D" font-family="Inter">IL GARAGE</text>'
                    f'<text y="70" text-anchor="middle" font-size="100" font-weight="900" fill="#fff" font-family="Inter">dei Sorrisi</text></g>'
                    f'<text x="{W/2}" y="890" text-anchor="middle" font-size="46" font-weight="900" fill="#E2483A" font-family="Inter" opacity="{ease((t-.6)/.5)}">💥 Gag da garage</text>'
                    f'<text x="{W/2}" y="960" text-anchor="middle" font-size="58" font-weight="900" fill="{INK}" font-family="Inter" opacity="{ease((t-.8)/.5)}">{EP_TITLE}</text>'
                    f'{stars(W/2, 520, t)}</g>')
    mor0 = end0
    if False:
        q = back((t - mor0) / .6)
        html.append(f'<rect width="{W}" height="{H}" fill="#1B2A3A" opacity="{.55*ease((t-mor0)/.4)}"/>'
                    f'<g transform="translate({W/2},760) scale({q}) rotate({-2 + 2*math.sin((t-mor0)*2)})"><rect x="-470" y="-300" width="940" height="560" rx="40" fill="#FFF6DC" stroke="{INK}" stroke-width="10"/>'
                    f'<text y="-180" text-anchor="middle" font-size="78" font-weight="900" fill="#E2483A" font-family="Inter">📜 Morale della favola</text>'
                    f'<foreignObject x="-420" y="-120" width="840" height="360"><div xmlns="http://www.w3.org/1999/xhtml" style="font:900 70px Inter,sans-serif;color:{INK};text-align:center;line-height:1.18">{MORALE}</div></foreignObject></g>')
        fs = {'x': 540, 'y': 1720, 'S': 1.0, 'eye': 1, 'mood': 'smug', 'mouth': env_at(V[6], mor0 + .5, t), 'aL': 200, 'aR': -30, 'wheel': 0}
        html.append(char_svg('furgone', fs))
    if tip0 <= t < mor0:
        q = back((t - tip0) / .6); ty = (t - tip0 - .5) / (tipd - 1.6)
        chars = list(TIP); shown = ''.join(chars[:int(len(chars) * max(0, min(1, ty)))])
        html.append(f'<g transform="translate({W/2},560) scale({q}) translate({-W/2},-560)"><foreignObject x="70" y="330" width="940" height="520"><div xmlns="http://www.w3.org/1999/xhtml" style="background:#FFE04D;border:8px solid {INK};border-radius:36px;padding:34px 40px;font:800 54px Inter,sans-serif;color:{INK};line-height:1.2;box-shadow:12px 12px 0 {INK}">💡 {shown}&#8203;</div></foreignObject></g>')
    if t >= end0:
        q = back((t - end0) / .6)
        html.append(f'<rect width="{W}" height="{H}" fill="#FFF6DC" opacity="{.97*ease((t-end0)/.5)}"/>'
                    f'<g transform="translate({W/2},560) scale({q})"><text y="0" text-anchor="middle" font-size="96" font-weight="900" fill="{INK}" font-family="Inter">Prima di comprare,</text>'
                    f'<rect x="-250" y="30" width="500" height="120" rx="20" fill="#FFE04D"/><text y="122" text-anchor="middle" font-size="104" font-weight="900" fill="{INK}" font-family="Inter">controlla 🔎</text></g>'
                    f'<text x="{W/2}" y="1680" text-anchor="middle" font-size="68" font-weight="900" fill="{INK}" font-family="Inter">smilefixbroker.com</text>'
                    f'<text x="{W/2}" y="1780" text-anchor="middle" font-size="40" font-weight="800" fill="{INK}" font-family="Inter">Il Garage dei Sorrisi · una gag nuova ogni martedì 😄</text>')
        for j, (kind, x) in enumerate((('moto', 260), ('auto', 540), ('furgone', 820))):
            jp = abs(math.sin((t - end0) * 6 + j)) * 70
            st = {'x': x, 'y': 1480 - jp, 'S': .78, 'sy': (1 + .08 * math.sin((t - end0) * 12 + j)), 'eye': 1, 'mood': 'smile', 'mouth': .5, 'aL': 200, 'aR': -20, 'wheel': (t - end0) * 300, 'sh': .9}
            html.append(char_svg(kind, st))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Inter">{DEFS}{"".join(html)}</svg>'

# ---------------------------------------------------------------- effetti sonori
def tone(f0, f1, d, kind='sine', dec=6):
    n = int(d * SR); tt = np.arange(n) / SR; f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sin(ph) if kind == 'sine' else np.sign(np.sin(ph)) * .5
    return w * np.exp(-tt * dec) * (1 - np.exp(-tt * 400))
def noise(d, lo, hi, dec):
    from scipy import signal
    n = int(d * SR); x = np.random.default_rng(1).standard_normal(n)
    b, a_ = signal.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); x = signal.lfilter(b, a_, x)
    tt = np.arange(n) / SR; return x / np.max(np.abs(x)) * np.exp(-tt * dec)
def horn():
    return (tone(392, 392, .18, 'sq', 2) + tone(494, 494, .18, 'sq', 2)) * .5
SFX = {'boing': lambda: tone(180, 520, .45, 'sine', 5), 'skid': lambda: noise(.7, 1500, 4000, 3) * .6,
       'whoosh': lambda: noise(.6, 300, 2500, 4) * np.sin(np.linspace(0, np.pi, int(.6 * SR))),
       'pop': lambda: tone(500, 1400, .12, 'sine', 30), 'horn': horn,
       'ding': lambda: tone(1568, 1568, .8, 'sine', 4) + .4 * tone(2093, 2093, .8, 'sine', 5)}

def jingle():
    J = np.zeros(int(1.2 * SR))
    for k, n in enumerate((84, 88, 91, 96)):
        L = int(.9 * SR); tt = np.arange(L) / SR; f = 440 * 2 ** ((n - 69) / 12)
        s = (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 2.76 * f * tt) * np.exp(-tt * 6)) * np.exp(-tt * 4.5) * (1 - np.exp(-tt * 800))
        o = int(k * .11 * SR); e = min(len(J), o + L); J[o:e] += s[:e - o]
    return J / np.max(np.abs(J))

def main():
    V = [cartoon_voice(f, w) for w, f, _ in LINES] + [cartoon_voice(TIP_WAV, 'furgone'), cartoon_voice('end.wav', 'auto')]
    tl, total = build_timeline(V); N = int(total * SR); segs = tl['segs']
    mu = MG.render('funk', total + .05, seed=int(hashlib.sha256(b'cartone1').hexdigest(), 16) % 2**31, key=0, drop_at=.4)[:N]
    if len(mu) < N: mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))
    mu = mu / (np.max(np.abs(mu)) + 1e-9) * .38
    voc = [(segs[k][1], V[k]) for k in range(4)] + [(tl['tip'][0] + .5, V[4]), (tl['end'][0] + .4, V[5])]
    env = np.ones(N)
    for st, x in voc:
        o = int(st * SR); env[max(0, o - 6000):min(N, o + len(x) + 9000)] = .28
    env = np.convolve(env, np.ones(2205) / 2205, 'same'); mu *= env[:, None]
    def add(st, x, g):
        o = int(st * SR); e = min(N, o + len(x)); mu[o:e] += (x[:e - o] * g)[:, None] if x.ndim == 1 else x[:e - o] * g
    for st, x in voc: add(st, x, .95)
    s0, d0 = tl['auto_in']
    add(.2, SFX['ding'](), .3); add(s0 + .1, SFX['whoosh'](), .25); add(s0 + d0 - .15, SFX['skid'](), .25); add(s0 + d0 + .1, SFX['horn'](), .22)
    add(segs[1][1] - 1.5, SFX['whoosh'](), .22); add(segs[1][1] - .2, SFX['skid'](), .2); add(segs[1][1] + .05, SFX['boing'](), .35)
    add(segs[3][1] - 1.4, SFX['whoosh'](), .3); add(segs[3][1] - .45, SFX['skid'](), .3)
    for k in range(4): add(segs[k][1] - .05, SFX['pop'](), .25)
    add(tl['tip'][0], SFX['ding'](), .25)
    J = jingle(); js = N - len(J) - int(.25 * SR); add(js, J, .55)
    mu[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]; mu[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR))[:, None]
    mu /= max(1, np.max(np.abs(mu)) / .95)
    wav = OUT.with_suffix('.wav'); sf.write(wav, mu, SR)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
        pg.set_content('<html><head><meta charset="utf-8"><style>body{margin:0;background:#fff;font-family:Inter,sans-serif}</style></head><body></body></html>')
        ff = subprocess.Popen(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-', '-i', str(wav),
                               '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '160k', '-shortest',
                               '-movflags', '+faststart', str(OUT)], stdin=subprocess.PIPE)
        only = [float(x) for x in sys.argv[1:]]
        frames = [int(x * FPS) for x in only] if only else range(int(total * FPS))
        for fi in frames:
            pg.evaluate('h => document.body.innerHTML = h', frame(fi / FPS, tl, V))
            img = pg.screenshot(type='jpeg', quality=90)
            if only: open(f'/tmp/cf_{fi/FPS:.1f}.jpg', 'wb').write(img)
            else: ff.stdin.write(img)
        ff.stdin.close(); ff.wait(); b.close()
    wav.unlink(); print(OUT, f'{total:.1f}s')

if __name__ == '__main__':
    main()
