# GRAFICA NUOVA (approvata da Enea 19/12): foto realistica a tutto schermo + gancio grande + numero/prova + invito.
# Sovrascrive con gli stessi nomi file: card FB, caroselli IG, storie, Stato WA, fotogrammi video.
import sys, re, json, importlib.util
ONLY = sys.argv[1:]
sys.argv = ['render_w52']
spec = importlib.util.spec_from_file_location("RW", "/home/claude/smilefix-media/tools/render_w52.py"); RW = importlib.util.module_from_spec(spec); spec.loader.exec_module(RW)
R, C = RW.R, RW.C
from playwright.sync_api import sync_playwright
NAVY, AMB, OK, LOGO = R.NAVY, R.AMB, R.OK, R.LOGO
# foto per tema (indice di C.T)
R.RN['D'] = 'DA SAPERE'
PHN = {'v1': 'mini_front', 'v2': 'handshake', 'v3': 'steering', 'v4': 'docs', 'v5': 'frost', 'v6': 'phone', 'v7': 'steering',
       'v8': 'battery', 'v9': 'book_pocket_2', 'v10': 'keys_tag', 'v11': 'keys_3.5', 'v12': 'cafebook', 'v13': 'odometer', 'v14': 'enginebay', 'v15': 'handshake'}
PROOF = {'v1': ('2.900 €', 'restano a te'), 'v2': ('4', 'garanzie fisse'), 'v3': ('10 min', 'per partire sereno'), 'v4': ('694 €', 'multa massima + stop'),
         'v5': ('0 €', 'per non crepare il vetro'), 'v6': ('2 min', 'con il numero di telaio'), 'v7': ('15/4', 'fine obbligo'), 'v8': ('95%', 'SoH medio misurato'),
         'v9': ('Vol. 2', 'Kindle e cartaceo'), 'v10': ('3', 'domande prima di firmare'), 'v11': ('20 min', 'di giro a settimana'), 'v12': ('Online', 'il nuovo episodio'),
         'v13': ('208', 'usate ogni 100 nuove'), 'v14': ('4', 'zone da lavare'), 'v15': ('3', 'cose da scriverci')}
HOOK = {'v1': 'Questa MINI ti costa <em>2.900 € in meno</em>', 'v2': 'Su ogni auto che ti troviamo, <em>c\'è sempre questo</em>',
        'v3': 'Parti per le feste? <em>Prima questi 5 controlli</em>', 'v4': 'Richiamo ignorato? <em>Ora ti fermano l\'auto</em>',
        'v5': 'Parabrezza ghiacciato? <em>Non fare così</em>', 'v6': 'La tua auto ha un richiamo? <em>Scoprilo in 2 minuti</em>',
        'v7': 'Catene in auto: <em>quando servono davvero</em>', 'v8': 'Elettrica usata? <em>Il numero che conta non sono i km</em>',
        'v9': 'Vai a vedere un\'usata? <em>Portati questa guida</em>', 'v10': 'Prima di firmare, <em>fai queste 3 domande</em>',
        'v11': 'Auto ferma per le feste? <em>Ritrovala in forma</em>', 'v12': 'Un podcast per <em>non sbagliare auto</em>',
        'v13': 'In Italia vince l\'usato: <em>208 a 100</em>', 'v14': 'Dopo le feste <em>il sale lavora in silenzio</em>', 'v15': 'Che auto vuoi <em>per il 2027?</em>'}
BG = lambda n, op=.0: f'<div style="position:absolute;inset:0;background:url({R.photo(n)}) center/cover"></div>'
GR = '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,28,.55) 0%,rgba(6,16,28,.05) 28%,rgba(6,16,28,.35) 48%,rgba(6,16,28,.94) 72%,rgba(6,16,28,.98) 100%)"></div>'
TAGL = '<div style="position:absolute;right:30px;bottom:{b}px;font-size:18px;color:rgba(255,255,255,.55)">Immagine illustrativa</div>'
def logo(top=50, left=56, h=58): return f'<div class="logo" style="top:{top}px;left:{left}px"><img src="{LOGO}" style="height:{h}px"></div>'
def proof(v, s=1.0):
    n, l = PROOF[v]
    return f'<div style="display:inline-flex;align-items:baseline;gap:16px;background:{AMB};color:{NAVY};border-radius:18px;padding:{10*s}px {24*s}px"><b style="font-size:{64*s}px;font-weight:900;letter-spacing:-2px">{n}</b><span style="font-size:{28*s}px;font-weight:800">{l}</span></div>'

