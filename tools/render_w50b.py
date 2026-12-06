# Render w50: immagini IG/FB/TG/storie, card "futuro dell'auto" (1200x675), carosello futuro (1080x1350), fotogrammi video.
import sys, re, json, importlib.util
sys.argv = ['render_w49', 'w50b'] + sys.argv[1:]
spec = importlib.util.spec_from_file_location("R", "/home/claude/smilefix-media/tools/render_w49.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
C = R.C
from playwright.sync_api import sync_playwright

def lot_html(d, s=1.0):
    name, sub, price, mkt, close = d
    return f'''<div class="card" style="padding:{40*s}px {44*s}px">
<div style="font-size:{30*s}px;font-weight:700;opacity:.8">{sub}</div>
<div style="font-size:{30*s}px;font-weight:800;margin-top:{26*s}px">Potremmo portartela a casa a circa</div>
<div style="font-size:{min(150*s,170)}px;font-weight:900;letter-spacing:-5px;line-height:1;color:{R.OK};white-space:nowrap">{price}</div>
<div style="font-size:{26*s}px;font-weight:700;opacity:.8;margin-top:6px">chiavi in mano, servizio incluso</div>
<div style="display:flex;gap:16px;align-items:center;margin-top:{20*s}px;font-size:{34*s}px;font-weight:800">Valore di mercato <span style="border:3px solid currentColor;border-radius:12px;padding:4px 16px">{mkt}</span></div>
<div style="margin-top:{26*s}px;display:inline-block;background:{R.AMB};color:{R.NAVY};border-radius:12px;padding:8px 18px;font-size:{30*s}px;font-weight:900">✅ {close}</div></div>'''
R.lot_html = lot_html

PH = ['gavel_1.2', 'phone', None, 'enginebay', 'gavel_5', 'frost', 'cafebook', 'keys_3.5', 'turbo', None]
R.PH_IG = [p or 'docs' for p in PH]; R.PH_FB = R.PH_IG

LOGO = R.LOGO; NAVY, AMB = R.NAVY, R.AMB
def fut_card(f):
    fid, kick, title, big, sub, src = f
    return R.page(1200, 675, 'dark', f'''<div class="logo" style="top:34px;left:48px"><img src="{LOGO}" style="height:46px"></div>
<div style="position:absolute;right:48px;top:44px;background:#4FB3D9;color:#fff;font-weight:900;letter-spacing:3px;border-radius:999px;padding:10px 22px;font-size:20px">IL FUTURO DELL'AUTO</div>
<div style="position:absolute;left:52px;top:140px;font-size:26px;font-weight:800;color:{AMB};letter-spacing:3px;text-transform:uppercase">{kick}</div>
<h1 style="position:absolute;left:50px;right:50px;top:182px;font-size:54px">{title}</h1>
<div style="position:absolute;left:50px;top:290px;font-size:{120 if len(big)<11 else 96}px;font-weight:900;letter-spacing:-3px;color:#4FB3D9;line-height:1">{big}</div>
<div style="position:absolute;left:52px;right:60px;top:440px;font-size:30px;font-weight:700;line-height:1.3;opacity:.92">{sub}</div>
<div class="src" style="left:52px;bottom:24px;font-size:20px">{src}</div>''')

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
<div style="position:absolute;left:60px;right:60px;top:330px"><div style="font-size:150px">🚀</div><h1 style="font-size:118px;margin-top:20px">Il futuro<br>dell'auto<br><em>in 4 slide</em></h1>
<div style="margin-top:40px;font-size:40px;font-weight:700;opacity:.9">Norme, batterie, previsioni<br>e una stranezza 🤔</div></div>
<div class="bar" style="height:96px;padding:0 60px;font-size:34px"><span>Settimana 7-13 dicembre</span><span>Scorri 👉</span></div>''')

if __name__ == '__main__':
    pages = {}
    OUT = R.OUT; FR = R.FR
    for i, it in enumerate(C.IG):
        if it: pages[OUT / f'ig_{i+1:02d}.jpg'] = R.ig_html(i, it)
    for i, it in enumerate(C.FB):
        if it: pages[OUT / f'fb_{i+1:02d}.jpg'] = R.fb_html(i, it)
    for i, it in enumerate(C.TG): pages[OUT / f'tg_{i+1:02d}.jpg'] = R.tg_html(it)
    for i, it in enumerate(C.ST):
        if it: pages[OUT / f'story_{i+1:02d}.jpg'] = R.story_html(it)
    for f in C.FUT: pages[OUT / f'futuro_{f[0]}.jpg'] = fut_card(f)
    pages[OUT / 'futuro_ig_1.jpg'] = fut_cover()
    for k, f in enumerate(C.FUT, 2): pages[OUT / f'futuro_ig_{k}.jpg'] = fut_slide(f, k - 1, len(C.FUT))
    manifest = {}
    for v in C.TT:
        vid, r, scenes = v[0], v[1], v[2]; seq = []
        for si, sc in enumerate(scenes):
            for fi, (h, dur) in enumerate(R.scene_frames(sc, r, si, len(scenes) + 1)):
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
