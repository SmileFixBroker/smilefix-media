# Render w52: card FB, caroselli IG (1080x1350), storie, Stato WhatsApp, Telegram, futuro dell'auto, fotogrammi video.
import sys, re, json, importlib.util
sys.argv = ['render_w49', 'w52'] + sys.argv[1:]
spec = importlib.util.spec_from_file_location("R", "/home/claude/smilefix-media/tools/render_w49.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
s2 = importlib.util.spec_from_file_location("R51", "/home/claude/smilefix-media/tools/render_w51.py")
C = R.C
from playwright.sync_api import sync_playwright
R.RC['P'] = '#4FB3D9'; R.RN['P'] = 'PODCAST'; R.RN['A'] = "DALL'ASTA"
NAVY, NAVY2, AMB, KO, OK, LOGO = R.NAVY, R.NAVY2, R.AMB, R.KO, R.OK, R.LOGO

def lot_html(d, s=1.0):
    name, sub, price, mkt, close = d
    return f'''<div class="card" style="padding:{40*s}px {44*s}px">
<div style="font-size:{30*s}px;font-weight:700;opacity:.8">{sub}</div>
<div style="font-size:{30*s}px;font-weight:800;margin-top:{26*s}px">Te la portiamo a casa a</div>
<div style="font-size:{min(150*s,170)}px;font-weight:900;letter-spacing:-5px;line-height:1;color:{OK};white-space:nowrap">{price}</div>
<div style="font-size:{26*s}px;font-weight:700;opacity:.8;margin-top:6px">prezzo finale stimato, tutto incluso</div>
<div style="display:flex;gap:16px;align-items:center;margin-top:{20*s}px;font-size:{34*s}px;font-weight:800">Mercato italiano <span style="border:3px solid currentColor;border-radius:12px;padding:4px 16px">{mkt}</span></div>
<div style="margin-top:{26*s}px;display:inline-block;background:{AMB};color:{NAVY};border-radius:12px;padding:8px 18px;font-size:{30*s}px;font-weight:900">💰 {close}</div></div>'''
R.lot_html = lot_html
_sf = R.scene_frames
def scene_frames(sc, r, idx, tot):
    if sc[0] == 'lot':
        H = R.vhead(r, idx, tot)
        return [(R.page(1080, 1920, 'dark', H + f'<h1 style="position:absolute;left:70px;right:70px;top:400px;font-size:104px">{sc[1]}</h1><div style="position:absolute;left:70px;right:70px;top:700px">{lot_html(sc[1:], 1.35)}</div><div style="position:absolute;left:70px;right:70px;bottom:300px;font-size:30px;font-weight:600;opacity:.75">{C.NOTE_A}</div>'), 4.0)]
    return _sf(sc, r, idx, tot)
R.scene_frames = scene_frames
# foto per indice di T (None = slot cartone)
PH = ['gavel_1.2', 'handshake', 'frost', None, 'docs', 'frost', 'phone', 'steering', 'battery', 'book_pocket_2', 'docs', 'keys_3.5', 'cafebook', 'odometer', 'enginebay']
R.PH_FB = [p or 'docs' for p in PH]; R.PH_IG = R.PH_FB

# ---------- carosello IG: copertina (ig_html) + 1 slide per punto + chiusura ----------
def car_slide(r, n, tot, kick, text, sub=''):
    col = R.RC[r]
    return R.page(1080, 1350, 'dark', f'''<div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 100% 0%,#1d3d58 0%,transparent 60%)"></div>
<div class="logo" style="top:46px;left:56px"><img src="{LOGO}" style="height:56px"></div>
<div style="position:absolute;right:56px;top:60px;font-size:28px;font-weight:900;opacity:.8">{n}/{tot}</div>
<div style="position:absolute;left:60px;top:300px;width:150px;height:150px;border-radius:36px;background:{col};color:{"#fff" if r in "DA" else NAVY};display:flex;align-items:center;justify-content:center;font-size:90px;font-weight:900">{n-1}</div>
<div style="position:absolute;left:60px;top:500px;font-size:30px;font-weight:800;color:{AMB};letter-spacing:3px;text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:60px;right:60px;top:560px;font-size:{92 if len(text)<34 else 76}px">{text}</h1>
<div style="position:absolute;left:62px;right:60px;top:{900 if len(text)<34 else 960}px;font-size:38px;font-weight:700;line-height:1.3;opacity:.9">{sub}</div>
<div class="bar" style="height:76px;padding:0 60px;font-size:26px"><span>SmileFix · consigli</span><span>Scorri 👉</span></div>''')

def car_end(r, title, src, tot):
    return R.page(1080, 1350, 'dark', f'''<div style="position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 40%,rgba(255,176,0,.22),transparent 70%)"></div>
<div style="position:absolute;left:0;right:0;top:200px;display:flex;justify-content:center"><div class="logo" style="position:static;padding:16px 24px"><img src="{LOGO}" style="height:100px"></div></div>
<div style="position:absolute;right:56px;top:60px;font-size:28px;font-weight:900;opacity:.8">{tot}/{tot}</div>
<h1 style="position:absolute;left:80px;right:80px;top:470px;font-size:96px;text-align:center">📌 Salva il post</h1>
<div style="position:absolute;left:80px;right:80px;top:640px;font-size:46px;font-weight:800;text-align:center;line-height:1.3">{title}:<br>ti servirà al momento giusto.</div>
<div style="position:absolute;left:80px;right:80px;top:900px;font-size:40px;font-weight:700;text-align:center;opacity:.85">Prima di comprare, controlla 🔎</div>
<div class="src" style="left:60px;right:60px;bottom:110px;font-size:24px;text-align:center">{src}</div>
<div class="bar" style="height:76px;padding:0 60px;font-size:26px;justify-content:center"><span>🔎 {C.LINK}</span></div>''')

def carousel(i, t):
    r, kind, kick, title, data, src = t[1:7]
    if kind == 'list': pts = [(x, '') for x in data]
    elif kind == 'defect': pts = [(data[1], data[0]), (data[2], 'Il controllo da fare')]
    else: return []
    pts = pts[:3] if len(pts) > 3 else pts
    tot = len(pts) + 2
    sl = [R.ig_html(i, (r, kind, kick, title, data, src))]
    for k, (x, sub) in enumerate(pts, 2): sl.append(car_slide(r, k, tot, kick, x, sub))
    sl.append(car_end(r, title, src, tot))
    return sl

def fut_slide(f, n, tot):
    fid, kick, title, big, sub, src = f
    return R.page(1080, 1350, 'dark', f'''<div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 100% 0%,#2a6f93 0%,transparent 60%)"></div>
<div class="logo" style="top:46px;left:56px"><img src="{LOGO}" style="height:56px"></div>
<div style="position:absolute;right:56px;top:60px;font-size:28px;font-weight:900;opacity:.8">{n}/{tot}</div>
<div style="position:absolute;left:60px;top:220px;background:#4FB3D9;color:#fff;font-weight:900;letter-spacing:3px;border-radius:999px;padding:12px 26px;font-size:26px;display:inline-block">{kick.upper()}</div>
<h1 style="position:absolute;left:60px;right:60px;top:330px;font-size:84px">{title}</h1>
<div style="position:absolute;left:60px;right:60px;top:{620 if len(title)<30 else 700}px;font-size:{150 if len(big)<11 else 118}px;font-weight:900;letter-spacing:-4px;color:{AMB};line-height:1">{big}</div>
<div style="position:absolute;left:60px;right:60px;top:{830 if len(title)<30 else 900}px;font-size:42px;font-weight:700;line-height:1.3">{sub}</div>
<div class="src" style="left:60px;bottom:110px;font-size:24px">{src}</div>
<div class="bar" style="height:76px;padding:0 60px;font-size:26px"><span>🚀 Il futuro dell'auto</span><span>Scorri 👉</span></div>''')
def fut_cover():
    return R.page(1080, 1350, 'dark', f'''<div style="position:absolute;inset:0;background:radial-gradient(90% 70% at 50% 0%,#2a6f93 0%,transparent 65%)"></div>
<div class="logo" style="top:56px;left:56px"><img src="{LOGO}" style="height:60px"></div>
<div style="position:absolute;left:60px;right:60px;top:300px"><div style="font-size:150px">🔋</div><h1 style="font-size:110px;margin-top:20px">Elettrica usata:<br>la batteria<br><em>in 4 numeri</em></h1>
<div style="margin-top:40px;font-size:40px;font-weight:700;opacity:.9">Il futuro dell'auto, settimana 21-27 dicembre</div></div>
<div class="bar" style="height:96px;padding:0 60px;font-size:34px"><span>🚀 Il futuro dell'auto</span><span>Scorri 👉</span></div>''')
def fut_card(f):
    fid, kick, title, big, sub, src = f
    return R.page(1200, 675, 'dark', f'''<div class="logo" style="top:34px;left:48px"><img src="{LOGO}" style="height:46px"></div>
<div style="position:absolute;right:48px;top:44px;background:#4FB3D9;color:#fff;font-weight:900;letter-spacing:3px;border-radius:999px;padding:10px 22px;font-size:20px">IL FUTURO DELL'AUTO</div>
<div style="position:absolute;left:52px;top:140px;font-size:26px;font-weight:800;color:{AMB};letter-spacing:3px;text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:50px;right:50px;top:182px;font-size:54px">{title}</h1>
<div style="position:absolute;left:50px;top:290px;font-size:{120 if len(big)<11 else 96}px;font-weight:900;letter-spacing:-3px;color:#4FB3D9;line-height:1">{big}</div>
<div style="position:absolute;left:52px;right:60px;top:440px;font-size:30px;font-weight:700;line-height:1.3;opacity:.92">{sub}</div>
<div class="src" style="left:52px;bottom:24px;font-size:20px">{src}</div>''')
# card richiami per X/Bluesky/Mastodon/LinkedIn (1200x675)
RICH = ("f4", "Da sapere", "Archivio 24 Mesi: richiami e multe", "173-694 €", "Multa e sospensione per chi circola con un richiamo grave non eseguito da oltre 24 mesi", "Fonte: art. 80-bis CdS, circolare MIT 37683/2026")

if __name__ == '__main__':
    pages = {}; OUT = R.OUT; FR = R.FR
    for i, t in enumerate(C.T):
        if not t: continue
        pages[OUT / f'fb_{i+1:02d}.jpg'] = R.fb_html(i, (t[1], t[2], t[3], t[4], t[5], t[6]))
        if t[0] not in C.REEL:
            for k, h in enumerate(carousel(i, t), 1): pages[OUT / f'car_{t[0]}_{k}.jpg'] = h
    for i, it in enumerate(C.ST): pages[OUT / f'story_{i+1:02d}.jpg'] = R.story_html(it)
    for i, it in enumerate(C.WA): pages[OUT / f'stato_{it[0]}.jpg'] = R.story_html(it)
    for i, it in enumerate(C.TG): pages[OUT / f'tg_{i+1:02d}.jpg'] = R.tg_html(it)
    for f in C.FUT: pages[OUT / f'futuro_{f[0]}.jpg'] = fut_card(f)
    pages[OUT / 'futuro_rich.jpg'] = fut_card(RICH)
    pages[OUT / 'futuro_ig_1.jpg'] = fut_cover()
    for k, f in enumerate(C.FUT, 2): pages[OUT / f'futuro_ig_{k}.jpg'] = fut_slide(f, k, len(C.FUT) + 1)
    manifest = {}
    for v in C.TT:
        vid, r, scenes = v[0], v[1], v[2]; seq = []
        for si, sc in enumerate(scenes):
            for fi, (h, dur) in enumerate(scene_frames(sc, r, si, len(scenes) + 1)):
                p = FR / f'{vid}_{si}_{fi}.jpg'; isc = sc[0] in ('cine', 'clip')
                pages[p.with_suffix('.png') if isc else p] = h
                seq.append((si, str(p).replace('.jpg', '.png') if isc else str(p), dur, ('%s:%s' % R.CLIP[sc[1]]) if isc else ''))
        manifest[vid] = seq
    pages[FR / 'cta.jpg'] = R.cta_frame()
    only = sys.argv[2:]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for path, h in pages.items():
            if only and not any(o in path.name for o in only): continue
            w, hh = map(int, re.search(r'<body class="\w+" style="width:(\d+)px;height:(\d+)px', h).groups())
            pg.set_viewport_size({'width': w, 'height': hh}); pg.set_content(h); pg.wait_for_timeout(80)
            if path.suffix == '.png': pg.screenshot(path=str(path), omit_background=True)
            else: pg.screenshot(path=str(path), type='jpeg', quality=90)
        b.close()
    json.dump(manifest, open(FR.parent / 'manifest.json', 'w'))
    print(len(pages), 'immagini')

def dom_card():
    return R.page(1080, 1350, 'dark', f'''<div style="position:absolute;inset:0;background:radial-gradient(70% 50% at 50% 30%,rgba(255,176,0,.25),transparent 70%)"></div>
<div class="logo" style="top:56px;left:56px"><img src="{LOGO}" style="height:64px"></div>
<div style="position:absolute;right:56px;top:70px">{R.chip('C', .9)}</div>
<div style="position:absolute;left:70px;right:70px;top:300px"><div style="font-size:150px">✍️</div><h1 style="font-size:120px;margin-top:10px">Dimmi<br><em>cosa cerchi</em></h1>
<div style="margin-top:40px;font-size:46px;font-weight:800;line-height:1.35">Auto, moto o furgone per il 2027.<br>Modello, budget, entro quando.</div>
<div style="margin-top:40px;font-size:38px;font-weight:700;opacity:.9">Prezzo finale tutto incluso · Garanzia legale</div></div>
<div class="bar" style="height:96px;padding:0 60px;font-size:34px"><span>Richiesta gratuita</span><span>🔎 {C.LINK}</span></div>''')
if __name__ == '__main__' and 'dom' in sys.argv:
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}); pg.set_content(dom_card()); pg.wait_for_timeout(100)
        pg.screenshot(path=str(R.OUT / 'dom_cerco.jpg'), type='jpeg', quality=90); b.close()