def cover(vid, r, kick, W=1080, H=1350, cta='Scorri 👉'):
    return R.page(W, H, 'dark', f'''{BG(PHN[vid])}{GR}{logo()}<div style="position:absolute;right:56px;top:62px">{R.chip(r, .9)}</div>
<div style="position:absolute;left:60px;right:60px;bottom:{230 if H<1500 else 360}px">
<div style="font-size:30px;font-weight:800;letter-spacing:4px;color:{AMB};text-transform:uppercase">{kick}</div>
<h1 style="font-size:{94 if H<1500 else 110}px;line-height:1.02;margin:14px 0 30px;text-shadow:0 4px 30px rgba(0,0,0,.5)">{HOOK[vid]}</h1>{proof(vid)}</div>
<div class="bar" style="height:84px;padding:0 60px;font-size:30px"><span>🔎 {C.LINK}</span><span>{cta}</span></div>{'' if vid=='v1' else TAGL.format(b=96)}''')

def slide(vid, r, n, tot, kick, text, sub=''):
    return R.page(1080, 1350, 'dark', f'''{BG(PHN[vid])}<div style="position:absolute;inset:0;background:rgba(6,16,28,.82);backdrop-filter:blur(2px)"></div>{logo(46, 56, 52)}
<div style="position:absolute;right:56px;top:58px;font-size:28px;font-weight:900;opacity:.8">{n}/{tot}</div>
<div style="position:absolute;left:60px;top:260px;font-size:260px;font-weight:900;line-height:.8;color:{AMB};letter-spacing:-10px">{n-1}</div>
<div style="position:absolute;left:62px;top:540px;font-size:30px;font-weight:800;letter-spacing:4px;color:{AMB};text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:60px;right:60px;top:600px;font-size:{96 if len(text)<30 else 78}px;line-height:1.05">{text}</h1>
<div style="position:absolute;left:62px;right:60px;top:{950 if len(text)<30 else 1010}px;font-size:40px;font-weight:700;line-height:1.3;opacity:.92">{sub}</div>
<div class="bar" style="height:80px;padding:0 60px;font-size:28px"><span>SmileFix · prima di comprare, controlla</span><span>Scorri 👉</span></div>''')

def endslide(vid, r, title, src, tot):
    return R.page(1080, 1350, 'dark', f'''{BG(PHN[vid])}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,28,.7),rgba(6,16,28,.95))"></div>{logo(46, 56, 52)}
<div style="position:absolute;right:56px;top:58px;font-size:28px;font-weight:900;opacity:.8">{tot}/{tot}</div>
<div style="position:absolute;left:60px;right:60px;top:360px"><div style="font-size:120px">📌</div><h1 style="font-size:104px;margin:20px 0">Salvalo adesso.</h1>
<div style="font-size:46px;font-weight:800;line-height:1.3">{title}: ti servirà al momento giusto.</div>
<div style="margin-top:46px;display:inline-block;background:{AMB};color:{NAVY};border-radius:16px;padding:16px 28px;font-size:38px;font-weight:900">✍️ Cerchi un'auto? Scrivici</div></div>
<div class="src" style="left:60px;right:60px;bottom:110px;font-size:24px">{src}</div>
<div class="bar" style="height:80px;padding:0 60px;font-size:28px;justify-content:center"><span>🔎 {C.LINK}</span></div>''')

