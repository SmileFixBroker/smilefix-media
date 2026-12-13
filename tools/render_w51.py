# Render w51: card FB (1080x1350), storie, fotogrammi video (reel IG + TikTok + YouTube). Uso: python3 render_w51.py [filtro...]
import sys, re, json, importlib.util
sys.argv = ['render_w49', 'w51'] + sys.argv[1:]
spec = importlib.util.spec_from_file_location("R", "/home/claude/smilefix-media/tools/render_w49.py"); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
C = R.C
from playwright.sync_api import sync_playwright
R.RC['P'] = '#4FB3D9'; R.RN['P'] = 'PODCAST'

def lot_html(d, s=1.0):
    name, sub, price, mkt, close = d
    return f'''<div class="card" style="padding:{40*s}px {44*s}px">
<div style="font-size:{30*s}px;font-weight:700;opacity:.8">{sub}</div>
<div style="font-size:{30*s}px;font-weight:800;margin-top:{26*s}px">Te la portiamo a casa a</div>
<div style="font-size:{min(150*s,170)}px;font-weight:900;letter-spacing:-5px;line-height:1;color:{R.OK};white-space:nowrap">{price}</div>
<div style="font-size:{26*s}px;font-weight:700;opacity:.8;margin-top:6px">prezzo finale stimato, tutto incluso</div>
<div style="display:flex;gap:16px;align-items:center;margin-top:{20*s}px;font-size:{34*s}px;font-weight:800">Mercato italiano <span style="border:3px solid currentColor;border-radius:12px;padding:4px 16px">{mkt}</span></div>
<div style="margin-top:{26*s}px;display:inline-block;background:{R.AMB};color:{R.NAVY};border-radius:12px;padding:8px 18px;font-size:{30*s}px;font-weight:900">💰 {close}</div></div>'''
R.lot_html = lot_html
_sf = R.scene_frames
def scene_frames(sc, r, idx, tot):
    if sc[0] == 'lot':
        H = R.vhead(r, idx, tot)
        return [(R.page(1080, 1920, 'dark', H + f'<h1 style="position:absolute;left:70px;right:70px;top:400px;font-size:104px">{sc[1]}</h1><div style="position:absolute;left:70px;right:70px;top:700px">{lot_html(sc[1:], 1.35)}</div><div style="position:absolute;left:70px;right:70px;bottom:300px;font-size:30px;font-weight:600;opacity:.75">{C.NOTE_A}</div>'), 4.0)]
    return _sf(sc, r, idx, tot)
R.scene_frames = scene_frames
R.PH_FB = ['gavel_1.2', 'phone', 'stethoscope', None, 'gear', 'cafebook', 'gavel_5', 'keys_3.5', 'battery', None, 'docs', 'book_pocket_2', None, 'odometer', 'handshake', 'frost']
R.PH_FB = [p or 'docs' for p in R.PH_FB]

if __name__ == '__main__':
    pages = {}; OUT = R.OUT; FR = R.FR
    for i, t in enumerate(C.T):
        if t: pages[OUT / f'fb_{i+1:02d}.jpg'] = R.fb_html(i, (t[1], t[2], t[3], t[4], t[5], t[6]))
    for i, it in enumerate(getattr(C, 'ST', [])):
        if it: pages[OUT / f'story_{i+1:02d}.jpg'] = R.story_html(it)
    for i, it in enumerate(getattr(C, 'TG', [])): pages[OUT / f'tg_{i+1:02d}.jpg'] = R.tg_html(it)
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