def carousel(i, t):
    vid, r, kind, kick, title, data, src = t[:7]
    if kind == 'list': pts = [(x, '') for x in data][:3]
    elif kind == 'defect': pts = [(data[1], data[0]), (data[2], 'Il controllo da fare')]
    else: return []
    tot = len(pts) + 2
    return [cover(vid, r, kick)] + [slide(vid, r, k, tot, kick, x, sub) for k, (x, sub) in enumerate(pts, 2)] + [endslide(vid, r, title, src, tot)]

def fbcard(vid, r, kick, src):
    return R.page(1200, 1500, 'dark', f'''{BG(PHN[vid])}{GR}{logo(50, 60, 62)}<div style="position:absolute;right:60px;top:64px">{R.chip(r, 1)}</div>
<div style="position:absolute;left:66px;right:66px;bottom:230px"><div style="font-size:32px;font-weight:800;letter-spacing:4px;color:{AMB};text-transform:uppercase">{kick}</div>
<h1 style="font-size:100px;line-height:1.03;margin:16px 0 34px">{HOOK[vid]}</h1>{proof(vid, 1.1)}</div>
<div class="src" style="left:66px;bottom:110px;font-size:24px">{src}</div>
<div class="bar" style="height:84px;padding:0 66px;font-size:30px"><span>📌 Salva il post</span><span>🔎 {C.LINK}</span></div>{'' if vid=='v1' else TAGL.format(b=96)}''')

STPH = ['mini_front', 'docs', 'phone', 'book_pocket_2', 'keys_tag', 'battery']
WAPH = ['handshake', 'cafebook', 'docs', 'steering', 'keys_tag', 'keys_3.5', 'phone']
def story(it, ph):
    d, r, kick, title, items, src = it
    li = ''.join(f'<div style="display:flex;gap:18px;align-items:center;margin-top:22px;font-size:46px;font-weight:800"><span style="width:52px;height:52px;border-radius:50%;background:{AMB};color:{NAVY};display:flex;align-items:center;justify-content:center;font-size:30px">✓</span>{x}</div>' for x in items)
    return R.page(1080, 1920, 'dark', f'''{BG(ph)}{GR}{logo(120, 64, 64)}<div style="position:absolute;right:64px;top:136px">{R.chip(r, .9)}</div>
<div style="position:absolute;left:70px;right:70px;bottom:330px"><div style="font-size:36px;font-weight:800;letter-spacing:5px;color:{AMB};text-transform:uppercase">{kick}</div>
<h1 style="font-size:112px;line-height:1.02;margin:16px 0 26px">{title}</h1>{li}
<div style="margin-top:34px;font-size:24px;opacity:.7">{src}</div></div>
<div style="position:absolute;left:70px;right:70px;bottom:150px;background:{AMB};color:{NAVY};border-radius:20px;padding:22px 30px;font-size:40px;font-weight:900;text-align:center">🔎 {C.LINK}</div>''')

# fotogrammi video: hook/list/big/defect su foto a tutto schermo
_sf = RW.scene_frames
def scene_frames(sc, r, idx, tot, vid=None):
    if sc[0] in ('cine', 'clip', 'lot', 'book') or vid is None: return _sf(sc, r, idx, tot)
    H = R.vhead(r, idx, tot); P = BG(PHN[vid]) + GR
    if sc[0] == 'hook':
        return [(R.page(1080, 1920, 'dark', f'''{P}{H}<div style="position:absolute;left:70px;right:70px;bottom:330px"><div style="font-size:40px;font-weight:800;letter-spacing:6px;color:{AMB};text-transform:uppercase">{sc[1]}</div>
<h1 style="font-size:120px;line-height:1.02;margin:18px 0 34px">{HOOK[vid]}</h1>{proof(vid, 1.2)}</div>{R.LB}'''), 3.6)]
    if sc[0] == 'list':
        out = []
        for k in range(1, len(sc[2]) + 1):
            li = ''.join(f'<div style="display:flex;gap:22px;align-items:center;margin-top:26px;font-size:58px;font-weight:800;opacity:{1 if j < k else .0}"><span style="min-width:72px;height:72px;border-radius:50%;background:{AMB};color:{NAVY};display:flex;align-items:center;justify-content:center;font-size:38px">{j+1}</span>{x}</div>' for j, x in enumerate(sc[2]))
            out.append((R.page(1080, 1920, 'dark', f'''{P}<div style="position:absolute;inset:0;background:rgba(6,16,28,.45)"></div>{H}<div style="position:absolute;left:70px;right:70px;bottom:330px"><div style="font-size:40px;font-weight:800;letter-spacing:6px;color:{AMB};text-transform:uppercase">{sc[1]}</div>{li}</div>{R.LB}'''), 1.8 if k < len(sc[2]) else 3.0))
        return out
    if sc[0] == 'big':
        return [(R.page(1080, 1920, 'dark', f'''{P}{H}<div style="position:absolute;left:70px;right:70px;bottom:330px;text-align:center"><div style="font-size:40px;font-weight:800;letter-spacing:6px;color:{AMB};text-transform:uppercase">{sc[1]}</div>
<div style="font-size:220px;margin:20px 0">{sc[2]}</div><h1 style="font-size:84px">{sc[3]}</h1></div>{R.LB}'''), 3.0)]
    if sc[0] == 'defect':
        return [(R.page(1080, 1920, 'dark', f'''{P}<div style="position:absolute;inset:0;background:rgba(6,16,28,.45)"></div>{H}<div style="position:absolute;left:70px;right:70px;bottom:330px"><div style="font-size:40px;font-weight:800;letter-spacing:6px;color:{AMB};text-transform:uppercase">{sc[1]}</div>
<h1 style="font-size:90px;margin:16px 0 28px">{sc[2]}</h1><div style="font-size:54px;font-weight:800;line-height:1.25">⚠️ {sc[3]}</div><div style="margin-top:28px;display:inline-block;background:{AMB};color:{NAVY};border-radius:16px;padding:16px 26px;font-size:46px;font-weight:900">✓ {sc[4]}</div></div>{R.LB}'''), 4.2)]
    return _sf(sc, r, idx, tot)

if __name__ == '__main__':
    OUT, FR = R.OUT, R.FR; pages = {}
    for i, t in enumerate(C.T):
        if not t: continue
        pages[OUT / f'fb_{i+1:02d}.jpg'] = fbcard(t[0], t[1], t[3], t[6])
        if t[0] not in C.REEL:
            for k, h in enumerate(carousel(i, t), 1): pages[OUT / f'car_{t[0]}_{k}.jpg'] = h
    for i, it in enumerate(C.ST): pages[OUT / f'story_{i+1:02d}.jpg'] = story(it, STPH[i])
    for i, it in enumerate(C.WA): pages[OUT / f'stato_{it[0]}.jpg'] = story(it, WAPH[i])
    manifest = {}
    for v in C.TT:
        vid, r, scenes = v[0], v[1], v[2]; seq = []
        for si, sc in enumerate(scenes):
            for fi, (h, dur) in enumerate(scene_frames(sc, r, si, len(scenes) + 1, vid)):
                p = FR / f'{vid}_{si}_{fi}.jpg'; isc = sc[0] in ('cine', 'clip')
                pages[p.with_suffix('.png') if isc else p] = h
                seq.append((si, str(p).replace('.jpg', '.png') if isc else str(p), dur, ('%s:%s' % R.CLIP[sc[1]]) if isc else ''))
        manifest[vid] = seq
    pages[FR / 'cta.jpg'] = R.cta_frame()
    only = ONLY
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for path, h in pages.items():
            if only and not any(o in path.name for o in only): continue
            w, hh = map(int, re.search(r'<body class="\w+" style="width:(\d+)px;height:(\d+)px', h).groups())
            pg.set_viewport_size({'width': w, 'height': hh}); pg.set_content(h); pg.wait_for_timeout(60)
            if path.suffix == '.png': pg.screenshot(path=str(path), omit_background=True)
            else: pg.screenshot(path=str(path), type='jpeg', quality=88)
        b.close()
    json.dump(manifest, open(FR.parent / 'manifest.json', 'w'))
    print(len(pages), 'immagini')
